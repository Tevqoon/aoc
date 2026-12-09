import sys
from collections import ChainMap

sys.setrecursionlimit(10_000)

types = frozenset("|-F7LJ")
nondots = "LJF7|-#"

def parse(raw):
    points = {}
    lines = raw.strip().split("\n")
    for i, line in enumerate(lines):
        for j, x in enumerate(line):
            if x != "#":
                points[(i, j)] = x
    return points

exampleraw1 = """...#..
......
F...F.
L..7..
......
...#.."""
ex1 = parse(exampleraw1)
exampleraw2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
ex2 = parse(exampleraw2)

with open("../input/09.txt") as f:
    big = parse(f.read())

def printboard(board):
    b = ""
    mx = max(x for x, _ in board) + 1
    my = max(y for _, y in board) + 1
    for i in range(mx):
        for j in range(my):
            b += board.get((i, j), "#")
        b += "\n"
    print(b)

def options(board, pos, candidates=types):
    i, j = pos
    if board[i, j] != ".":
        return board[i, j]
    candidates = set(candidates)
    if board.get((i - 1, j), "#") in "#-LJ":
        candidates -= set("|LJ")
    if board.get((i - 1, j), "#") in "|F7":
        candidates -= set("-F7")

    if board.get((i + 1, j), "#") in "#-F7":
        candidates -= set("|F7")
    if board.get((i + 1, j), "#") in "|LJ":
        candidates -= set("-LJ")

    if board.get((i, j + 1), "#") in "#|FL":
        candidates -= set("-FL")
    if board.get((i, j + 1), "#") in "-7J":
        candidates -= set("|7J")

    if board.get((i, j - 1), "#") in "#|J7":
        candidates -= set("-J7")
    if board.get((i, j - 1), "#") in "-FL":
        candidates -= set("|FL")

    return candidates

def step(board):
    new = board.copy()
    for pos, x in board.items():
        if x == ".":
            o = options(board, pos)
            if len(o) == 1:
                new[pos] = o.pop()
            elif len(o) == 0:
                return None
    return new

def fill_det(board):
    new = step(board)
    if new and board == new:
        return new
    elif new:
        return fill_det(new)
    else:
        return None

basetimes = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, "." : 0}
def print_time(board):
    time = 0
    for (i, j), x in board.items():
        if type(x) is str:
            time += basetimes[x] * (1 + i + (j * 1000))
    return time

def solve1(board):
    return print_time(fill_det(board))

print(solve1(ex2), 1853455)
print(solve1(big), 8117765593)

# It's too slow to fill in all of the cases sudoku style
# I realise now it would be much better to just construct the cycle itself -
# Start from (0, 0), follow when possible, if cycle went bad (reached existing point not 0, 0), backtrack

# Ok, new plan. The cycle itself will be an output.
# If I save the position along with the letters, it's reconstructible.
# That way backtracking can work better.
# In addition, to check the options for the next

def nxt(glyph, current, frm):
    x, y = current
    frm = str(frm)
    match frm, glyph:
        case "left", "-":
            y += 1
        case "left", "J":
            frm = "bot"
            x -= 1
        case "left", "7":
            frm = "top"
            x += 1

        case "right", "-":
            y -= 1
        case "right", "L":
            frm = "bot"
            x -= 1
        case "right", "F":
            frm = "top"
            x += 1

        case "top", "|":
            x += 1
        case "top", "L":
            frm = "left"
            y += 1
        case "top", "J":
            frm = "right"
            y -= 1

        case "bot", "|":
            x -= 1
        case "bot", "7":
            frm = "right"
            y -= 1
        case "bot", "F":
            frm = "left"
            y += 1
    return (x, y), frm

def reject(board, path, pos, frm):
    return pos == (0, 0) and len(path) != len(board) or pos in path

def accept(board, path, pos, frm):
    return pos == (0, 0) and len(path) == len(board)

# The board is just the points that are forced from the first part
# The walk itself contains the new additions we made.
# Dictionaries are insertion ordered, so our path can also be

def backtrack(board, path, pos, frm):
    if accept(board, path, pos, frm):
        return dict(path) # Copy
    if reject(board, path, pos, frm):
        return False
    # First see if we have a glyph, continue the path while we can
    g = board[pos]
    if g != ".":
        pos2, frm2 = nxt(g, pos, frm)
        path[pos] = g
        c = backtrack(board, path, pos2, frm2)
        if not c:
            del path[pos]
        return c

    # Otherwise try the options
    opts = options(ChainMap(board, path), pos)
    if not opts:
        return False
    for opt in opts:
        pos2, frm2 = nxt(opt, pos, frm)
        path[pos] = opt
        c = backtrack(board, path, pos2, frm2)
        if c:
            return c
        del path[pos]
    return False
    # We call backtrack on each option and return the first one that's true.

def solve2(board):
    board = fill_det(board)
    p = backtrack(board, {(0, 0) : "F"}, (0, 1), "left")
    return print_time(p)


r1r = """F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ"""
r1 = parse(r1r)

r2r = """F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J"""
r2 = parse(r2r)

print(solve2(ex1))
print(solve2(ex2))
print(solve2(big))
