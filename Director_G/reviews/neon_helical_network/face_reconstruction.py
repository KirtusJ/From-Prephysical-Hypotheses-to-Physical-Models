"""Exact clock arithmetic on an open triangulated square; no phase unwrapping."""
from collections import defaultdict, deque
from itertools import product
from random import Random


def mesh(length):
    faces = {}
    for x, y in product(range(length), repeat=2):
        diagonal = (x+1, y+1, "SW")
        faces[x, y, "A"] = [(x,y,"E"), (x+1,y,"N"), diagonal]
        faces[x, y, "B"] = [(x,y,"N"), (x,y+1,"E"), diagonal]
    return faces


def relative_data(faces, links, order):
    incident = defaultdict(list)
    values = {}
    for face, edges in faces.items():
        values[face] = sum(links[edge] for edge in edges) % order
        for edge in edges:
            incident[edge].append(face)
    ratios = {}
    for adjacent in incident.values():
        if len(adjacent) == 2:
            a, b = sorted(adjacent, key=lambda face: face[2])
            ratios[a,b] = (values[a] - values[b]) % order
    return values, ratios


def reconstruct(ratios, anchor, value, order):
    graph = defaultdict(list)
    for (a,b), diff in ratios.items():
        graph[b].append((a,diff))
        graph[a].append((b,-diff))
    measured = {anchor:value}
    queue = deque([anchor])
    while queue:
        here = queue.popleft()
        for there, offset in graph[here]:
            implied = (measured[here] + offset) % order
            if there in measured:
                if measured[there] != implied:
                    raise ValueError("Inconsistent comparison cycle")
            else:
                measured[there] = implied
                queue.append(there)
    return measured


if __name__ == "__main__":
    order = 6
    faces = mesh(6)
    rng = Random(321)
    links = {edge:rng.randrange(order) for edges in faces.values() for edge in edges}
    values, ratios = relative_data(faces, links, order)
    anchor = next(iter(faces))
    assert reconstruct(ratios, anchor, values[anchor], order) == values
    for shift in range(order):
        changed = {edge:(value + shift*(edge[2]=="E")) % order
                   for edge, value in links.items()}
        other, observations = relative_data(faces, changed, order)
        assert observations == ratios
        assert all(other[f] == (v+shift) % order for f,v in values.items())
    # An internal honeycomb edge lies on a dual cycle. A single corrupt ratio fails closure.
    corrupted = ratios.copy()
    pair = ((2,2,"A"),(2,2,"B"))
    corrupted[pair] = (corrupted[pair]+1) % order
    try:
        reconstruct(corrupted, anchor, values[anchor], order)
    except ValueError:
        pass
    else:
        raise AssertionError("A faulty redundant comparison escaped detection")
    assert {3*n % order for n in range(order)} == {0,3}
    # Direct path enumeration checks the phase alias within each common endpoint and tick.
    directions = ((1,0),(0,1),(-1,-1))
    for t in range(8):
        east_counts = {}
        for path in product(range(3), repeat=t):
            endpoint = tuple(sum(directions[j][k] for j in path) for k in (0,1))
            assert east_counts.setdefault(endpoint,path.count(0)) == path.count(0)
    print(f"{len(faces)} faces, {len(ratios)} comparisons, all six hidden offsets verified")
