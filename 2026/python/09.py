types = frozenset("|-F7LJ")
nondots = "LJF7|-#"

def parse(raw):
    points = {}
    lines = raw.strip().split("\n")
    mx = len(lines)
    my = len(lines[0])
    for i, line in enumerate(lines):
        for j, x in enumerate(line):
            if x != ".":
                points[(i, j)] = set(x)
            else:
                points[(i, j)] = set(types)
    for i in range(-1, mx + 2):
        points[-1, i] = {"#"}
        points[mx, i] = {"#"}
    for j in range(-1, my + 2):
        points[j, -1] = {"#"}
        points[j, my] = {"#"}

    # points["mx"] = mx
    # points["my"] = my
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
res2raw = """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""
res2 = parse(res2raw)

exampleraw3 = """F-7
|#|
L-J
"""
ex3 = parse(exampleraw3)

with open("../input/09.txt") as f:
    big = parse(f.read())

def printboard(board):
    b = ""
    mx = max(x for x, _ in board) - 1
    my = max(y for _, y in board) - 1
    for i in range(mx):
        for j in range(my):
            x = board[i, j]
            if len(x) == 1:
                b += board[i, j]
            else:
                b += "."
        b += "\n"
    print(b)

def options(board, i, j, candidates):
    if board[i - 1, j] <= set("#-LJ"):
        candidates -= set("|LJ")
    if board[i - 1, j] <= set("|F7"):
        candidates -= set("-F7")

    if board[i + 1, j] <= set("#-F7"):
        candidates -= set("|F7")
    if board[i + 1, j] <= set("|LJ"):
        candidates -= set("-LJ")

    if board[i, j + 1] <= set("#|FL"):
        candidates -= set("-FL")
    if board[i, j + 1] <= set("-7J"):
        candidates -= set("|7J")

    if board[i, j - 1] <= set("#|J7"):
        candidates -= set("-J7")
    if board[i, j - 1] <= set("-FL"):
        candidates -= set("|FL")

    return candidates

def step(board): # Fills all possible candidates now
    new = board.copy()
    for (i, j), x in board.items():
        if type(x) is set:
            o = options(board, i, j, x)
            if len(o) == 1:
                new[i, j] = o.pop()
            elif len(o) == 0:
                assert False
    return new

def fill(board):
    new = step(board)
    if board == new:
        return new
    else:
        return fill(new)

basetimes = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, "." : 0}
def print_time(board):
    time = 0
    for (i, j), x in board.items():
        if len(x) == 1:
            time += basetimes[x.pop()] * (1 + i + (j * 1000))
    return time

def solve1(board):
    return print_time(fill(board))

print(print_time(ex3))
print(print_time(res2))
print(solve1(ex2))
print(solve1(big))

# For solve2, we switch to considering the board as having candidates in each cell
# If we have a situation where there's no candidates anywhere, backtrack
# Keep candidates of length 1
# If there's more than 1 candidate somewhere, pick an option (might switch to pqueue)
# If board is full, check it's connected
# Let's try backtracking first


def solve2(board):
    optionboard = {(i, j) : options(board, i, j) for (i, j) in board if i != "m"}
    return aux(optionboard)

print(solve2(ex1))
