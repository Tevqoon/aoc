def parse(text):
    a, b, c = text.strip().split("\n")
    seed = a.split(" ")[1]
    start = b.split(": ")[1]
    length = c.split(": ")[1]
    return seed, int(start), int(length)

sample = parse("""Seed: abcde
Password start: 60
Password length: 8""")
with open("../input/08.txt") as f:
    data = parse(f.read())

def noft(t):
    return 0.5 * (1 + (8 * t + 1) ** 0.5)

def triag(n):
    return n * (n - 1) // 2

def fn(original, pos):
    l = len(original)
    if pos < l:
        return original[pos]
    n = int(noft(pos - l))            # round down - block number
    t = triag(n)                      # which triangle number the block corresponds to
    st = t + l                        # the first index of the block
    relative_index = pos - st         # index of target within its block
    inverted = n - relative_index - 1 # the inverse index - since the block is inverted
    block_index = n - 1               # the index of the origin of the block's numbers
    reduced = block_index + inverted  # the index of the targeted number
    return fn(original, reduced)

def solve(seed, start, length):
    password = ""
    for i in range(length):
        password += fn(seed, start + i - 1)
    return password

print(solve(*sample))
seed, start, length = sample
print(solve(seed, int(1e14 + start), length))
print(solve(*data))
seed, start, length = data
print(solve(seed, int(1e14 + start), length))
