"""Adverse controls for the eleven-tick arbitrary-edge reduction and seven-bit CNF."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check import CENTERS, region_words, row_system, write_words
from five_cnf import encode


def edge_control():
    # Independent formal bit for every legal directed arrival edge. Applying
    # a linear map to these bits specializes to arbitrary XOR writes.
    edges = {}
    for t in range(1,12):
        for departure in range(1-t,t,2):
            for direction in (-1,1):
                edge = (t,departure+direction,direction)
                edges[edge] = 1 << len(edges)
    assert len(edges) == 132
    flux = {(s,y): edges[s,y-1,-1] ^ edges[s,y+1,1]
                    ^ edges[s+1,y,1] ^ edges[s+1,y,-1] for s,y in CENTERS}
    offsets = {}
    occupancies = Counter()
    for moves in product((-1,1), repeat=11):
        position, symbolic, sites = 0, 0, [0]
        for t,d in enumerate(moves,1):
            position += d
            sites.append(position)
            symbolic ^= edges[t,position,d]
        for (s,y), boundary in flux.items():
            if sites[s] > y:
                symbolic ^= boundary
        endpoint = position,moves[-1]
        assert offsets.setdefault(endpoint,symbolic) == symbolic
        occupancies[endpoint] += 1
    assert len(offsets) == 22 and sum(occupancies.values()) == 2048
    assert sum(n*(n-1)//2 for n in occupancies.values()) == 183732
    print('132 independent formal edge labels agree with the 45 flux coordinates for all 183732 endpoint pairs.')
    direct_rows, direct_pairs = row_system(write_words(), True)
    geometric_rows, geometric_pairs = row_system(region_words(), False)
    assert direct_pairs == geometric_pairs == 183732
    assert direct_rows == geometric_rows and len(direct_rows) == 16690
    print('Arrival-write recursion and geometric masks reproduce identical signed rows at all frequencies.')


def propagate(clauses, x, y, variables):
    # The first two upper signatures in this control are 1 and 2. The encoder
    # allocates their seven-bit words first, in that order.
    assignment = {1+j+7*i: bool(v >> j & 1) for i,v in enumerate((x,y)) for j in range(7)}
    while True:
        size = len(assignment)
        for row in clauses:
            if any(assignment.get(abs(l)) == (l > 0) for l in row):
                continue
            unknown = [l for l in row if abs(l) not in assignment]
            if not unknown:
                return False
            if len(unknown) == 1:
                lit, = unknown
                assignment[abs(lit)] = lit > 0
        if len(assignment) == size:
            assert len(assignment) == variables
            return True


def encoding_control():
    basis = [1 << i for i in range(7)]
    forbidden = set(range(1,128)) | {128+10,256+11,384+12}
    short = {128+7: 1,256+6: -1}
    medium = {128+3: 2,256+5: -1,384+6: -1,128+14: 1,256+15: 1,384+16: 1}
    long = {**{128+i: 2 for i in range(5)}, **{256+i: -1 for i in range(5)}}
    rows = [short,medium,long]
    count, clauses = encode(9,forbidden,rows,basis,long_rows=True)
    stats = Counter()
    for x,y in product(range(20), repeat=2):
        def merged(m):
            upper,low = divmod(m,128)
            return (0,x,y,x^y)[upper] == low
        domain_ok = not any(merged(m) for m in forbidden)
        exact = all(sum(a for m,a in row.items() if merged(m)) == 0 for row in (short,medium))
        long_terms = [a for m,a in long.items() if merged(m)]
        mixed = not long_terms or min(long_terms) < 0 < max(long_terms)
        expected = domain_ok and exact and mixed
        assert propagate(clauses,x,y,count) == expected
        stats[expected] += 1
        if expected and sum(long_terms):
            stats['strictly relaxed'] += 1
    assert stats[True] and stats[False] and stats['strictly relaxed']
    print('400 addressed truth-table controls:', dict(stats))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    edge_control()
    encoding_control()
