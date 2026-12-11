# Make a binary tree, translate each condition instruction into a condition on the starting id
# Each path through the tree becomes a formula.
# Invert them all from 2026, count different starting ids that get there
# Turns out doing this naively is cooked - every if doubles so we'd get 2^85
# It seems like the data is nice though - the actual numbers seem to be quite contiguous
# The original idea of intervals seems like it would work.
# Naively, just keep a list of pairs

# acc2 = acc1 + X -> acc1 = acc2 - X
# acc2 = X - acc1 -> acc1 = X - acc2
def parseeq(eq):
    if "acc = acc" in eq:
        _, rg = eq.split("=")
        return eval("lambda acc: " + rg.replace("+", "-"))
    else:
        _, rg = eq.split("=")
        return eval("lambda acc: " + rg)


# For the right part of the if, we have the following situation
# acc <=> N -> we can "just" eval this along with a lambda
# Turns out this doesn't work so well with intervals
def parseif_lambda(cond):
    n = cond.split(" ")[-1]
    return eval("lambda acc: " + cond), int(n)

def parseif(cond):
    cells = cond.split(" ")
    c = cells[-2]
    n = int(cells[-1])
    return c, n

def parseline(line):
    if "if" in line:
        eq, cond = line.split("if")
        c, n = parseif(cond)
        return ("if", (parseeq(eq), c, n))
    else:
        return ("nif", parseeq(line))

def parse(data):
    lines = [parseline(line) for line in data.strip().split("\n")]
    lines.reverse()
    return lines

raws = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""
sample = parse(raws)

with open("../input/11.txt") as f:
    data = parse(f.read())

def intersect(i1, i2):
    (a1, a2) = i1
    (b1, b2) = i2
    if b1 > a2 or a1 > b2:
        return False
    # Return union if we can
    else:
        return (max(a1, b1), min(a2, b2))

def try_merge(i1, i2):
    (a1, a2) = i1
    (b1, b2) = i2
    # No intersection
    if b1 > a2 or a1 > b2:
        return False
    # Return union if we can
    else:
        return (min(a1, b1), max(a2, b2))

def merge(intervals):
    intervals.sort()
    new = []
    i1 = intervals[0]
    for i2 in intervals[1:]:
        if i := try_merge(i1, i2):
            i1 = i
        else:
            new.append(i1)
            i1 = i2
    new.append(i1)
    return new


def solve(lines):
    ifs = 0
    intervals = [(2026, 2026)]
    for i, (kind, data) in enumerate(lines):
        print(i, len(intervals), intervals, ifs)
        new = []
        if kind == "if": ifs += 1
        if i >= 15: return(sorted(intervals))
        for a, b in intervals:
            # We need to both split the case and check consistency
            print(kind, data)
            if kind == "if":
                op, c, n = data
                # Split to two intervals - relevant and irrelevant
                # I.e. can one of them get passed through by itself?
                # Both functions are continuous, so the preimage will always behave nicely by taking endpoints and sorting.
                # The interval split is well-behaved:
                # The part of the interval that passes the condition can only do so unchanged.
                # The part which doesn't pass can only do so if it has changed.
                # TODO: In this case we might also have to slice off a part of the preimage.

                yes = (float("-inf"), n - 1) if c == "<" else (n + 1, float("+inf"))
                no  = (n, float("+inf"))     if c == "<" else (float("-inf"), n)
                i1 = intersect((a, b), yes)
                i2 = intersect((a, b), no)
                if i2:
                    new.append(i2)

                preimage = tuple(sorted((op(a), op(b))))
                valid = intersect(preimage, yes)
                if valid:
                    new.append(valid)

                # x1 = op(candidate)
                # if cond(x1):
                #     new.append(op(candidate))
                # if not cond(candidate):
                #     new.append(candidate)


            elif kind == "nif":
                op = data
                new.append(tuple(sorted((op(a), op(b)))))
            else:
                assert False
        intervals = new
    print(sorted(intervals))
    return sum(b - a + 1 for a, b in intervals)


print(solve(sample))
# print(solve(data))
