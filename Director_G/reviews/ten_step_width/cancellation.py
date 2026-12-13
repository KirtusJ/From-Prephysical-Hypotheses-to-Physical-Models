"""Build the B5 integer rows and verify sign-peeling and cone certificates."""

from collections import Counter, defaultdict
from itertools import combinations, product
from functools import reduce
from operator import xor


def build(ticks=10, law="vertex"):
    """Use a balanced-radix code for visit differences on the finite visited sites."""
    plaquettes = [(s,y) for s in range(1,ticks-1) for y in range(1-s,s,2)]
    potential = {x:(2*ticks+1)**(x+ticks-1) for x in range(1-ticks,ticks)}
    endpoints = defaultdict(list)
    for steps in product((1,-1), repeat=ticks):
        positions = [0]
        visits, sign, prior = 0, 1, 1
        for direction in steps:
            visits += potential[positions[-1]]
            if prior == direction == -1:
                sign = -sign
            positions.append(positions[-1]+direction)
            prior = direction
        side = sum(1<<i for i,(s,y) in enumerate(plaquettes) if positions[s]>y)
        endpoints[positions[-1],prior].append((visits,sign,side))
    rows = defaultdict(Counter)
    raw_masks = set()
    pair_count = 0
    for vertex, paths in endpoints.items():
        for (v1,s1,k1),(v2,s2,k2) in combinations(paths,2):
            key = (vertex if law=="vertex" else vertex[0], abs(v1-v2))
            mask = k1^k2
            raw_masks.add(mask)
            rows[key][mask] += s1*s2
            pair_count += 1
    ordered = [{mask:value for mask,value in row.items() if value}
               for _,row in sorted(rows.items())]
    return ordered, len(raw_masks), pair_count


def peel(rows):
    remaining = [row.copy() for row in rows]
    forced, batches = set(), []
    while True:
        wave = set()
        for row in remaining:
            if row and (min(row.values())>0 or max(row.values())<0):
                wave.update(row)
        if not wave:
            return remaining, forced, batches
        batches.append(len(wave))
        forced.update(wave)
        remaining = [{k:v for k,v in row.items() if k not in wave} for row in remaining]


def check_cone(rows, weights):
    accumulated = Counter()
    for index,weight in weights:
        if type(index) is not int or not 0<=index<len(rows) or type(weight) is not int:
            raise ValueError("Invalid cone multiplier")
        for mask,value in rows[index].items():
            accumulated[mask] += weight*value
    if any(v<0 for v in accumulated.values()):
        raise ValueError("Cone product contains a negative coefficient")
    return {k for k,v in accumulated.items() if v>0}


def span(basis):
    return {reduce(xor,chosen,0) for k in range(len(basis)+1) for chosen in combinations(basis,k)}


if __name__=="__main__":
    from pathlib import Path
    import json
    rows, raw_masks, pairs = build()
    rem, forced, waves = peel(rows)
    nonempty = [r for r in rem if r]
    extras = check_cone(nonempty,json.loads(Path(__file__).with_name("cone.json").read_text()))
    live = [r for r in rem if set(r).difference(extras)]
    print("vertex rows, occurring masks, pairs:",len(rows),raw_masks,pairs)
    print("nonzero columns:",len(set().union(*rows)))
    print("peel wave sizes:",waves,"active rows:",len(nonempty))
    print("proved zero by peeling and cone:",len(forced),len(extras),"remaining rows:",len(live))
    print("four-dimensional subspace forced:",span([1,2,0x880,0x410000])-{0} <= forced)
