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

def parse(data):
    # Pair of rooms, corridor
    # Each room is a pair of its position and its inhabitants
    _, dots, crabs1, crabs2, *_ = data.split("\n")
    # n = dots.count(".")
    rooms = frozendict({i - 1 : (c1, c2) for i, (c1, c2) in enumerate(zip(crabs1, crabs2)) if c1 != "#"})  # noqa: F821
    return rooms

targets = {"A" : 2, "B" : 4, "C" : 6, "D" : 8}
sources = {v : k for k, v in targets.items()}

def neighbors(state):
    corr, rooms = state
    candidates = []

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
        steps = dx + 2 - len(room)
        candidate = (corr - {(n, crab)}, rooms | {target : tuple([crab] + list(room))}) # TODO: Fix unholy
        candidates.append((steps, crab, candidate))

    # See where each crab in a room can move
    for n, room in rooms.items():
        if not room:
            continue
        source = sources[n]
        if all(c == source for c in room): # All crabs in the room already correct
            continue
        crab = room[0]

        roomsteps = 3 - len(room) # To get to the cell outside the room
        left_limit  = max(i for (i, _) in chain([(-1, 0)], corr) if i < n) + 1
        right_limit = min(i for (i, _) in chain(corr, [(11, 0)]) if i > n) - 1
        for i in chain(range(left_limit, n), range(n + 1, right_limit + 1)):
            if i in sources: # Can't stop in front of the others either
                continue
            steps = abs(i - n) + roomsteps
            candidate = (corr | {(i, crab)}, rooms | {n : room[1:]})
            candidates.append((steps, crab, candidate))
    return candidates



def h(coords, end):
    pass

costs = {"A" : 1, "B" : 10, "C" : 100, "D" : 1000}
end = frozendict({2 : ("A", "A"), 4 : ("B", "B"), 6 : ("C", "C"), 8 : ("D", "D")})  # noqa: F821
def search(start, end=end):
    start = (frozenset(), start)
    table = {start : 0}
    counter = count()
    heap = [(0, next(counter), start)]

    while heap:
        c, _, state = heapq.heappop(heap)

        if c > table[state]:
            continue
        if not state[0] and state[1] == end:
            break

        for steps, crab, state2 in neighbors(state):
            d1 = table.get(state2, float("+inf"))
            d2 = c + steps * costs[crab]
            if d2 < d1:
                table[state2] = d2
                heapq.heappush(heap, (d2, next(counter), state2))
    print(len(table), len(heap))
    return table[(frozenset(), end)]


sampler = """#############
#...........#
###B#C#B#D###
  #A#D#C#A#
  #########"""
sample = parse(sampler)
# print(sample)
# for candidate in neighbors((frozenset(), sample)):
#     print(candidate)
# print()
# moved = (frozenset({(0, 'A')}), frozendict({2: ('A',), 4: ('C', 'D'), 6: ('B', 'C'), 8: ('D', 'A')}))
# for candidate in neighbors(moved):
#     print(candidate)

print(search(sample))

with open("../input/23.txt") as f:
    data = parse(f.read())

print(search(data))

addition = """  #D#C#B#A#
  #D#B#A#C#"""
