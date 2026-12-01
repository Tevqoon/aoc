from collections import defaultdict

with open("../inputs/01.txt") as f:
    lines = [int(x) for x in f]

sample = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def solve(nums):
    counts = defaultdict(int)
    for x in nums:
        counts[x] += 1
    pairs = list(counts.items())
    pairs.sort(key=lambda x: x[1], reverse=True)
    (a, _), (b, _), (c, _), *_ = pairs
    pairs.sort(key=lambda x: x[1])
    (d, _), (e, _), (f, _), *_ = pairs

    return a * b * c, d * e * f

if __name__ == "__main__":
    print(solve(sample))
