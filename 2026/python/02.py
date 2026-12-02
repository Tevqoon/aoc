from collections import Counter

pattern = "roygbv"

# Q: how best to generate a table like this
table = {
   "r" : {"r" : 6, "o" : 5, "y" : 4, "g" : 3, "b" : 2, "v" : 1},
   "o" : {"r" : 1, "o" : 6, "y" : 5, "g" : 4, "b" : 3, "v" : 2},
   "y" : {"r" : 2, "o" : 1, "y" : 6, "g" : 5, "b" : 4, "v" : 3},
   "g" : {"r" : 3, "o" : 2, "y" : 1, "g" : 6, "b" : 5, "v" : 4},
   "b" : {"r" : 4, "o" : 3, "y" : 2, "g" : 1, "b" : 6, "v" : 5},
   "v" : {"r" : 5, "o" : 4, "y" : 3, "g" : 2, "b" : 1, "v" : 6},
}

#   r o y g b v <- start
# r 6 5 4 3 2 1
# o 1 6 5 4 3 2
# y 2 1 6 5 4 3
# g 3 2 1 6 5 4
# b 4 3 2 1 6 5
# v 5 4 3 2 1 6

def solve1(instrs, pos="r"):
    steps = 0
    for instr in instrs:
        steps += table[instr][pos]
        pos = instr
    return steps

print(solve1("roygbv"))
print(solve1("vbgyor"))
print(solve1("vvvvvv"))

with open("../inputs/02.txt") as f:
    data = f.read().strip()

print(solve1(data))

# Part 2 : The best way to solve this is to sort the instructions as "rvbgyo" since inputs are cyclical

def solve2(instrs, pos="r"):
    newinstr = ""
    c = Counter()
    for instr in instrs:
        c[instr] += 1
    for x in "rvbgyo":
        newinstr += x * c[x]
    return solve1(newinstr)

print("\n")
print(solve2("vrvbvg"))
print(solve2("groovyyoyo"))
print(solve2("roygbvroygbvroygbv"))
print(solve2(data))
