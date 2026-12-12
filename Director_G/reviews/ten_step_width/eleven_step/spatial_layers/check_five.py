"""Replay the archived five-layer bases and any supplementary exclusion trees."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import check_four
from five_cnf import ANCHORS, encode
from check_three import verify_hints, write_dimacs
from verify_kernels import check_tree


def replay(item, cnf_directory=None):
    case, basis, total, trees = item
    dimension, rows = check_four.fold(check_four.RAW, case)
    assert dimension == 9 + sum(s-1 for s in case)
    forbidden = check_four.excluded_masks(rows)
    if tuple(case) in ANCHORS:
        variables, clauses = encode(dimension, forbidden, rows, ANCHORS[tuple(case)])
        stem = '-'.join(map(str, case))
        if cnf_directory is not None:
            cnf_directory.mkdir(parents=True, exist_ok=True)
            write_dimacs(cnf_directory/(stem+'.cnf'), variables, clauses)
        steps = verify_hints(HERE/'five_layer_proofs'/(stem+'.lrat.gz'), clauses)
        expected = {(3,4,5,6,7):(13638,66949,9), (3,4,5,7,8):(17158,82388,30)}
        assert (variables,len(clauses),steps) == expected[tuple(case)]
        return case, 'LRAT', steps
    assert len(forbidden) == total
    reduced = [dict(row) for row in sorted({tuple(sorted((m,a) for m,a in row.items()
                                                        if m not in forbidden))
                                            for row in rows} - {()})]
    active = set().union(*(row.keys() for row in rows))
    nodes = 0
    for mask, tree in trees:
        assert mask in active and mask not in forbidden and mask > 0
        nodes += check_tree(tree, {0,mask}, reduced, forbidden)
        forbidden.add(mask)
    flat = check_four.span(basis)
    assert len(basis) == 8 and len(flat) == 256 and max(flat) < 1 << dimension
    assert flat-{0} <= forbidden
    return case, '8-flat', nodes


def verify_flat_limits():
    from subspace_census import flats
    physical = check_four.physical_rows()
    entries = json.loads((HERE/'five_flat_limits.json').read_text(encoding='utf-8'))
    assert {tuple(case) for case, _ in entries} == set(ANCHORS)
    for case, kernels in entries:
        dimension, rows = check_four.fold(physical, case)
        active = set().union(*(r.keys() for r in rows))
        assert 0 not in active
        candidates = [check_four.span(basis)-{0} for basis in flats(active, 8)]
        assert len(candidates) == 8
        killed = set()
        for values in kernels:
            kernel = set(values)
            assert len(values) == len(kernel) and min(kernel) == 0
            assert max(kernel) < 1 << dimension
            assert all((u ^ v) in kernel for u in kernel for v in kernel)
            assert all(sum(a for m,a in row.items() if m in kernel) == 0 for row in rows)
            killed |= kernel-{0}
        assert all(flat & killed for flat in candidates)
        print(tuple(case), 'all eight active eight-flats contain a verified passing collision.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so certificate checks execute.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', nargs=5, type=int, metavar='LAYER')
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--emit-cnf', type=Path)
    parser.add_argument('--flat-limits-only', action='store_true')
    args = parser.parse_args()
    check_four.controls()
    if args.flat_limits_only:
        verify_flat_limits()
        raise SystemExit(0)
    items = json.loads((HERE/'five_layer_bases.json').read_text(encoding='utf-8'))
    items += [[list(case),None,None,None] for case in ANCHORS]
    items.sort(key=lambda item: item[0])
    cases = [tuple(item[0]) for item in items]
    assert cases == sorted(set(cases))
    assert cases == list(combinations(range(2,10),5))
    if args.case:
        items = [item for item in items if item[0] == args.case]
        if not items:
            parser.error('Supply five distinct increasing indices from 2 to 9.')
    if args.workers == 1:
        check_four.init_worker()
        results = [replay(item, args.emit_cnf) for item in items]
    else:
        with ProcessPoolExecutor(max_workers=args.workers, initializer=check_four.init_worker) as pool:
            results = list(pool.map(replay, items, [args.emit_cnf]*len(items)))
    for case, method, steps in results:
        print(tuple(case), method, 'verified;', steps, 'supplementary proof steps')
    print('Verified', len(results), 'five-layer exclusions.')
