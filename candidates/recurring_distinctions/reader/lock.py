"""Passive table tests and port accounting. Run with python -IBO lock.py."""
from collections import Counter
from itertools import product

states = (0, 1, 2, 5, 3, 7, 6, 4)
succ = dict(zip(states, states[1:] + states[:1]))
pairs = tuple(product(range(8), range(2)))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def table(mask):
    return {(q, u): ((2*q+u) % 8) ^ (4 if u != succ[q] % 2 and mask >> q & 1 else 0)
            for q, u in pairs}


def lock(t):
    live = {(p, q) for p in states for q in states if p != q}
    for n in range(1, 57):
        live = {(succ[p], t[q, succ[p] % 2]) for p, q in live}
        live = {(p, q) for p, q in live if p != q}
        if not live:
            return n
    return 0  # A path with 57 off-diagonal vertices repeats one.


def run(mask):
    word = ''.join(str((mask >> (p^4)) & 1) for p in states)
    return 3 + max(map(len, (word*2).split('0'))) if '0' in word else 0


def audit():
    counts, balanced = Counter(), Counter()
    for mask in range(256):
        t = table(mask)
        check(all(t[q, succ[q] % 2] == succ[q] for q in states), "passive")
        n = lock(t)
        check(n == run(mask), "run law")
        counts[n] += 1
        lifts = {(t[q,u], u ^ (succ[q] % 2)) for q,u in pairs}
        rev = len(lifts) == 16
        check(rev == (set(Counter(t.values()).values()) == {2}), "balance")
        check(rev == all((mask >> a ^ mask >> b) & 1 == 0
                         for a,b in ((0,2),(1,7),(3,5),(4,6))), "pair rule")
        if rev:
            balanced[n] += 1
    check([counts[i] for i in range(11)] == [1,0,0,1,46,84,60,32,16,8,8], "lock counts")
    check([balanced[i] for i in range(11)] == [1,0,0,1,2,3,6,0,1,2,0], "reversible counts")
    check(lock(table(40)) == 4 and table(0)[3,0] != table(40)[3,0], "reversible rival")
    print("PASS", dict(sorted(counts.items())), dict(sorted(balanced.items())))


if __name__ == "__main__":
    audit()
