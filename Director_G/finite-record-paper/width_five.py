"""Exhaust five-tick record widths at position and vertex resolution."""
from collections import Counter, defaultdict
from itertools import combinations, product


def pair_data():
    groups = defaultdict(list)
    for h in product((1,-1), repeat=5):
        x, previous, sign = 0, 1, 1
        visits, edges = [0]*9, []
        for tick, a in enumerate(h,1):
            visits[x+4] += 1
            sign *= -1 if previous == a == -1 else 1
            x += a
            edges.append((tick,x,a))
            previous = a
        groups[x,a].append((sign,visits,edges))
    pairs = []
    for (x,a), paths in groups.items():
        for (s,v,e),(r,w,f) in combinations(paths,2):
            d = tuple(i-j for i,j in zip(v,w))
            pairs.append((x,a,min(d,tuple(-i for i in d)),s*r,set(e)^set(f)))
    return pairs


def solve():
    pairs = pair_data()
    one = {0: ()}
    for edge in sorted(set.union(*(p[-1] for p in pairs))):
        col = sum(1<<i for i,p in enumerate(pairs) if edge in p[-1])
        for val, recipe in list(one.items()):
            candidate = recipe + (edge,)
            if val^col not in one or len(candidate)<len(one[val^col]):
                one[val^col] = candidate
    reachable = {0: ()}
    minimum = {0: 0}
    full = (1<<len(pairs))-1
    # The one-bit signatures form a binary vector space. A basis of a register's
    # span produces the same union of supports as all its bits.
    rank = len(one).bit_length()-1
    assert len(one) == 1 << rank
    for b in range(1,rank+1):
        previous = reachable.copy()
        for old, choices in previous.items():
            for bit, recipe in one.items():
                value = old | bit
                if value not in reachable:
                    reachable[value] = choices+(recipe,)
                    minimum[value] = b
    totals = Counter()
    examples = {}
    for value, b in minimum.items():
        pos, vert = Counter(), Counter()
        for i,(x,a,d,sign,_) in enumerate(pairs):
            if not value & (1<<i):
                pos[x,d] += sign
                vert[x,a,d] += sign
        key = (b, value==full, not any(pos.values()), not any(vert.values()))
        totals[key] += 1
        examples.setdefault(key, reachable[value])
    print("one-bit signatures",len(one),"partitions",len(reachable))
    for key in sorted(totals):
        if key[2]:
            print("minimum width, full separation, position, vertex:",key,
                  "count", totals[key], "example", examples[key])
    assert len(reachable) == 679
    passing = {key: number for key,number in totals.items() if key[2]}
    assert passing == {(2,False,True,True):1, (3,True,True,True):1}
    return totals


def verify_encoding():
    fibres = defaultdict(dict)
    for h in product((1,-1),repeat=5):
        x2 = h[0]+h[1]
        third = h[2] == -1 and x2+h[2] != -1
        original = int(h[0]<0) + 2*int(h[1]<0) + 4*third
        u = int(x2==0)
        v = int(x2==0 and h[1]==1) ^ third
        key = sum(h), h[-1]
        compressed = u + 2*v
        lookup = fibres[key]
        assert lookup.setdefault(original,compressed) == compressed
    assert sum(map(len,fibres.values())) == 28
    assert all(len(m)==len(set(m.values())) for m in fibres.values())
    print("Original-to-two-bit relabeling is bijective in every final vertex.")


if __name__ == "__main__":
    solve()
    verify_encoding()
