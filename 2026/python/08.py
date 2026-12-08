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
        password, new = step(password, n)
        elements.append(new)
        # print(n, l2, l1, l2 - l1)
        n += 1
    print(elements)
    return password[start - 1:start + length - 1]

print(solve1(*sample))
print(solve1("12345", 60, 8))
# solve1(*data)

# This one assumes we have already dropped everything from the start
# It doesn't drop anything by itself
def step2(password, N):
    new = password[:N]
    return

def solve2(seed, start, length):
    dropped = 0
    total_len = len(seed)
    password = seed
    n = 1
    while total_len < start + length:


# We need 10e15 digits at the start now.
# There must be some kind of way to write this as a congruence, i.e. the nth digit is one of the origin digits
# Or, we can state each digit as a recurrence relation
# Generatingfunctionology time?
# For one, the length grows as triangular numbers.
# At each stage n, we add n digits, so at stage n we have added 1 + 2 + ... + n elements.
# Since T(n) = n(n-1)/2,
#

def noft(t):
    return 0.5 * (1 + (8 * t + 1) ** 0.5)
# noft(10e15) = 141_421_356 <- 141M entries doesn't seem *that* bad? But really we have more of an overhead
# Still, as our object grows, we can safely drop the first i items from the password.


# The fundamental thing that starts happening is that we can start "skipping steps"
# e.g.
# Idea: Skip steps when we can, dropping the prefix, keeping a tally of how much we dropped already.

# The "stupid" first potential improvement on the solution is
