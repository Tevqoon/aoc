from itertools import product

with open("../inputs/05.txt") as f:
    data = f.read().strip().replace("[", "").replace("]", "").split(" ")

sample = ["9", "*9", "/2", "1->9", "oct", "bksp"]

def step(i : str, val : int) -> int:
    if i == "bksp":
        val //= 10
    elif i == "oct":
        val = int(str(oct(val))[2:])
    elif i[0] == "*":
        val *= int(i[1:])
    elif i[0] == "/":
        val //= int(i[1:])
    elif "->" in i:
        val = int(str(val).replace(i[0], i[-1]))
    else:
        val *= 10
        val += int(i)
    return val

def proc(instrs, val=0):
    instrs = list(instrs)
    for i in instrs:
        val = step(i, val)
    return val

def solve1(instrs):
    return sum({int(proc(comb)) for comb in product(instrs, repeat=3)})

assert solve1(sample) == 4268
print(solve1(data))

# First construct a graph of each number x each operation -> next number
# Enumerate the graph from 0

def solve2(instrs):
    table = { (x, i) : proc([i], x) for x in range(10000) for i in instrs }
    stack = [0]
    seen = set()
    while stack:
        x = stack.pop()
        if not x in seen:
            seen.add(x)
            stack.extend(v for i in instrs if (v := table[(int(x), i)]) < 1e4 )
    return sum(seen)

assert solve2(sample) == 35332647
print(solve2(data))
