"""Check the extremal pair in the coherent-law converse using signed path areas."""
from collections import defaultdict
from itertools import product


def audit(t):
    by_row = defaultdict(list)
    for word in product((1,-1), repeat=t):
        left = word.count(-1)
        if word[-1] < 0 or not 1 <= left <= t-2:
            continue
        x, area, visits = 0, 0, [0]*(2*t+1)
        for step in word:
            visits[t+x] += 1
            area += x
            x += step
        last = max(i for i, step in enumerate(word,1) if step < 0)
        by_row[left].append((word,last,area,tuple(visits)))

    tested = 0
    for j, paths in by_row.items():
        i = t-j
        anchor, = [p for p in paths if p[3][t+i-1]]
        assert anchor[0] == (1,)*(i-1) + (-1,)*j + (1,)
        for k in range(j,t):
            group = [p for p in paths if p[1] == k]
            best = min(p[2] for p in group)
            winner, = [p for p in group if p[2] == best]
            if k != j:
                assert best == previous + 2
            previous = best
            assert winner[0] == (-1,)*(j-1) + (1,)*(k-j) + (-1,) + (1,)*(t-k)
        # Every possible subset of last-left times whose tag differs from the anchor.
        for bits in range(1, 1 << (t-1-j)):
            partners = [p for p in paths if bits & (1 << (p[1]-j))]
            target = min(p[2] for p in partners)
            chosen, = [p for p in partners if p[2] == target]
            assert sum(p[3] == chosen[3] for p in partners) == 1
            tested += 1
    return tested


if __name__ == "__main__":
    for t in range(3,12):
        print(t, audit(t))
