# Add # around the rim, this simplifies logic for removing candidates
def pad(board):
    lx = len(board)
    ly = len(board[0])
    new = [["#" for _ in range(ly + 2)] for _ in range(lx + 2)]
    for i, line in enumerate(board):
        for j, x in enumerate(line):
            new[i + 1][j + 1] = x
    return new

def parse(raw):
    return pad([[x for x in line.strip()] for line in raw.strip().split("\n")])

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

basetimes = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, "." : 0}
types = frozenset("|-F7LJ")

def printboard(board):
    print("\n".join(["".join(line) for line in board]), "\n")



def options(board, i, j, candidates=types):
    candidates = set(candidates)
    if board[i - 1][j] in "#-LJ":
        candidates -= set("|LJ")
    if board[i - 1][j] in "|F7":
        candidates -= set("-F7")

    if board[i + 1][j] in "#-F7":
        candidates -= set("|F7")
    if board[i + 1][j] in "|LJ":
        candidates -= set("-LJ")

    if board[i][j + 1] in "#|FL":
        candidates -= set("-FL")
    if board[i][j + 1] in "-7J":
        candidates -= set("|7J")

    if board[i][j - 1] in "#|J7":
        candidates -= set("-J7")
    if board[i][j - 1] in "-FL":
        candidates -= set("|FL")

    return candidates

def step(board): # Fills all possible candidates now
    new = [[x for x  in line] for line in board]
    for i, line in enumerate(board):
        for j, x in enumerate(line):
            if x == ".":
                o = options(board, i, j)
                if len(o) == 1:
                    new[i][j] = o.pop()
                elif len(o) == 0:
                    printboard(board)
                    print(i,j,x)
                    assert False
    return new

def fill(board):
    old = board
    new = step(board)
    N = 0
    while old != new and N < 10:
        old = new
        new = step(new)
    return new



def print_time(board):
    time = 0
    for i, line in enumerate(board):
        for j, x in enumerate(line):
            # Adjust indexes for padding
            time += basetimes[x] * (1 + (i - 1) + ((j - 1) * 1000))
    return time

print(print_time(ex3))
print(print_time(res2))
printboard(fill(ex1))
print_time(fill(big))
