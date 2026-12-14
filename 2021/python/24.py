def parseline(line):
    l = line.strip().split(" ")
    if len(l) == 3 and not l[2] in "xyzw":
        l[2] = int(l[2])
    return l[0], l[1:]

# State = {"x" : n, "y" : n, "z" : n, "w" : n}
# This is destructive on the input data
def step(state, instr, data, inp):
    match instr:
        case "inp":
            r = data[0]
            i = inp[0]
            inp = inp[1:]
            state[r] = int(i)
        case "add":
            r1, v = data
            if type(v) == int:
                state[r1] += v
            elif type(v) == str:
                state[r1] += int(state[v])
        case "mul":
            r1, v = data
            if type(v) == int:
                state[r1] *= v
            elif type(v) == str:
                state[r1] *= int(state[v])
        case "div":
            r1, v = data
            if type(v) == int:
                state[r1] //= v
            elif type(v) == str:
                state[r1] //= int(state[v])
        case "mod":
            r1, v = data
            if type(v) == int:
                state[r1] %= v
            elif type(v) == str:
                state[r1] %= int(state[v])
        case "eql":
            r1, v = data
            if type(v) == int:
                state[r1] = 1 if state[r1] == v else 0
            elif type(v) == str:
                state[r1] = 1 if state[r1] == state[v] else 0
    # print(state, instr, data, inp)

def run(instrs, inp):
    state = {"x" : 0, "y" : 0, "z" : 0, "w" : 0}
    for instr, data in instrs:
        step(state, instr, data, inp)
    return state

def solve1(program):
    for i in range(int(1e14 - 1), int(1e13), -1):
        if i % 100000 == 0:
            print(i)
        n = str(i)
        if "0" in n:
            continue
        s = run(program, n)
        if s["z"] == 0:
            return s, n
    assert False


with open("../input/24.txt") as f:
     prog = [parseline(line) for line in f]

print(solve1(prog))
