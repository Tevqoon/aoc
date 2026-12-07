def parse_line(line):
    if "between" in line:
        obj, rest = line.split(" is between ")
        pt1, pt2 = rest.split(" and ")
        return obj, ("bt", (pt1, pt2))
    elif "is at" in line:
        obj, coords = line.split(" is at ")
        x, y = coords.split(",")
        return obj, ("at", ((int(x), int(y))))
    elif "from" in line:
        obj, rest = line.split(" is ")
        coords, pt = rest.split(" from ")
        x, y = coords.split(",")
        return obj, ("fr", ((int(x), int(y)), pt))
    else:
        assert False

def parse(data):
    graph = {}
    lines = data.split("\n")
    for line in lines:
        (k, v) = parse_line(line)
        graph[k] = v

    # Go through data again, for each "from" and "between" instruction add the inverse if missing for p2
    for line in lines:
        source, (kind, dt) = parse_line(line)
        # For from, reverse target
        if kind == "fr":
            (dx, dy), target = dt
            if not graph.get(target):
                print("new from: ", target)
                graph[target] = ("fr", ((-dx, -dy), source))
        # Add a new kind of connection, points A B C means that C is A extended through B
        elif kind == "bt":
            A = source
            B, C = dt
            if not graph.get(B):
                graph[B] = ("ex", (C, A))
                print("new between: ", B)
            if not graph.get(C):
                graph[C] = ("ex", (A, B))
                print("new between: ", C)

    return graph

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

# Rolling queue of which object to consider
def solve(graph, start="SHOVEL"):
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

solve(example1)
solve(data)
solve(data, "X")
