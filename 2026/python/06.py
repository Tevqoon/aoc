import graphviz

def parse(line):
    source, targets = line.strip().split("-")
    return int(source), [int(target) for target in targets.split(",")]

with open("../input/06.txt") as f:
    data = [parse(line) for line in f]

sample = [parse(x) for x in ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]]
print(sample)

def graph(data):
    dot = graphviz.Graph(engine="neato")
    for start, targets in data:
        for target in targets:
            dot.edge(str(start), str(target))
    dot.render("graph.gv")

graph(data)
# Annotated graph by hand
