"""Verify the four-layer eight-flat certificates from the two physical row systems."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
from check import CENTERS, region_words, row_system
from marginal_rows import system, verify as verify_marginal


def physical_rows():
    vertex, pairs = row_system(region_words(), False)
    earlier = system(10, False, 11)
    assert (len(vertex), len(earlier), pairs) == (16690, 5144, 183732)
    return sorted({tuple(sorted(row.items())) for group in (vertex, earlier)
                   for row in group.values()})


def fold(rows, case):
    names = {}
    units = [1 << names.setdefault((s, y if s in case else 0), len(names))
             for s, y in CENTERS]
    masks = {m for row in rows for m, _ in row}
    images = {}
    for mask in masks:
        left, image = mask, 0
        while left:
            bit = left & -left
            left ^= bit
            image ^= units[bit.bit_length()-1]
        images[mask] = image
    assert all(images.values())
    folded = set()
    for row in rows:
        weights = Counter()
        for mask, value in row:
            weights[images[mask]] += value
        combined = tuple(sorted((m, a) for m, a in weights.items() if a))
        if combined:
            folded.add(combined)
    return len(names), [dict(row) for row in sorted(folded)]


def interval(row, h, excluded):
    """Assume h maps to zero. Group equal indicators under addition of h."""
    lower = upper = row[h]
    for m, coefficient in row.items():
        if m == h:
            continue
        other = m ^ h
        if m in excluded or other in excluded or (other < m and other in row):
            continue
        joint = coefficient + row.get(other, 0)
        lower += min(joint, 0)
        upper += max(joint, 0)
    return lower, upper


def excluded_masks(rows):
    excluded = set()
    appearances = defaultdict(list)
    for row in rows:
        assert 0 not in row
        for m in row:
            appearances[m].append(row)
    while True:
        while True:
            more = set()
            for row in rows:
                active = {m: a for m, a in row.items() if m not in excluded}
                if active and (min(active.values()) > 0 or max(active.values()) < 0):
                    more.update(active)
            if not more:
                break
            excluded.update(more)
        more = set()
        for h in appearances.keys() - excluded:
            for row in appearances[h]:
                low, high = interval(row, h, excluded)
                if low > 0 or high < 0:
                    more.add(h)
                    break
        if not more:
            return excluded
        excluded.update(more)


def span(generators):
    current = {0}
    for vector in generators:
        assert vector not in current
        current.update([m ^ vector for m in current])
    return current


def controls():
    # Check the interval against all independent Boolean assignments to the
    # three nonzero cosets of an assumed rank-one kernel in three input bits.
    h = 3
    row = {1: -3, 2: 1, 3: 2, 4: 1, 5: -2, 6: 4, 7: -1}
    cosets = [(1, 2), (4, 7), (5, 6)]
    for flags in product((0, 1), repeat=3):
        excluded = {pair[0] for pair, flag in zip(cosets, flags) if flag}
        sums = []
        for values in product((0, 1), repeat=3):
            if not any(v and e for v, e in zip(values, flags)):
                sums.append(row[h] + sum(v * (row[a]+row[b])
                                         for v, (a, b) in zip(values, cosets)))
        assert interval(row, h, excluded) == (min(sums), max(sums))
    assert verify_marginal(10)[:2] == (5144,16690)
    # The nine-bit spatially uniform register distinguishes all paths within
    # each endpoint/rail before folding. Every tested family contains it.
    from check import layer_parity
    for histories in region_words().values():
        assert len({layer_parity(m) for m, _, _ in histories}) == len(histories)


def init_worker():
    global RAW
    RAW = physical_rows()


def check_case(item):
    case, basis, expected = item
    dimension, rows = fold(RAW, case)
    assert dimension == 9 + sum(s-1 for s in case)
    forbidden = excluded_masks(rows)
    flat = span(basis)
    assert len(basis) == 8 and len(flat) == 256 and max(flat) < 1 << dimension
    assert len(forbidden) == expected and flat-{0} <= forbidden
    return case, dimension, len(forbidden)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so that certificate checks execute.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', nargs=4, type=int, metavar='LAYER')
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    controls()
    data = json.loads(HERE.joinpath('four_layer_bases.json').read_text(encoding='utf-8'))
    items = [(tuple(case), basis, count) for case, basis, count in data]
    assert [x[0] for x in items] == list(combinations(range(2,10),4))
    if args.case:
        items = [item for item in items if item[0] == tuple(args.case)]
        if not items:
            parser.error('Supply four distinct increasing indices from 2 to 9.')
    if args.workers == 1:
        init_worker()
        answers = list(map(check_case, items))
    else:
        with ProcessPoolExecutor(max_workers=args.workers, initializer=init_worker) as workers:
            answers = list(workers.map(check_case, items))
    for case, dimension, count in answers:
        print(case, 'folded dimension', dimension, 'forbidden', count, 'verified 8-flat')
    print('Verified', len(answers), 'forbidden eight-dimensional subspaces.')
