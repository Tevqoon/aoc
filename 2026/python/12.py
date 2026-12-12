from collections import deque, defaultdict
import heapq
from math import inf
from itertools import chain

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
    s = max(x for x, _ in board) + 1
    s = max(y for y, _ in board) + 1
    s = ""
    for x in range(s):
        for y in range(s):
            s += board[(x, y)]
        s += "\n"
    print(s)

def printm(mundane):
    s = max(x for (x, _) in mundane) + 1
    s = max(y for (y, _) in mundane) + 1
    s = ""
    for x in range(s):
        for y in range(s):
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
            nxt_abs = (x + dx, y + dy)
            if nxt_abs in board and nxt_abs not in dist:
                dist[nxt_abs] = dist[(x, y)] + 1
                queue.append(nxt_abs)
    return dist

fst = lambda x: x[0]
snd = lambda x: x[1]
def process_mundane(mundane):
    top = min(mundane, key=fst)
    bot = max(mundane, key=fst)
    lft = min(mundane, key=snd)
    rgt = max(mundane, key=snd)
    # print(top, bot, lft, rgt)
    from_top = board_bfs(mundane, top)
    from_bot = board_bfs(mundane, bot)
    from_lft = board_bfs(mundane, lft)

    connections = defaultdict(dict)
    if (lr := from_lft.get(rgt)):
        connections[lft][lft] = (lr, "r") # (-) from left to right lands on lefd
        connections[rgt][rgt] = (lr, "l") # (-) from right to left lands on right
    if (ud := from_top.get(bot)):
        connections[top][top] = (ud, "d") # (|) from top to bot lands on top
        connections[bot][bot] = (ud, "u") # (|) from bot to top lands on bot
    if (ul := from_top.get(lft)):
        connections[top][rgt] = (ul, "l") # (7) from top to lft lands on rgt
        connections[lft][bot] = (ul, "u") # (7) from lft to top lands on bot
    if (ur := from_top.get(rgt)):
        connections[top][lft] = (ur, "r") # (F) from top to right lands on left
        connections[rgt][bot] = (ur, "u") # (F) from rgt to top lands on bot
    if (dr := from_bot.get(rgt)):
        connections[bot][lft] = (dr, "r") # (L) from bot to rgt lands on lft
        connections[rgt][top] = (dr, "d") # (L) from rgt to bot lands on top
    if (dl := from_bot.get(lft)):
        connections[bot][rgt] = (dl, "l") # (J) from bot to lft lands on rgt
        connections[lft][top] = (dl, "d") # (J) from lft to bot lands on top
    return connections

# print(process_mundane(mun1))

def mundanes_recursives(schematic):
    mundanes = {name : process_mundane(mundane) for (name, (_, mundane)) in schematic.items()}
    boards = {name : recursive for (name, (recursive, _)) in schematic.items()}
    return boards, mundanes

delta = {"u" : (-1, 0), "d" : (1, 0), "l" : (0, -1), "r" : (0, 1)}
opposite = {"u": "d", "d": "u", "l": "r", "r": "l"}

def board_dijkstra(board, mundanes, starts):
    best = {}
    heap = []
    for d, pos_abs, pos_rel in starts:
        if d < best.get((pos_abs, pos_rel), inf):
            best[(pos_abs, pos_rel)] = d
            heapq.heappush(heap, (d, pos_abs, pos_rel))

    exits = {}
    while heap:
        d, pos_abs, pos_rel = heapq.heappop(heap)
        if d > best.get((pos_abs, pos_rel), inf):
            continue
        for nxt_rel, (cost, direction) in mundanes[board[pos_abs]].get(pos_rel, {}).items():
            if cost is None:
                continue
            nd = d + cost
            x, y = pos_abs
            dx, dy = delta[direction]
            nxt_abs = (x + dx, y + dy)
            if nxt_abs not in board:
                key = (pos_abs, direction, nxt_rel)
                if nd < exits.get(key, inf):
                    exits[key] = nd
                continue
            state = (nxt_abs, nxt_rel)
            if nd < best.get(state, inf):
                best[state] = nd
                heapq.heappush(heap, (nd, nxt_abs, nxt_rel))
    return exits

def solve_lr(board, connections):
    starts = [(0, (x, y), (xr, yr))
              for (x, y), c in board.items() if y == 0
              for (xr, yr) in connections[c] if yr == 0]
    exits = board_dijkstra(board, connections, starts)
    print(exits)
    return min(d for (_, direction, _), d in exits.items() if direction == "r")

def expand_board(board, prev_connections, s):
    mx = max(x for x, _ in board) + 1
    my = max(y for _, y in board) + 1
    connections = defaultdict(dict)

    for (x, y), c in board.items():
        for (rx, ry) in prev_connections[c]:
            edge = ((y == 0 and ry == 0) or (y == my - 1 and ry == s - 1) or
                    (x == 0 and rx == 0) or (x == my - 1 and rx == s - 1))
            if not edge:
                continue

            entry = (x * s + rx, y * s + ry)
            exits = board_dijkstra(board, prev_connections, [(0, (x, y), (rx, ry))])
            for ((ex, ey), d, (lx, ly)), cost in exits.items():
                dx, dy = delta[d]
                nx, ny = (((ex + dx) % mx) * s + lx, ((ey + dy) % my) * s + ly)
                exit_cell = ((nx - dx) % (mx * s), (ny - dy) % (my * s))
                if exit_cell == entry:
                    continue
                if (nx, ny) not in connections[entry] or cost < connections[entry][(nx, ny)][0]:
                    connections[entry][(nx, ny)] = (cost, d)
    return connections

def expand(boards, connections, size):
    new_connections = {}
    for name, board in boards.items():
        new_connections[name] = expand_board(board, connections, size)
    return new_connections


exb, exm = mundanes_recursives(ex)
# print(solve_lr(exb["T"], exm))

# print(expand_board(exb["T"], exm))
# print(expand(exb, exm))

def solve(boards, connections):
    size0 = max(boards["T"], key=fst)[0] + 1
    size = size0
    for i in range(8):
        connections = expand(boards, connections, size)
        size *= size0
        print(i)
        # print(connections)
    return solve_lr(boards["T"], connections) - 1

print(solve(exb, exm))

bigb, bigm = mundanes_recursives(big)
print(solve(bigb, bigm))
# The crux of the issue is that when we're assembling the boards, they don't always align perfectly
# In principle, on every level we might need to try all of the mundanes
# I think the way to solve this is to actually maintain entry and exit coordinates in every level
# I.e. for mundanes, they are all rectangular so the coordinates can only be in the middle
# One layer up, each cell can be an entry point, but since all of the cells are mundanes, they always have one entry/exit on each side.
# But! Herein lies the issue. In principle, on layer 1, we can have multiple paths from each direction to each other direction, which might not be aligned.
# So what we really need to keep track of is each direction's entry point and its endpoints.
# I.e., instead of a general neighbor system going udlr, we can keep a "larger" coordinate system
# where each cell has its relative entry and exit points, as well as the cost to go there.
# So we will save data of the form (entry_coordinate, entry_direction, cost, exit_coordinate, exit_direction)
# Every layer is N x previous layer, so instead of considering "every" entry point it will be better to store only the ones that actually connect to some exit point on the previous level
# We can consider the mundane boards the same way.
# Every level becomes blocks
# This also simplifies the end result because we just filter over the possible paths for those that start from the left and end on the right - the latter works since the end result needs to
# This further removes one layer of processing because we can transform the mundanes into the same format that recurses will use.
