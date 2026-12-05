"""Exhaust all endpoint-fibre partitions at a site; no register realizability assumption."""
from collections import Counter, defaultdict
from itertools import combinations, product


def partitions(items):
    if not items:
        yield ()
        return
    head, *tail = items
    for blocks in partitions(tail):
        yield ((head,),) + blocks
        for index, block in enumerate(blocks):
            yield blocks[:index] + ((head,) + block,) + blocks[index + 1:]


def site_tests(t):
    paths = defaultdict(list)
    for word in product((1, -1), repeat=t):
        visits = [0] * (2*t+1)
        site, rail, sign = 0, 1, 1
        for direction in word:
            visits[t+site] += 1
            if rail == direction == -1:
                sign *= -1
            site += direction
            rail = direction
        label = ''.join('R' if direction == 1 else 'L' for direction in word)
        paths[site, rail].append((sign, visits, label))
    tested = successes = merged_successes = 0
    for x in range(-t, t+1, 2):
        for left, right in product(partitions(paths[x,-1]), partitions(paths[x,1])):
            tested += 1
            coefficients = Counter()
            for block in left + right:
                for (s, v, _), (r, w, _) in combinations(block, 2):
                    diff = tuple(a-b for a,b in zip(v,w))
                    mode = min(diff, tuple(-a for a in diff))
                    coefficients[mode] += s*r
            if not any(coefficients.values()):
                successes += 1
                merged_successes += any(len(b)>1 for b in left + right)
                if t == 4 and any(len(b)>1 for b in left + right):
                    pairs = {frozenset(path[2] for path in b) for b in left + right if len(b)>1}
                    assert x == 0 and pairs == {frozenset(("RLRL","LRRL")), frozenset(("RLLR","LRLR"))}
    return tested, successes, merged_successes


def register_tests(t):
    edges = {}
    groups = defaultdict(list)
    for word in product((1,-1), repeat=t):
        x, a, sign, mask = 0, 1, 1, 0
        visits = Counter()
        for step, rail in enumerate(word):
            visits[x] += 1
            sign *= -1 if a == rail == -1 else 1
            x += rail
            a = rail
            edge = step, x, rail
            mask |= 1 << edges.setdefault(edge, len(edges))
        groups[x,a].append((mask,sign,visits))
    differences = []
    for (x,_), paths in groups.items():
        for (m,s,v),(n,r,w) in combinations(paths,2):
            d = tuple(v[y]-w[y] for y in range(-t,t+1))
            differences.append((m^n, (x,min(d,tuple(-i for i in d))), s*r))
    one_bit = {0}
    for edge in edges.values():
        column = sum(1<<i for i,(m,_,_) in enumerate(differences) if m & (1<<edge))
        one_bit |= {row ^ column for row in one_bit}
    separated = {0}
    for discrimination in one_bit:
        separated |= {row | discrimination for row in separated}
    full = (1<<len(differences))-1
    valid = []
    for row in separated:
        terms = Counter()
        for i,(_,mode,sign) in enumerate(differences):
            if not row & (1<<i):
                terms[mode] += sign
        if not any(terms.values()):
            valid.append(row)
    assert valid == [full]
    return len(one_bit), len(separated), len(valid)


if __name__ == "__main__":
    for ticks in range(1,5):
        result = site_tests(ticks)
        print(ticks, *result)
        assert result[-1] == int(ticks == 4)
        print("global", ticks, *register_tests(ticks))
