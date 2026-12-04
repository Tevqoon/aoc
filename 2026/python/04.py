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
    return all(1 >= len(set(line[i::n]) - {"?"}) for i in range(n))

def solve_line(line):
    for i in range(1, len(line) + 1):
        if check(line, i):
            return i

def solve_line(line):


def solve(data):
    return sum(map(solve_line, data))

print(solve(sample))
print(solve(lines))

sample2 = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

# For part 2 we're only processing a single line
print("P2")
print(solve_line(sample2))
print(solve_line(big))
