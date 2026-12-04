with open("../inputs/04.txt") as f:
    lines = [line.strip() for line in f]

with open("../inputs/04.txt") as f:
    big = f.read().replace("\n", "")

sample = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

# Inputs are short so we can try every length up to the length of the message and return the first one where the pattern matches
# 1. Split into lists for each position
# 2. Check for collisions
# 3. If none found, return length

def check(line, n):
    return [{x for x in line[i::n] if x != "?"} for i in range(n)]

def proc_line(line):
    for i in range(1, len(line) + 1):
        chunks = check(line, i)
        if all(len(x) <= 1 for x in chunks):
            return i
    print(f"Error: line {line} fails to compute")

def solve(data):
    return sum(map(proc_line, data))

print(solve(sample))
print(solve(lines))

sample2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""".replace("\n", "")

# For part 2 we're only processing a single line
print(proc_line(sample2))
print(proc_line(big))
