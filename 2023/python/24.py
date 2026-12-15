def parse(stone):
    p, v = stone.strip().split(" @ ")
    pt = Vec(int(x) for x in p.split(","))
    pv = Vec(int(x) for x in v.split(","))
    return (pt, pv)

class Vec:
    def __init__(self, c):
        self.c = tuple(c)

    def __repr__(self):
        return f"Vec({self.c})"

    def __add__(self, other):
        (x1, y1, z1), (x2, y2, z2) = self.c, other.c
        return Vec(((x1 + x2), (y1 + y2), (z1 + z2)))

    def __neg__(self):
        x, y, z = self.c
        return Vec((-x, -y, -z))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        x1, y1, z1 = self.c
        if isinstance(other, Vec):  # componentwise, as in the original
            x2, y2, z2 = other.c
            return Vec(((x1 * x2), (y1 * y2), (z1 * z2)))
        return Vec((x1 * other, y1 * other, z1 * other))  # scalar

    __rmul__ = __mul__  # scalar * Vec

    def __truediv__(self, k):
        x, y, z = self.c
        return Vec((x / k, y / k, z / k))

    def dot(self, other):
        (x1, y1, z1), (x2, y2, z2) = self.c, other.c
        return x1 * x2 + y1 * y2 + z1 * z2

    __matmul__ = dot  # a @ b

    def cross(self, other):
        (x1, y1, z1), (x2, y2, z2) = self.c, other.c
        return Vec((y1 * z2 - z1 * y2,
                    z1 * x2 - x1 * z2,
                    x1 * y2 - y1 * x2))

# View relative to stone 0
def solve(stones):
    (P0, V0), (P1, V1), (P2, V2), *_ = stones

    # Relative to hailstone 0
    p1, v1 = P1 - P0, V1 - V0
    p2, v2 = P2 - P0, V2 - V0

    # Collision times
    t1 = -(p1.cross(p2)).dot(v2) / (v1.cross(p2)).dot(v2)
    t2 = -(p1.cross(p2)).dot(v1) / (p1.cross(v2)).dot(v1)

    # Collision points in absolute coordinates
    c1 = P1 + V1 * t1
    c2 = P2 + V2 * t2

    v = (c2 - c1) / (t2 - t1)
    p = c1 - v * t1
    return sum(p.c)

ex1r = """19, 13, 30 @ -2,  1, -2
18, 19, 22 @ -1, -1, -2
20, 25, 34 @ -2, -2, -4
12, 31, 28 @ -1, -2, -1
20, 19, 15 @  1, -5, -3"""
ex1 = [parse(stone) for stone in ex1r.strip().split("\n")]

with open("../input/24.txt") as f:
    data = [parse(stone) for stone in f]

print(solve(data))
