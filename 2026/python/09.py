from disjoint_set import DisjointSet

types = frozenset("|-F7LJ")
nondots = "LJF7|-#"

def parse(raw):
    return { (x, y) : c
             for x, line in enumerate(raw.strip().split("\n"))
             for y, c in enumerate(line)
             if c != "#"}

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


def solve2(board):
    board = dict(board)
    d = DisjointSet.from_iterable(board)
    for (x, y), c in board.items():
        if c in "JL|" and (p2 := (x - 1, y)) in board: d.union((x, y), p2)
        if c in "7F|" and (p2 := (x + 1, y)) in board: d.union((x, y), p2)
        if c in "J7-" and (p2 := (x, y - 1)) in board: d.union((x, y), p2)
        if c in "LF-" and (p2 := (x, y + 1)) in board: d.union((x, y), p2)

    finished = False
    while not finished:
        finished = True
        for (x, y), c in board.items():
            if c != ".":
                continue

            # Consider the states of the neighbors
            # Blocked
            lb = board.get((x, y - 1), '#') in "#J7|"
            rb = board.get((x, y + 1), '#') in "#LF|"
            ub = board.get((x - 1, y), '#') in "#JL-"
            db = board.get((x + 1, y), '#') in "#7F-"
            # Connected
            lc = board.get((x, y - 1), '#') in "LF-"
            rc = board.get((x, y + 1), '#') in "J7-"
            uc = board.get((x - 1, y), '#') in "7F|"
            dc = board.get((x + 1, y), '#') in "JL|"
            # Free - includes dots for ambiguous 3 block situations
            lf = board.get((x, y - 1), '#') in ".LF-"
            rf = board.get((x, y + 1), '#') in ".J7-"
            uf = board.get((x - 1, y), '#') in ".7F|"
            df = board.get((x + 1, y), '#') in ".JL|"
            # If they are connected elsewhere, consider them blocked from this side
            if not lb and not lc and d.connected((x, y), (x, y - 1)): lb = True
            if not rb and not rc and d.connected((x, y), (x, y + 1)): rb = True
            if not ub and not uc and d.connected((x, y), (x - 1, y)): ub = True
            if not db and not dc and d.connected((x, y), (x + 1, y)): db = True
            # We use the connected components to "fuzz" around our endpoints
            # Figure out if we can assign a value
            n = None

            # Exactly 2 are blocked or connected
            if lb and rb: n = "|"
            if ub and db: n = "-"

            if lb and ub and rf and df: n = 'F'
            if lb and db and rf and uf: n = 'L'
            if rb and ub and lf and df: n = '7'
            if rb and db and lf and uf: n = 'J'

            if lc and rc: n = "-"
            if uc and dc: n = "|"

            if lc and uc: n = "J"
            if lc and dc: n = "7"
            if rc and uc: n = "L"
            if rc and dc: n = "F"

            # Continue if any character moved.
            if n:
                finished = False
                board[(x, y)] = n
                # print((x, y), "lb:", lb, "rb:", rb, "ub:", ub, "db:", db, "lc:", lc, "rc:", rc, "uc:", uc)
                #printboard(board)
                # Merge the points around the new character
                if n in "J7-" and (p2 := (x, y - 1)) in board: d.union((x, y), p2)
                if n in "LF-" and (p2 := (x, y + 1)) in board: d.union((x, y), p2)
                if n in "JL|" and (p2 := (x - 1, y)) in board: d.union((x, y), p2)
                if n in "7F|" and (p2 := (x + 1, y)) in board: d.union((x, y), p2)
    return print_time(board)

print(solve2(ex1))
print(solve2(ex2))
print(solve2(big))
