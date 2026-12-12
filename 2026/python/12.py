import heapq
from collections import deque
from math import inf


def parse(data):
    rooms = data.strip().split("\n\n\n")
    schematic = {}
    for room in rooms:
        nameR, recursiveR, mundaneR = room.split("\n\n")
        name = nameR[-3] # Assume 1 letter names
        recursive = {(x, y) : c
                     for (x, line) in enumerate(recursiveR.split("\n"))
                     for (y, c) in enumerate(line) }
        mundane = {(x, y)
                   for x, line in enumerate(mundaneR.split("\n"))
                   for y, c in enumerate(line) if c == "."}
        schematic[name] = (recursive, mundane)
    return schematic

with open("../input/12ex.txt") as f:
    ex = parse(f.read())

with open("../input/12.txt") as f:
    big = parse(f.read())

def printb(board):
    mx = max(x for x, _ in board) + 1
    my = max(y for y, _ in board) + 1
    s = ""
    for x in range(mx):
        for y in range(my):
            s += board[(x, y)]
        s += "\n"
    print(s)

def printm(mundane):
    mx = max(x for (x, _) in mundane) + 1
    my = max(y for (y, _) in mundane) + 1
    s = ""
    for x in range(mx):
        for y in range(my):
            s += "." if (x, y) in mundane else "#"
        s += "\n"
    print(s)

mun1 = ex["T"][1]

neigh = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def board_bfs(board, start):
    dist = {start: 1}
    queue = deque([start])
    while queue:
        (x, y) = queue.popleft()
        for dx, dy in neigh:
            nxt = (x + dx, y + dy)
            if nxt in board and nxt not in dist:
                dist[nxt] = dist[(x, y)] + 1
                queue.append(nxt)
    return dist

fst = lambda x: x[0]
snd = lambda x: x[1]
# inf = float('inf')
def process_mundane(mundane):
    top = min(mundane, key=fst)
    bot = max(mundane, key=fst)
    lft = min(mundane, key=snd)
    rgt = max(mundane, key=snd)
    # print(top, bot, lft, rgt)
    from_top = board_bfs(mundane, top)
    from_bot = board_bfs(mundane, bot)
    from_lft = board_bfs(mundane, lft)
    lr = from_lft.get(rgt, inf)
    ud = from_top.get(bot, inf)
    ul = from_top.get(lft, inf)
    ur = from_top.get(rgt, inf)
    dr = from_bot.get(rgt, inf)
    dl = from_bot.get(lft, inf)
    return {"lr" : lr, "rl" : lr,
            "ud" : ud, "du" : ud,
            "ul" : ul, "lu" : ul,
            "ur" : ur, "ru" : ur,
            "dr" : dr, "rd" : dr,
            "dl" : dl, "ld" : dl}

def mundanes_recursives(schematic):
    mundanes = {name : process_mundane(mundane) for (name, (_, mundane)) in schematic.items()}
    recursives = {name : recursive for (name, (recursive, _)) in schematic.items()}
    return mundanes, recursives

delta = {"u" : (-1, 0), "d" : (1, 0), "l" : (0, -1), "r" : (0, 1)}
opposite = {"u": "d", "d": "u", "l": "r", "r": "l"}

def board_mundane_bfs(board, mundanes, start):
    """Search from a specific spot."""
    best = {start : 0}
    heap = [(0, start[0], start[1])]
    while heap:
        d, pos, side = heapq.heappop(heap)
        if d > best.get((pos, side), inf):
            continue
        cost = mundanes[board[pos]]
        x, y = pos
        for to, (dx, dy) in delta.items():
            c = cost.get(side + to)
            if c == None or c == inf:
                continue
            nxt = (x + dx, y + dy)
            if nxt not in board:
                continue
            state = (nxt, opposite[to])
            nd = d + c
            if nd < best.get(state, inf):
                best[state] = nd
                heapq.heappush(heap, (nd, nxt, opposite[to]))
    return best

def board_mundane_dijkstra(board, mundanes, start):
    """start = (pos, entry_side).
    Returns {(pos, exit_side): cost}, where cost includes crossing pos itself."""
    (x, y), entry = start
    dx, dy = delta[entry]
    prev = (x + dx, y + dy)
    best = {}
    heap = [(0, prev, opposite[entry])]
    while heap:
        d, pos, out = heapq.heappop(heap)
        if d > best.get((pos, out), inf):
            continue
        dx, dy = delta[out]
        nxt = (pos[0] + dx, pos[1] + dy)
        if nxt not in board:
            continue
        cost = mundanes[board[nxt]]
        for to in delta:
            c = cost.get(opposite[out] + to)
            if c is None or c == inf:
                continue
            state = (nxt, to)
            nd = d + c
            if nd < best.get(state, inf):
                best[state] = nd
                heapq.heappush(heap, (nd, nxt, to))
    return best

exm, exr = mundanes_recursives(ex)
# printb(exr["T"])
print(board_mundane_dijkstra(exr["T"], exm, ((2, 0), "l")))

# The crux of the issue is that when we're assembling the boards, they don't always align perfectly
# In principle, on every level we might need to try all of the mundanes
# I think the way to solve this is to actually maintain entry and exit coordinates in every level
# I.e. for mundanes, they are all rectangular so the coordinates can only be in the middle
# One layer up, each cell can be an entry point, but since all of the cells are mundanes, they always have one entry/exit on each side.
# But! Herein lies the issue. In principle, on layer 1, we can have multiple paths from each direction to each other direction, which might not be aligned.
# So what we really need to keep track of is each direction's entry point and its endpoints.
# I.e., instead of a general neighbor system going udlr,
