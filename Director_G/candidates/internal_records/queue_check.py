"""Standalone exact state count from residuals of the source truth table.
Python 3.10+. Usage: python3 -IBO queue_check.py guest.log"""
from pathlib import Path
import sys

def check(ok, why):
    if not ok:
        raise ValueError(why)

def source(m):
    # Index words oldest bit first, using actual reversible source pairs
    # at time m in place of the guest's binomial transform.
    mask = (1 << m) - 1
    rot = [((x << 1) & mask) | (x >> (m-1)) for x in range(mask+1)]
    table = bytearray([255]) * (1 << (2*m))
    for x in range(mask+1):
        key = mask ^ x
        hit = key.bit_count() == 1
        for y in range(mask+1):
            a,b,past = x,y,0
            for j in range(m):
                a,b = b,a^rot[b]
                past |= (a&1) << j
            a,b,w = x,y,past
            for j in range(m):
                w = (w << 1) | (a&1)
                a,b = rot[a]^b,a
            check(table[w] == 255, ('nonunique',m,x,y))
            table[w] = (1 + int(bool(key & y))) if hit else 0
    return table

def intern(tuples):
    memo = {}
    return [memo.setdefault(v,len(memo)) for v in tuples]

def census(m):
    table = source(m)
    n = 2*m
    # Residual of one window after each prefix. The two child IDs
    # describe the full remaining truth table exactly.
    tree = [table]
    for _ in range(n):
        last = tree[-1]
        tree.append(intern(zip(last[::2],last[1::2])))
    # Include every shorter suffix for all later windows. Prefixes
    # of length m must already be distinguished.
    cls = [0]
    for j,res in enumerate(reversed(tree[:-1]),1):
        cls = intern(zip(res, cls*2))
        if j == m:
            check(len(set(cls)) == 1 << m, ('midpoint',m))
    q = max(cls)+1
    h = m//2
    check(q*8 >= (1<<m)*h*(h+1), ('lower',m))
    check(q <= 3*(1<<m)*m*(m+1)//2, ('upper',m))
    mask = len(table)-1
    # Histories reaching each immediate equivalence class. Enumerate
    # distinct past output strings for the paths ending in each class.
    # Each integer stores a fixed-length base-3 word of earlier reports.
    possible = [{0} for _ in range(q)]
    counts = [q]
    # For a word u, append either bit. Equal history classes must
    # lead to equal classes on that extension.
    edges = [None]*q
    for w,idx in enumerate(cls):
        edge = table[w],cls[(2*w)&mask],cls[(2*w+1)&mask]
        check(edges[idx] in (None,edge), ('extension',m,w))
        edges[idx] = edge
    for delay in range(1,m):
        follow = [set() for _ in range(q)]
        for src,(a,l,r) in enumerate(edges):
            values = {3*prev+a for prev in possible[src]}
            follow[l].update(values)
            follow[r].update(values)
        possible = follow
        counts.append(sum(map(len,possible)))
        if m <= 6:
            # Direct enumeration of all 2^(2m+delay) synthetic words.
            check(len({(cls[u & mask], bytes(table[(u>>k)&mask] for k in range(delay,0,-1)))
                       for u in range(1<<(n+delay))}) == counts[-1], ('brute',m,delay))
    # Independent image sizes. Every length-L word can be written
    # from any start, so group all states by their last m symbols.
    # A conflicting group label would disprove disjointness.
    last = [-1]*q
    for word, state in enumerate(cls):
        label = word % (1<<m)
        check(last[state] in (-1,label), ('conflict',word))
        last[state] = label
    bins = [0]*(1<<m)
    for i, choices in enumerate(possible):
        bins[last[i]] += len(choices)
    hsh = 1
    for v in bins:
        hsh = (131*hsh+v)%65521
    check(min(bins)>0 and sum(bins)==counts[-1], ('coverage',m))
    return (m,*counts), (m,sum(bins),min(bins),max(bins),hsh)

def period_controls():
    # Test the anchor argument by exact GF(2) elimination. By reflection
    # we need only the center bit and each equidistant pair XOR per anchor.
    # Freeze a full initial 2g-block and demand no remaining difference.
    from math import gcd
    trials = 0
    for radius in range(2,23):
        for span in range(1,radius//2+1):
            for mid in range(1 << (span-1)):
                centers = [0,span]+[i+1 for i in range(span-1) if mid >> i & 1]
                g = gcd(*centers)
                basis = {}
                def add(v):
                    while v:
                        pivot = v.bit_length()
                        if pivot not in basis:
                            basis[pivot] = v
                            return
                        v ^= basis[pivot]
                for i in range(2*g):
                    add(1 << i)
                for c in centers:
                    add(1 << (c+radius))
                    for r in range(1,radius+1):
                        add((1 << (c+radius-r)) ^ (1 << (c+radius+r)))
                check(len(basis) == 2*radius+span+1, ('anchor',radius,centers))
                trials += 1
    return trials

def main(path):
    got = [tuple(map(int,r.split()[1:])) for r in Path(path).read_text().splitlines()
           if r.split()[:1] == ['QUEUE']]
    img = [tuple(map(int,r.split()[1:])) for r in Path(path).read_text().splitlines()
           if r.split()[:1] == ['IMAGES']]
    expected,independent = map(list,zip(*(census(m) for m in range(3,10))))
    check(img == independent, ('image counts',img,independent))
    print('PASS',len(img),'prefix-image profiles,',sum(2**m for m in range(3,10)),'prefixes')
    check(expected == got, ('mismatch',expected,got))
    print(period_controls(), 'anchor sets have full rank')
    print('PASS 7 sizes, 42 state counts,',sum(4**m for m in range(3,10)),'source pairs')

if __name__ == '__main__':
    main(sys.argv[1])
