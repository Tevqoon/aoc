from z3 import Int, Bool, Optimize, Solver, Implies, And, Or, If, Sum, sat

def P(name):
    return Int(f"{name}.x"), Int(f"{name}.y")

def parse_line(line):
    line = line.strip()
    if " is between " in line:
        b, rest = line.split(" is between ")
        a, c = rest.split(" and ")
        Ax, Ay = P(a.strip())
        Bx, By = P(b.strip())
        Cx, Cy = P(c.strip())
        return {a, b, c}, {2 * Bx == Ax + Cx, 2 * By == Ay + Cy}
    elif " is at " in line:
        obj, coords = line.split(" is at ")
        x, y = coords.split(",")
        px, py = P(obj.strip())
        return {obj}, {px == int(x), py == int(y)}
    elif " from " in line:
        obj, rest = line.split(" is ")
        offset, ref = rest.split(" from ")
        dx, dy = offset.split(",")
        px, py = P(obj.strip())
        qx, qy = P(ref.strip())
        return {obj, ref}, {px - qx == int(dx), py - qy == int(dy)}
    else:
        print(line)
        assert False

with open("../input/07.txt") as f:
    all_lines = [parse_line(x.strip()) for x in f]

example1raw = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
example1 = [parse_line(line) for line in example1raw.split("\n")]

def solve1(equations, target="SHOVEL"):
    s = Solver()
    s.add(equations)
    if s.check() != sat:
        print(equations)
        raise ValueError("no solution: constraints are inconsistent")
    m = s.model()
    tx, ty = Int(f"{target}.x"), Int(f"{target}.y")
    x = m.eval(tx, model_completion=True).as_long()
    y = m.eval(ty, model_completion=True).as_long()

    # Is any other position for target consistent with the equations?
    s.add(Or(tx != x, ty != y))
    if s.check() == sat:
        m2 = s.model()
        alt = (m2.eval(tx, model_completion=True), m2.eval(ty, model_completion=True))
        raise ValueError(f"{target} is not unique: {x},{y} and {alt[0]},{alt[1]} both work")
    return f"{x},{y}"

# assert solve(example1) == "10185,13797"
# assert solve(data) == "11866,13526"

# We need to get the relevant subset of equations
# So start out with the line that has the target, then read backwards to find all of the other equations which contain it
# Data was evil so this didn't work naively, so after finding all the corresponding equations,
# find the maximum satisfiable set of equations

def component(lines, target):
    seen, queue = set(), [target]
    while queue:
        p = queue.pop()
        if p in seen:
            continue
        seen.add(p)
        for m, _ in lines:
            if p in m:
                queue.extend(m - seen)
    return seen

def solve_maxsat(lines, target="X"):
    comp = component(lines, target)
    sub = [(m, list(eq)) for m, eq in lines if m & comp]
    print(f"{len(sub)} lines in the component of {target}")

    tx, ty = Int(f"{target}.x"), Int(f"{target}.y")
    bs = [Bool(f"b{i}") for i in range(len(sub))]
    cons = [Implies(b, And(eq)) for b, (_, eq) in zip(bs, sub)]
    total = Sum([If(b, 1, 0) for b in bs])

    opt = Optimize()
    opt.add(cons)
    opt.maximize(total)
    assert opt.check() == sat
    m = opt.model()
    best = m.eval(total).as_long()
    vx, vy = m.eval(tx, model_completion=True), m.eval(ty, model_completion=True)
    print(f"max consistent: {best}/{len(sub)} lines, {target} = {vx},{vy}")
    return f"{vx},{vy}"

assert solve_maxsat(example1, "SHOVEL") == "10185,13797"
assert solve_maxsat(all_lines, "SHOVEL") == "11866,13526"
print(solve_maxsat(all_lines, "X"))
