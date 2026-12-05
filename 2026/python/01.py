from collections import Counter
from math import prod

with open("../inputs/01.txt") as f:
    lines = [int(x) for x in f]

sample = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def pprod(pairs):
    return prod(x[0] for x in pairs)

def solve(nums):
    counts = Counter()
    for x in nums:
        counts[x] += 1
    return pprod(counts.most_common(3)), pprod(counts.most_common()[-3:])

print(solve(sample))
print(solve(lines))
