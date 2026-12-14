import heapq
from itertools import chain, count

# Idea: Do djikstra on the whole state of the board. Instead of neighbors,
# If needed, upgrade to A* with the heuristic being 1 - # of the crabs in the end, in particular that don't need to move
# (eg) the left A and bottom C in the sample
# Given the way they move, we can also consider a "simplified" state contra seeing the search through the full board
# Namely, consider the hallway as a list and each bucket as 2 slots.
# Then each class of amphipod can move only in one of two ways,
# from room to hallway, or from hallway to room

# Naively, it also seems like any time one can move into a room, it should
# (in the sense that waiting longer would produce an at best equivalent solution)

# TODO: This works now, but there are two quite "easy" potential improvements.
# First, it seems like the original idea of simply having a list of the corridor rather than a frozenset
# Second, A* seems promising.
# In particular, whenever a crab moves out of the room, we can immediately compute its cost to find its way to the target
# (since each crab moves at most once), and use that as the heuristic
# Pruning deadlocked states would also work. As-is, everything works fast enough for this not to be needed.

def parse(lines):
    # Pair of rooms, corridor
    # Each room is a pair of its position and its inhabitants
    crabs = lines[2:-1]
    rooms = frozendict({i - 1 : crabs for i, crabs in enumerate(zip(*crabs)) if crabs[0] != "#"})  # noqa: F821
    return rooms

targets = {"A" : 2, "B" : 4, "C" : 6, "D" : 8}
sources = {v : k for k, v in targets.items()}

def neighbors(state, roomsize):
    corr, rooms = state
    candidates = []

    # See where each crab in a room can move
    for n, room in rooms.items():
        if not room:
            continue
        source = sources[n]
        if all(c == source for c in room): # All crabs in the room already correct
            continue
        crab = room[0]

        roomsteps = roomsize - len(room) + 1 # To get to the cell outside the room
        # First try moving the crab directly to its target room
        target = targets[crab]
        room2 = rooms[target]
        if all(c == crab for c in room2):
            candidate = (corr, rooms | {n : room[1:], target : tuple([crab] + list(room2))})
            dx = abs(target - n)
            roomsteps2 = roomsize - len(room2)
            steps = roomsteps + dx + roomsteps2
            lo, hi = sorted((n, target))
            if not any(lo < i < hi for i, _ in corr): # Delete blocking
                return [(steps, crab, candidate)] # Greedily move crabs to target rooms

        # Otherwise try all positions
        left_limit  = max(i for (i, _) in chain([(-1, 0)], corr) if i < n) + 1
        right_limit = min(i for (i, _) in chain(corr, [(11, 0)]) if i > n) - 1
        for i in chain(range(left_limit, n), range(n + 1, right_limit + 1)):
            if i in sources: # Can't stop in front of the others either
                continue
            steps = abs(i - n) + roomsteps
            candidate = (corr | {(i, crab)}, rooms | {n : room[1:]})
            candidates.append((steps, crab, candidate))

    # See if any crabs in corridor can move to home room
    for n, crab in corr:
        target = targets[crab]
        room = rooms[target]
        if any(c2 != crab for c2 in room):
            continue
        lo, hi = sorted((n, target))
        if any(lo < i < hi for i, _ in corr): # Delete blocking
            continue
        dx = abs(target - n)
        steps = dx + roomsize - len(room)
        candidate = (corr - {(n, crab)}, rooms | {target : tuple([crab] + list(room))})
        candidates.append((steps, crab, candidate))

    return candidates

costs = {"A" : 1, "B" : 10, "C" : 100, "D" : 1000}
def endp(rooms):
    return all(all(x == sources[n] for x in room) for n, room in rooms.items())

def search(start, roomsize):
    start = (frozenset(), start)
    table = {start : 0}
    counter = count()
    heap = [(0, next(counter), start)]

    while heap:
        c, _, state = heapq.heappop(heap)

        if c > table[state]:
            continue
        if not state[0] and endp(state[1]):
            return c

        for steps, crab, state2 in neighbors(state, roomsize):
            d1 = table.get(state2, float("+inf"))
            d2 = c + steps * costs[crab]
            if d2 < d1:
                table[state2] = d2
                heapq.heappush(heap, (d2, next(counter), state2))
    assert False

def solve1(start):
    return search(start, 2)

def solve2(start):
    return search(start, 4)

sampler = ["#############", "#...........#", "###B#C#B#D###", "  #A#D#C#A#", "  #########"]
sample = parse(sampler)

addition = ["  #D#C#B#A#\n", "  #D#B#A#C#\n"]

with open("../input/23.txt") as f:
    dataraw = f.readlines()
    data = parse(dataraw)
    data2raw = dataraw[:3] + addition + dataraw[3:]
    data2 = parse(data2raw)

sample2r = sampler[:3] + addition + sampler[3:]
sample2 = parse(sample2r)

print(solve1(sample))
print(solve2(sample2))

print(solve1(data))
print(solve2(data2))
