from functools import reduce
from itertools import product

with open("../inputs/05.txt") as f:
    data = f.read().strip().replace("[", "").replace("]", "").split(" ")

sample = ["9", "*9", "/2", "1->9", "oct", "bksp"]

def step(val : int, i : str) -> int:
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
        val = val * 10 + int(i)
    return val

def solve1(instrs):
    return sum({reduce(step, comb, 0) for comb in product(instrs, repeat=3)})

assert solve1(sample) == 4268
print(solve1(data))

# First construct a graph of each number x each operation -> next number
# Enumerate the graph from 0

def solve2(instrs, mx=int(1e4)):
    table = { (x, i) : v for x in range(mx) for i in instrs
              if (v := step(x, i)) < mx }
    stack, seen = [0], set()
    while stack:
        x = stack.pop()
        if not x in seen:
            seen.add(x)
            stack.extend(v for i in instrs
                         if (v := table.get((x, i))))
    return sum(seen)

assert solve2(sample) == 35332647
print(solve2(data))
