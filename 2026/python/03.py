def points(lines):
    mx = len(lines)
    my = len(lines[0])
    return { (i, j) for i, line in enumerate(lines) for j, y in enumerate(line) if y == "#" }, (mx, my)


with open("../inputs/03.txt") as f:
    biggrid = points(f.readlines())

sample1raw = """#.#.#
.....
#.#.#
.....
#.#.#
"""
sample1 = points(sample1raw.split("\n"))

sample2raw = """#####
#####
#####
#####
#####"""
sample2 = points(sample2raw.split("\n"))

# Count all possible squares down from top left

def squarep(grid, x, y, d=1):
    # <= means issubset
    return {(x, y), (x+d, y), (x, y+d), (x+d, y+d)} <= grid

def solve1(data):
    grid, (mx, my) = data
    squares = 0
    for x in range(mx + 1):
        for y in range(my + 1):
            for d in range(1, max(mx, my) + 1):
                if squarep(grid, x, y, d):
                    squares += 1
    return squares

# print(solve1(biggrid))

# For part 2, we need rotated squares.
# Similarly to part 1, where we were counting from top left down,
# we can consider all possible pairs of points and check whether the square from thereon down exists.
# To prevent double counting, we can only considered the case where one is smaller

sample3raw = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
sample3 = points(sample3raw.split("\n"))
print(sample3)

def square2p(grid, p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    dx = x2 - x1
    dy = y2 - y1
    p3 = x1 + dy, y1 - dx
    p4 = x2 + dy, y2 - dx
    return tuple(sorted([p1,p2,p3,p4])), {p1, p2, p3, p4} <= grid

print(square2p(sample3[0], (0, 0), (0, 3)))

def solve2(data):
    grid, _ = data
    squares = set()
    for p1 in grid:
        for p2 in grid:
            points, bl = square2p(grid, p1, p2)
            if p1 < p2 and bl:
                squares.add(points)
    return len(squares)

print(solve2(sample3))
print(solve2(biggrid))
