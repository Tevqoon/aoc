import heapq
from itertools import chain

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
    rooms = {i - 1 : [c1, c2] for i, (c1, c2) in enumerate(zip(crabs1, crabs2)) if c1 != "#"}
    return rooms

targets = {"A" : 2, "B" : 4, "C" : 6, "D" : 8}
sources = {v : k for k, v in targets.items()}
costs = {"A" : 1, "B" : 10, "C" : 100, "D" : 1000}
# end = {2 : ["A", "A"], 4 : ["B", "B"], 6 : ["C", "C"], 8 : ["D", "D"]}
end = ((2, "A", "A"), (4, "B", "B"), (6, "C", "C"), (8, "D", "D"))

def neighbors(state):
    corr, rooms = state
    candidates = []

    # See if any crabs can move to home room
    for n, crab in corr:
        target = targets[crab]
        room = rooms[target]
        if any(c2 != crab for c2 in room):
            continue
        dx = abs(target - n)
        steps = dx + 2 - len(room)
        candidate = (corr - {(n, crab)}, rooms | {target : [crab] + room})
        candidates.append((steps, candidate))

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
            steps = abs(i - n) + roomsteps
            candidate = (corr | {(i, crab)}, rooms | {n : room[1:]})
            candidates.append((steps, candidate))
    return candidates


def h(coords, end):
    pass

def search(start, end=end):
    chunks = []
    start = []
    end = []

    # They need to be hashable
    start, end = tuple(start), tuple(end)

    # We don't generate neighbors that go to # anyway
    table = {start : 0}
    stack = [(0, start)]
    while stack:

        _, coords = heapq.heappop(stack)
        # print(coords, stack)
        if coords == end:
            break
        neighs = neighbors(coords, chunks)
        # print(neighs)
        for neigh in neighs:
            d1 = table.get(neigh, float("+inf"))
            d2 = table.get(coords, float("+inf")) + 1
            if d2 < d1:
                table[neigh] = d2
                heapq.heappush(stack, (d2, neigh))
    # print(table)
    return table[end]



sampler = """#############
#...........#
###B#C#B#D###
  #A#D#C#A#
  #########"""
sample = parse(sampler)
print(sample)
for candidate in neighbors((set(), sample)):
    print(candidate)
