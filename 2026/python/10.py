from heapq import heapify, heappop, heappush
from math import prod


# It seems like all of the chunks are always independent boxes, so we cut them up
# At least for the first part 💀
def parse_chunk(chunk):
    lines = chunk.split("\n")
    # In the data, every @ is always at the start of a chunk
    starts = [i - 1 for i, x in enumerate(lines[1]) if x == "@"]
    # print(starts, list(zip(starts, starts[1:] + [0])))
    subchunks = []
    for x, y in zip(starts, starts[1:] + ["end"]):
        subchunk = []
        for line in lines:
            if y == "end":
                sub = line[x:]
            else:
                sub = line[x:y + 1]
            subchunk.append(list(sub))
        subchunks.append(subchunk)
    return subchunks

def parse(raw):
    chunks = raw.strip().split("\n\n")
    return [parse_chunk(chunk) for chunk in chunks]

def printchunk(chunk):
    s = ''
    for line in chunk:
        for x in line:
            s += x
        s += "\n"
    print(s)

with open("../input/10.txt") as f:
    data = parse(f.read())

sample = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
ex = parse(sample)
# for chunks in ex:
#     for chunk in chunks:
#         printchunk(chunk)

neigh = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def solve_subchunk(chunk):
    # n(S) = min(n(neighs))
    table = {}
    lx, ly = len(chunk), len(chunk[0])
    start = (1, 1)
    end = (lx - 2, ly - 2)
    for x, line in enumerate(chunk):
        for y, c in enumerate(line):
            if c != "#":
                table[x, y] = "unseen"

    table[start] = (0, None)
    stack = [start]
    while stack:
        (x, y) = stack.pop(0)
        if (x, y) == end:
            break
        for (x2, y2) in [(x + dx, y + dy) for (dx, dy) in neigh]:
            if table.get((x2, y2)) == "unseen":
                d0, _ = table[(x, y)]
                table[(x2, y2)] = (1 + d0, (x, y))
                stack.append((x2, y2))
    return table[end][0]

ch1 = ex[0][0]
ch2 = ex[0][1]
ch3 = ex[0][2]
print(solve_subchunk(ch1), solve_subchunk(ch2), solve_subchunk(ch3))

def solve1(chunks):
    return prod(sum(solve_subchunk(sub) for sub in chunk) for chunk in chunks)

print(solve1(ex))
print(solve1(data))

# As expected, part 2 is solving all of the mazes at once using the same set of instructions.
# Seems simplest to package the data into a 2N-d hypercube and run the search algorithm on that
# The neighbors become a little trickier, since moving into a given direction only meaningfully fails if all of the robots are stationary

# It might be better to switch to a set of boundaries actually, since that works for the entire block at once

# Chunks is a list of sets of accessible coordinates on each subchunk
def neighbors(coords, chunks):
    nxt = []
    for (dx, dy) in neigh:
        changed = 0
        candidate = []
        for (x, y), chunk in zip(coords, chunks):
            x1, x2 = x + dx, y + dy
            if (x1, x2) in chunk:
                candidate.append((x1, x2))
                changed += 1
            else:
                candidate.append((x, y)) # This one didn't move
        # Only consider moves where at least one robot moved
        if changed:
            nxt.append((changed, tuple(candidate)))
    nxt.sort(reverse=True)
    return [c for _, c in nxt]

def h(coords, end):
    return max(abs(x - ex) + abs(y - ey) for (x, y), (ex, ey) in zip(coords, end))

def solve2chunk(chunk):
    chunks = []
    start = []
    end = []
    for sub in chunk:
        table = set()
        lx, ly = len(sub), len(sub[0])
        start.append((1, 1))
        end.append((lx - 2, ly - 2))

        for x, line in enumerate(sub):
            for y, c in enumerate(line):
                if c != "#":
                    table.add((x, y))
        chunks.append(table)
    # They need to be hashable
    start, end = tuple(start), tuple(end)

    # We don't generate neighbors that go to # anyway
    table = {start : 0}
    stack = [(0, start)]
    heapify(stack)
    n = 0
    while stack:
        # print(stack)
        if n % 100000 == 0:
            print(n)
            pass
        n += 1
        _, coords = heappop(stack)
        # print(coords, stack)
        if coords == end:
            break
        neighs = neighbors(coords, chunks)
        # print(neighs)
        for neigh in neighs:
            d1 = table.get(neigh, float("+inf"))
            d2 = table.get(coords, float("+inf")) + 1
            if d2 < d1:
                table[neigh] = d2
                heappush(stack, (d2 + h(neigh, end), neigh))
    # print(table)
    return table[end]

def solve2(chunks):
    total = []
    for i, chunk in enumerate(chunks):
        print(f"Solving chunk {i}")
        total.append(solve2chunk(chunk))
        print(total)
    return prod(total)

print(solve2(ex))
print(solve2(data))
# It seems like the current approach is too slow.
# print("0", solve2chunk(data[0])) # 31
# print("1", solve2chunk(data[1])) # 25
# print("2", solve2chunk(data[2])) #
# print("3", solve2chunk(data[3])) # 69
# print("4", solve2chunk(data[4])) # 491

# It's likelier this is a bug - we always still consider only 4 neighbors
# I guess it might be possible to get into a cycle?
