import graphviz

def parseline(line):
    source, targets = line.strip().split(": ")
    return source, targets.split(" ")

def parse(data):
    lines = data.strip().split("\n")
    return [parseline(line) for line in lines]


def graph(data):
    dot = graphviz.Graph(engine="sfdp", format="svg")

    for start, targets in data:
        for target in targets:
            dot.edge(start, target)
    dot.render("graph.gv")

ex1r = """jqt: rhn xhk nvd
rsh: frs pzl lsr
xhk: hfx
cmg: qnr nvd lhk bvb
rhn: xhk bvb hfx
bvb: xhk hfx
pzl: lsr hfx nvd
qnr: nvd
ntq: jqt hfx bvb xhk
nvd: lhk
lsr: lhk
rzs: qnr cmg lsr rsh
frs: qnr lhk lsr"""
ex = parse(ex1r)

with open("../input/25.txt") as f:
    data = parse(f.read())

# graph(data)

# From graphviz
excuts = [("hfx", "pzl"), ("bvb", "cmg"), ("nvd", "jqt")] + [("pzl", "hfx"), ("cmg", "bvb"), ("jqt", "nvd")]
cuts = [("xkz", "mvv"), ("hxr", "gbc"), ("pnz", "tmt")] + [("mvv", "xkz"), ("gbc", 'hxr'), ("tmt", "pnz")]
def cut(data, cuts=cuts):
    newdata = []
    for s, ts in data:
        nts = ts.copy()
        for t in ts:
            if (s, t) in cuts:
                nts.remove(t)
        newdata.append((s, nts))
    return newdata

def solve(data, cuts=cuts):
    data = cut(data, cuts)
    points = set()
    for s, ts in data:
        points.add(s)
        for t in ts:
            points.add(t)
    l = len(points)
    g = {s : ts for s, ts in data}
    for s, ts in data:
        for t in ts:
            g[t] = g.get(t, []) + [s]
    component = set()
    stack = [data[0][0]]
    while stack:
        x = stack.pop()
        if x in component:
            continue
        component.add(x)
        stack.extend(g[x])
    c = len(component)
    return c * (l - c)

print(solve(data, cuts))
