from itertools import count

fst, snd = lambda x: x[0], lambda x: x[1]
def parse(data):
    right = set()
    down = set()
    lines = data.strip().split("\n")
    md = len(lines)
    mr = len(lines[0])

    for i, line in enumerate(lines):
        for j, x in enumerate(line):
            if x == "v":
                down.add((i, j))
            elif x == ">":
                right.add((i, j))


    return right, down, md, mr

def step(right, down, md, mr):
    newright = set()
    for x, y in right: # y++
        nxt = (x, (y + 1) % mr)
        if nxt in right or nxt in down:
            newright.add((x, y))
        else:
            newright.add(nxt)

    newdown = set()
    for x, y in down: # x++
        nxt = ((x + 1) % md, y)
        if nxt in newright or nxt in down:
            newdown.add((x, y))
        else:
            newdown.add(nxt)
    return newright, newdown

def solve(right, down, md, mr):
    c = count()
    while True:
        t = next(c)
        # if t % 10 == 0:
        #     print(t)
        newright, newdown = step(right, down, md, mr)
        if (newright, newdown) == (right, down):
            break
        right, down = newright, newdown
    return next(c)

ex1r = """v...>>.vv>
.vv>>.vv..
>>.>v>...v
>>v>>.>.v.
v>v.vv.v..
>.>>..v...
.vv..>.>v.
v.v..>>v.v
....v..v.>"""
ex1 = parse(ex1r)

with open("../input/25.txt") as f:
    data = parse(f.read())

print(solve(*ex1))
print(solve(*data))
