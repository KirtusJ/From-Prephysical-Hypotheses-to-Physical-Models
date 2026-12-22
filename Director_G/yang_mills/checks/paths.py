"""Exact lattice combinatorics. No group distribution or spectral claims are inputs."""
from itertools import product
import json


def need(cond, label):
    if not cond:
        raise ArithmeticError(label)


def plus(x, direction, step=1, wrap=None):
    v = list(x)
    v[direction] += step
    if wrap:
        v[direction] %= wrap[direction]
    return tuple(v)


def walk(x):
    return [d for d, count in enumerate(x) for _ in range(count)]


def trees(n):
    total = free = swaps = maximum = 0
    for x in product(range(n), repeat=4):
        for d in range(4):
            if x[d]+1 == n:
                continue
            total += 1
            path = walk(x)+[d]
            cursor = len(path)-1
            vertex = x
            count = 0
            while cursor and path[cursor-1] > d:
                other = path[cursor-1]
                vertex = plus(vertex, other, -1)
                # Lower vertex and diagonally opposite vertex certify that
                # both two-step segments bound a single internal square.
                top = plus(plus(vertex, d), other)
                need(min(vertex)>=0 and max(top)<n, "outside tile")
                path[cursor-1], path[cursor] = d, other
                cursor -= 1
                count += 1
            need(path == walk(plus(x, d)), "wrong endpoint word")
            need(count == sum(x[d+1:]), "wrong number of swaps")
            free += count > 0
            swaps += count
            maximum = max(count, maximum)
    need(total-free == n**4-1, "spanning tree")
    need(maximum == 3*(n-1), "largest strip")
    return [n, total, free, swaps, maximum]


def graph(k, alternating):
    # Four coarse sites in each spatial direction and four consecutive
    # slices of a longer time circle. Include periodic spatial seams.
    shape = (k*4,)*3+(8,)
    edges, faces = set(), set()
    minimum, collisions = k, 0
    for t, dim, v in product(range(4), range(3), product(range(4), repeat=3)):
        x = tuple(i*k for i in v)+(t,)
        count = 0
        for step in range(k):
            oriented = (plus(x, dim, step, shape), dim)
            need(oriented not in edges, "coarse links overlapped")
            edges.add(oriented)
            if step not in (0, k-1) and step % 2 == (t % 2 if alternating else 0):
                count += 1
                y = oriented[0]
                for j in range(4):
                    if j == dim:
                        continue
                    for base in (y, plus(y, j, -1, shape)):
                        face = (base, min(j,dim), max(j,dim))
                        collisions += int(face in faces)
                        faces.add(face)
        minimum = min(minimum, count)
    need(minimum >= (k-2)//2, "insufficient private links")
    return collisions


if __name__ == "__main__":
    cases = []
    for k in (4,5,6,7,8,11):
        good, bad = graph(k, True), graph(k, False)
        need(good == 0 and bad > 0, "temporal parity control")
        cases.append([k,good,bad])
    print(json.dumps(dict(tree=[trees(n) for n in (2,3,4,5,8,12)],
                          graph=cases), indent=2))
