types = frozenset("|-F7LJ")
nondots = "LJF7|-#"

def parse(raw):
    points = {}
    lines = raw.strip().split("\n")
    mx = len(lines)
    my = len(lines[0])
    for i, line in enumerate(lines):
        for j, x in enumerate(line):
            points[(i, j)] = x
    for i in range(-1, mx + 2):
        points[-1, i] = "#"
        points[mx, i] = "#"
    for j in range(-1, my + 2):
        points[j, -1] = "#"
        points[j, my] = "#"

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

def options(board, i, j, candidates=types):
    candidates = set(candidates)
    if board[i - 1, j] in "#-LJ":
        candidates -= set("|LJ")
    if board[i - 1, j] in "|F7":
        candidates -= set("-F7")

    if board[i + 1, j] in "#-F7":
        candidates -= set("|F7")
    if board[i + 1, j] in "|LJ":
        candidates -= set("-LJ")

    if board[i, j + 1] in "#|FL":
        candidates -= set("-FL")
    if board[i, j + 1] in "-7J":
        candidates -= set("|7J")

    if board[i, j - 1] in "#|J7":
        candidates -= set("-J7")
    if board[i, j - 1] in "-FL":
        candidates -= set("|FL")

    return candidates

def step(board):
    new = board.copy()
    for (i, j), x in board.items():
        if x == ".":
            o = options(board, i, j)
            if len(o) == 1:
                new[i, j] = o.pop()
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

# -|FJL7
def walk(board, cycle, current, frm):
    "Walk the cycle deterministically when possible"
    (x, y) = current
    cycle = list(cycle)
    while not (x, y) in cycle:
        cycle.append((x, y))
        match frm, board[x, y]:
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
            case frm, ".": # Stay put, await new instruction
                return cycle[:-1], (x, y), frm
    return cycle, (x, y), frm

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

def reject(data, walk):
    board, slots = data
    cycle, current, frm = walk
    # Invalid slot or completed cycle too short or incomplete cycle
    return walk[-1] != (0, 0) or len(walk) != slots or current in cycle

def accept(data, walk):
    board, slots = data
    cycle, current, frm = walk
    return  == (0, 0) and len(walk) == slots

def output(data, walk):
    return data, walk

def backtrack(data, walk):
    print(data, walk)
    if reject(data, walk):
        return None
    if accept(data, walk):
        output(data, walk)

    board, slots = data
    cycle, (x1, y1), frm1 = walk
    glyph1 = board[x1, y1]
    (x2, y2), frm2 = nxt(glyph1, (x1, y1), frm1)
    glyph2 = board[x2, y2]
    if glyph2 != ".":
        s = cycle + glyph2, (x2, y2), frm2
        return backtrack(data, s)
    else:
        opt = options(board, x2, y2)
        glyph2 = opt.pop()
        s = cycle + glyph2, (x2, y2), frm2
        while s:
            backtrack






def fill(board, cycle, current, frm, l=1):
    cycle, current, frm = walk(board, cycle, current, frm)
    stack = []
    changes = {}



    if (0, 0) in cycle:
        if "." in board.values():
            return []
        else:
            return [board]
    elif current in cycle:
        return []
    else:
        candidates = []
        i, j = current
        opts = options(board, i, j)
        if not opts:
            return []
        for opt in opts:
            b1 = board.copy()
            b1[i, j] = opt
            if b1:
                candidates.extend(fill(b1, cycle, current, frm, l+1))
        return candidates

def solve2(board):
    slots = len(v for v in board.values if v != "#")
    board = fill_det(board)
    return fill(board, [], (0, 1), "left")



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

len(solve2(big))
# print(solve2(ex2))
# print(solve2(big))
