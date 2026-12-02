from collections import defaultdict
from math import prod

with open("../inputs/01.txt") as f:
    lines = [int(x) for x in f]

sample = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def solve(nums):
    counts = defaultdict(int)
    for x in nums:
        counts[x] += 1
    pairs = list(counts.items())
    pairs.sort(key=lambda x: x[1], reverse=True)
    nums = [x[0] for x in pairs]
    return prod(nums[:3]), prod(nums[-3:])

print(solve(sample))
print(solve(lines))
