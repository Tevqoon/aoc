def parse_line(line):
    if "between" in line:
        obj, rest = line.split(" is between ")
        pt1, pt2 = rest.split(" and ")
        return "bt", (obj, (pt1, pt2))
    elif "is at" in line:
        obj, coords = line.split(" is at ")
        x, y = coords.split(",")
        return "at", (obj, ((int(x), int(y))))
    elif "from" in line:
        obj, rest = line.split(" is ")
        coords, pt = rest.split(" from ")
        x, y = coords.split(",")
        return "fr", (obj, (int(x), int(y)), pt)
    else:
        assert False

def parse(data): # Just the instructions
    lines = data.split("\n")
    instructions = [parse_line(line) for line in lines]
    ats = [data for kind, data in instructions if kind == "at"]
    froms = [("fr", data) for kind, data in instructions if kind == "fr"]
    betweens = [("bt", data) for kind, data in instructions if kind == "bt"]
    return ats, froms, betweens

with open("../input/07.txt") as f:
    data = parse(f.read().strip())

example1raw = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
example1 = parse(example1raw)

def solve(instructions, start="SHOVEL"):
    ats, froms, betweens = instructions
    graph = {}
    for obj, (x, y) in ats:
        graph[obj] = (x, y)
    froms2 = [] # Reverse source and target
    for kind, (obj, (dx, dy), pt) in froms:
        froms2.append((kind, (pt, (-dx, -dy), obj)))
    # We never got to a solution here
    # It seems that the final result is somehow coupled together
    # What we really have is a system of equations
    # shoots = []
    # for kind, (B, (A, C)) in betweens:
    #     shoots.append(("sh", (C, (A, B))))
    #     shoots.append(("sh", (A, (C, B))))

    count = 0
    queue = froms + froms2 + betweens
    while queue and not graph.get(start):

        # print(queue)
        # print(graph)
        count += 1
        if count >= 10e4:
            print("Exceeded!")
            print(len(queue))
            return None
        kind, data = queue.pop(0)
        match kind:
            case "fr":
                p1, (dx, dy), p2 = data
                if graph.get(p1):
                    continue
                elif graph.get(p2):
                    (x, y) = graph[p2]
                    graph[p1] = (x + dx, y + dy)
                else:
                    queue.append(("fr", (p1, (dx, dy), p2)))
            case "bt":
                B, (A, C) = data
                if graph.get(B):
                    continue
                pA = graph.get(A)
                pC = graph.get(C)
                if pA and pC:
                    (x1, y1) = pA
                    (x2, y2) = pC
                    graph[B] = ((x1 + x2) // 2, (y1 + y2) // 2)
                else:
                    queue.append(("bt", (B, (A, C))))
            case "sh":
                C, (A, B) = data
                if graph.get(C):
                    continue
                pA, pB = graph.get(A), graph.get(B)
                if pA and pB:
                    print("Got here!")
                    return None
    x, y = graph.get(start)
    return f"{x},{y}"


    # Keep a rolling queue of objects - if its source and destination are satisfiable, put it in the graph
    # Otherwise, send it on the way again.
    # We might have some points which cannot be specified, so return as soon as start has a position

    # Seems like we don't make any progress like this. In particular


# Rolling queue of which object to consider
def solve_old(graph, start="SHOVEL"):
    pos = {x : None for x in graph}
    q = [start]
    while q:
        pt = q.pop(0)
        kind, data = graph[pt]
        match kind:
            case "bt":
                p1, p2 = data
                pos1 = pos.get(p1)
                pos2 = pos.get(p2)
                if pos1 and pos2:
                    (x1, y1) = pos1
                    (x2, y2) = pos2
                    pos[pt] = ((x2 + x1) // 2, (y2 + y1) // 2)
                else: # Check them again
                    q.append(p1)
                    q.append(p2)
                    q.append(pt)
            case "at":
                (x, y) = data
                if not pos.get(pt):
                    pos[pt] = (x, y)
            case "fr":
                (dx, dy), p1 = data
                if pos.get(p1):
                    (x, y) = pos[p1]
                    pos[pt] = (x + dx, y + dy)
                else:
                    q.append(p1)
                    q.append(pt)
            case "ex":
                A, B = data
                pos1 = pos.get(A)
                pos2 = pos.get(B)
                if pos1 and pos2:
                    (x1, y1) = pos1
                    (x2, y2) = pos2
                    dx, dy = x2 - x1, y2 - y1
                    pos[pt] = (x2 + dx, y2 + dy)
                else:
                    q.append(A)
                    q.append(B)
                    q.append(pt)
    x, y = pos[start]
    print(f"{x},{y}")

print(solve(example1))
assert solve(example1) == "10185,13797"
print(solve(data))
assert solve(data) == "11866,13526"
solve(data, "X")
