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

def step(password, N):
    new = password[N - 1:N+N-1:]
    return password + new[::-1], new[::-1]

def solve1(seed, start, length):
    password = seed
    n = 1
    elements = [seed]
    while len(password) < start + length:
        password, _ = step(password, n)
        n += 1
    return password[start - 1:start + length - 1]

# print(solve1(*sample))
# solve1(*data)

def noft(t):
    return 0.5 * (1 + (8 * t + 1) ** 0.5)

def triag(n):
    return n * (n - 1) // 2

test = "123456"
test2 = str(test)
test3 = [test]
for i in range(1, 10):
    test2, t = step(test2, i)
    test3.append(t)
# print(test2)
# print(test3)
# test2[32] = 3

def fn(original, pos):
    l = len(original)
    if pos < l:
        return original[pos]
    n = int(noft(pos - l)) # round down - block number
    t = triag(n)
    st = t + l
    relative_index = pos - st
    inverted = n - relative_index - 1
    block_index = n - 1
    reduced = block_index + inverted
    # print(original, pos, l, n, t, st, relative_index, inverted, block_index, reduced)
    return fn(original, reduced)

fn(test, 32)
fn(test, 7)
fn(test, 2)

def solve2(seed, start, length):
    password = ""
    for i in range(length):
        password += fn(seed, start + i - 1)
    return password

print(solve2(*sample))
seed, start, length = sample
print(solve2(seed, int(1e14 + start), length))
print(solve2(*data))
seed, start, length = data
print(solve2(seed, int(1e14 + start), length))
