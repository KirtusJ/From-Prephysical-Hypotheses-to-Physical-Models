"""Exact necessary spatial variation for a seven-bit B5 register at eleven ticks."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb

TICKS = 11
LAYERS = 9
MASKS = tuple(((1 << s) - 1) << (s*(s-1)//2) for s in range(1, LAYERS+1))
CENTERS = tuple((s, x) for s in range(1, LAYERS+1) for x in range(1-s, s, 2))
BASE = 2*TICKS+1
WEIGHTS = tuple(BASE**i for i in range(2*TICKS-1))
SINGLE_COUNTS = (511, 511, 894, 1266, 1795, 2173, 2398, 2395, 2143, 1659)
# Keyed by one-based layer numbers. For the remaining 31 pairs a full forbidden
# coset supplies an eight-dimensional excluded subspace directly.
TRIPLES = {
    (3, 7): (1, 32),
    (3, 9): (1, 64),
    (5, 7): (2, 128),
    (5, 9): (2, 256),
    (7, 9): (4, 1024),
}

def region_words():
    """Enumerate rail words. A diamond is on the chosen side if x_s > y."""
    ends = defaultdict(list)
    for word in product((-1, 1), repeat=TICKS):
        path = [0]
        for step in word:
            path.append(path[-1]+step)
        visits = sum(WEIGHTS[x+TICKS-1] for x in path[:-1])
        side = sum(1 << i for i, (s, x) in enumerate(CENTERS) if path[s] > x)
        sign = (-1)**sum(a == b == -1 for a, b in zip((1,)+word, word))
        ends[path[-1], word[-1]].append((side, visits, sign))
    return ends

def write_words():
    """Branch recursively with physical arrival writes and full site-visit vectors."""
    writes = {}
    bit = 0
    for tick in range(1, TICKS+1):
        label = 0
        for j, x in enumerate(range(-tick, tick+1, 2)):
            writes[tick, x] = label
            if j < tick and tick <= LAYERS:
                label ^= 1 << bit
                bit += 1
    assert bit == 45
    ends = defaultdict(list)
    def go(time, x, rail, tag, visits, amplitude):
        if time == TICKS:
            ends[x, rail].append((tag, visits, amplitude))
            return
        freq = list(visits)
        freq[x+TICKS-1] += 1
        for out in (1, -1):
            go(time+1, x+out, out, tag ^ writes[time+1,x+out], tuple(freq),
               -amplitude if rail == out == -1 else amplitude)
    go(0, 0, 1, 0, (0,)*len(WEIGHTS), 1)
    return ends

def row_system(ends, vector_frequencies):
    rows = defaultdict(Counter)
    pairs = 0
    for vertex, words in ends.items():
        for (a, v, s), (b, w, t) in combinations(words, 2):
            if vector_frequencies:
                # Pack only after obtaining the entire signed difference vector.
                delta = tuple(l-r for l, r in zip(v, w))
                key = abs(sum(c*k for c, k in zip(delta, WEIGHTS)))
            else:
                key = abs(v-w)
            rows[vertex, key][a ^ b] += s*t
            pairs += 1
    rows = {k:{m:a for m, a in vals.items() if a}
            for k, vals in rows.items() if any(vals.values())}
    return rows, pairs

def layer_parity(mask):
    return sum(((mask & layer).bit_count() % 2) << i for i, layer in enumerate(MASKS))

def compress(rows, parity, exceptions):
    """Low coordinates index the uniform layers. High coordinates retain all other bits."""
    pure = [i for i in range(LAYERS) if i+1 not in exceptions]
    exceptional = [i for i, (s, _) in enumerate(CENTERS) if s in exceptions]
    size = 1 << len(pure)
    pure_image = {v:sum(((v >> i) & 1) << j for j,i in enumerate(pure))
                  for v in range(1 << LAYERS)}
    # Only the selected bits depend on the exceptional-layer signature.
    raw_mask = sum(1 << i for i in exceptional)
    unique_masks = {m & raw_mask for m in parity}
    high = {m:sum(((m >> i) & 1) << j for j,i in enumerate(exceptional))
            for m in unique_masks}
    images = {m:pure_image[v] + size * high[m & raw_mask] for m,v in parity.items()}
    compressed = []
    for row in rows.values():
        c = Counter()
        for m,v in row.items():
            c[images[m]] += v
        if any(c.values()):
            compressed.append({k:v for k,v in c.items() if v})
    return size, compressed

def peel(rows):
    forbidden = set()
    while True:
        wave = set()
        for row in rows:
            if min(row.values()) > 0 or max(row.values()) < 0:
                wave.update(row)
        if not wave:
            return forbidden
        forbidden.update(wave)
        rows = [{k:v for k,v in row.items() if k not in wave} for row in rows if row.keys()-wave]

def test_pair(exceptions, forbidden):
    size = 128
    assert set(range(1, size)) <= forbidden
    counts = Counter(m//size for m in forbidden)
    saturated = [u for u,n in counts.items() if n == size]
    if exceptions not in TRIPLES:
        assert saturated
        return 'coset', min(saturated)
    assert not saturated
    u, v = TRIPLES[exceptions]
    def domain(signature):
        return {a for a in range(size) if size*signature+a not in forbidden}
    a, b, c = map(domain, (u, v, u ^ v))
    image_sums = {x ^ y for x in a for y in b}
    assert a and b and c and image_sums.isdisjoint(c)
    # Relax one forbidden image for this specific triple. The resulting three
    # local image constraints must admit a consistent assignment.
    h = min(image_sums)
    assert size*(u ^ v)+h in forbidden and image_sums & (c | {h}) == {h}
    return 'triple', (u, v, u ^ v, len(a), len(b), len(c))

def run(verbose):
    geometric = region_words()
    rows, pairs = row_system(geometric, False)
    alternative, n2 = row_system(write_words(), True)
    assert n2 == pairs == 183732 and alternative == rows and len(rows) == 16690
    print('Independent path recurrences agree:', len(rows), 'nonzero integer rows,', pairs, 'unordered same-vertex pairs.')
    parity = {m:layer_parity(m) for m in set().union(*(r.keys() for r in rows.values()))}
    for case, expected in zip([(), *((s,) for s in range(1,10))], SINGLE_COUNTS):
        size, reduced = compress(rows, parity, case)
        f = peel(reduced)
        assert 0 not in f and len(f) == expected and set(range(1,size)) <= f
        print('exception', case, 'forced', len(f), 'all pure-time nonzero masks', size-1)
    by_proof = Counter()
    for case in combinations(range(1,10), 2):
        size, reduced = compress(rows, parity, case)
        f = peel(reduced)
        assert size == 128 and 0 not in f
        proof, detail = test_pair(case, f)
        by_proof[proof] += 1
        if verbose or proof == 'triple':
            print('pair', case, 'forced', len(f), proof, detail)
    assert by_proof == {'coset':31, 'triple':5}
    print('All 36 pairs excluded:', by_proof['coset'], 'full cosets and', by_proof['triple'], 'inconsistent image triples.')
    # One-hot time fluxes give distinct tags within each final vertex.
    for (x, rail), words in geometric.items():
        tags = [layer_parity(mask) for mask, _, _ in words]
        assert len(set(tags)) == len(tags) == comb(TICKS-1, (TICKS-1+x-rail)//2)
    assert len(geometric) == 22
    print('Nine-bit uniform upper witness: every history separated in all 22 final vertices.')
    bad = sum(bool(sum(a for m,a in row.items() if parity[m] & ~1 == 0)) for row in rows.values())
    assert bad == 16
    print('Deleting the first output bit gives', bad, 'nonzero Fourier coefficients.')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verbose', action='store_true', help='print a checkable certificate index for each pair')
    run(parser.parse_args().verbose)
