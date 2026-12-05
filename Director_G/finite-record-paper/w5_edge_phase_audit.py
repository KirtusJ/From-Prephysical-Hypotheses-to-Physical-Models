"""Recheck the review's edge-phase claim using independent signed path pairs."""
from collections import Counter, defaultdict
from itertools import combinations, product

for width in (2, 3):
    groups = defaultdict(list)
    for word in product((-1,1), repeat=5):
        x = tag = 0
        rail = sign = 1
        edges = Counter()
        for t, step in enumerate(word, 1):
            edges[t,x,step] += 1
            x += step
            if step == -1:
                sign *= rail
            if width == 2 and t == 2 and x == 0:
                tag ^= 1 | (2 if step == 1 else 0)
            if width == 3 and t in (1,2) and step == -1:
                tag ^= 1 << (t-1)
            if t == 3 and x != -1 and step == -1:
                tag ^= 1 << (width-1)
            rail = step
        groups[x,rail,tag].append((edges,sign))
    paired = defaultdict(list)
    for (x,rail,tag), paths in groups.items():
        for (a,s),(b,t) in combinations(paths,2):
            diff = tuple(sorted((edge,a[edge]-b[edge]) for edge in a.keys() | b.keys()
                                if a[edge] != b[edge]))
            inverse = tuple((edge,-v) for edge,v in diff)
            paired[x,rail,min(diff,inverse)].append(s*t)
    assert len(groups) == 28 and len(paired) == 2
    assert len({d for x,r,d in paired}) == 1
    assert all(sorted(v) == [-1,1] for v in paired.values())
    print(width, 'bits, common signed edge difference:', next(iter(paired))[2])
