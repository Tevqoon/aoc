from collections import Counter
from itertools import product

with open("../inputs/05.txt") as f:
    data = f.read().strip().replace("[", "").replace("]", "").split(" ")

sample = ["9", "*9", "/2", "1->9", "oct", "bksp"]

# Keep value as a string as a rule
def proc(operations, val="0"):
    if not operations:
        return val
    val1 = val
    for operation in operations:
        match operation:
            case "bksp": # Remove last digit
                if len(val) == 1:
                    val = "0"
                else:
                    val = val[:-1]
            case "oct": # Turn value to octal
                val = str(oct(int(val)))[2:]
            case x if "*" in x: # Multiply by A
                A = int(x[1:])
                val = str(int(val) * A)
            case x if "/" in x: # Multiply by A
                A = int(x[1:])
                val = str(int(val) // A)
            case x if "->" in x: # Replace digit A with digit B
                A, B = x.split("->")
                val = val.replace(A, B)
            case x: # Append A to displayed value
                if val == "0":
                    val = x
                else:
                    val = val + x
    if len(val) > 4:
        return val1
    else:
        return val

def solve1(instrs):
    c = Counter()
    for comb in product(instrs, repeat=3):
        c[proc(comb)] += 1
    x = sorted(int(x) for x in c)
    return sum(x)

assert solve1(sample) == 4268
print(solve1(data))

# First construct a graph of each number x each operation -> next number
# Enumerate the graph from 0

def solve2(instrs):
    table = { (x, i) : proc([i], str(x)) for x in range(10000) for i in instrs }
    stack = ["0"]
    seen = set()
    while stack:
        x = stack.pop()
        if not x in seen:
            seen.add(x)
            for i in instrs:
                stack.append(table[(int(x), i)])
    return sum(int(x) for x in seen)

assert solve2(sample) == 35332647
print(solve2(data))
