def parseline(line):
    l = line.strip().split(" ")
    if len(l) == 3 and not l[2] in "xyzw":
        l[2] = int(l[2])
    return l[0], l[1:]

# State = {"x" : n, "y" : n, "z" : n, "w" : n}
# This is destructive on the input data
def step(state, instr, data, inp):
    match instr:
        case "inp":
            r = data[0]
            i = inp[0]
            inp = inp[1:]
            state[r] = int(i)
        case "add":
            r1, v = data
            if type(v) == int:
                state[r1] += v
            elif type(v) == str:
                state[r1] += int(state[v])
        case "mul":
            r1, v = data
            if type(v) == int:
                state[r1] *= v
            elif type(v) == str:
                state[r1] *= int(state[v])
        case "div":
            r1, v = data
            if type(v) == int:
                state[r1] //= v
            elif type(v) == str:
                state[r1] //= int(state[v])
        case "mod":
            r1, v = data
            if type(v) == int:
                state[r1] %= v
            elif type(v) == str:
                state[r1] %= int(state[v])
        case "eql":
            r1, v = data
            if type(v) == int:
                state[r1] = 1 if state[r1] == v else 0
            elif type(v) == str:
                state[r1] = 1 if state[r1] == state[v] else 0
    # print(state, instr, data, inp)

def run(instrs, inp):
    state = {"x" : 0, "y" : 0, "z" : 0, "w" : 0}
    for instr, data in instrs:
        step(state, instr, data, inp)
    return state

def solve1_old(program):
    for i in range(int(1e14 - 1), int(1e13), -1):
        if i % 100000 == 0:
            print(i)
        n = str(i)
        if "0" in n:
            continue
        s = run(program, n)
        if s["z"] == 0:
            return s, n
    assert False

def fn(z, w, flag, a, b):
    x = 0
    x += z
    x %= 26
    z //= flag
    x -= a
    x = 1 if x == w else 0
    x = 1 if x == 0 else 0

    y = 0
    y += 25
    y *= x
    y += 1
    z *= y

    y = 0
    y += w
    y += b
    y *= x
    z += y
    return z

def preimage(t, flag, a, b, w):
    """All (z, w) with fn(z, w, flag, a, b) == t."""
    out = []
    # x = 0: match branch
    r = w - a                      # required z % 26
    if 0 <= r <= 25:
        if flag == 1:
            if t % 26 == r:
                out.append(t)
        elif flag == 26:
            out.append(26 * t + r)
        else:
            assert False
    # x = 1: mismatch branch
    d = t - (w + b)
    if d >= 0 and d % 26 == 0:
        q = d // 26
        for r in range(flag):      # z // flag == q
            z = flag * q + r
            if z % 26 + a != w:
                out.append(z)
    return out

with open("../input/24.txt") as f:
     prog = [parseline(line) for line in f]

# print(solve1(prog))

triples = [(1, 15, 15),
           (1, 15, 10),
           (1, 12, 2),
           (1, 13, 16),
           (26, -12, 12),
           (1, 10, 11),
           (26, -9, 5),
           (1, 14, 16),
           (1, 13, 6),
           (26, -14, 15 ),
           (26, -11, 3),
           (26, -2, 12),
           (26, -16, 10),
           (26, -14, 13)]

# The idea is the same as 2026 day 11 - Figure out the function,
# invert it.
# def preimage(t, flag, a, b, w):

def solve1(triples):
    options = {0: ""}                     # z after the current step -> best suffix of digits
    for i in reversed(range(len(triples))):
        flag, a, b = triples[i]
        bound = 26 ** sum(1 for f, _, _ in triples[:i] if f == 1)
        new = {}
        for t, s in options.items():
            for w in range(1, 10):
                for z in preimage(t, flag, a, b, w):
                    if 0 <= z < bound:
                        cand = str(w) + s
                        if z not in new or cand > new[z]:   # max for largest
                            new[z] = cand
        options = new
    return options[0]                      # the run must start from z = 0

def solve2(triples):
    options = {0: ""}                     # z after the current step -> best suffix of digits
    for i in reversed(range(len(triples))):
        flag, a, b = triples[i]
        bound = 26 ** sum(1 for f, _, _ in triples[:i] if f == 1)
        new = {}
        for t, s in options.items():
            for w in range(1, 10):
                for z in preimage(t, flag, a, b, w):
                    if 0 <= z < bound:
                        cand = str(w) + s
                        if z not in new or cand < new[z]:   # min for smallest
                            new[z] = cand
        options = new
    return options[0]                      # the run must start from z = 0


print(solve1(triples))
print(solve2(triples))
