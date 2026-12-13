"""Regenerate six- and seven-varying-layer refutations from physical signed rows."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ELEVEN = HERE.parent
sys.path[:0] = [str(HERE), str(ELEVEN)]
import check_four
from cascade_certificate import replay as replay_cascade
from check_three import verify_hints, write_dimacs
from five_cnf import encode
from row_probe import fixed_point
from subspace_census import sites
from verify_kernels import initial_rows, check_tree, span


def read_gzip(name):
    return json.loads(gzip.decompress((ELEVEN/name).read_bytes()))


def proven_global_masks():
    physical = [dict(row) for row in check_four.physical_rows()]
    active = set().union(*(row.keys() for row in physical))
    seed, stages = fixed_point(physical, active)
    assert stages == [7960,9701,10726,11361,11460,11492,11499]
    reduced = sorted({tuple(sorted((m,a) for m,a in row.items() if m not in seed))
                      for row in physical} - {()})
    extra = read_gzip('nano_529.json.gz')
    assert len(extra) == 529 and len({m for m,_ in extra}) == 529
    for m, chain in extra:
        assert m in active-seed and chain
        replay_cascade(reduced, m, seed, chain)
    combined = seed | {m for m,_ in extra}
    for steps, law, name in [(11,'vertex','t11.json.gz'), (10,'position','t10_position.json.gz')]:
        _, signed, excluded = initial_rows(steps, law)
        data = read_gzip(name)
        assert data['steps'] == steps and data.get('law','vertex') == law
        for m, tree in data['exclusions']:
            assert m not in excluded
            check_tree(tree, {0,m}, signed, excluded)
            excluded.add(m)
            combined.add(m)
        if steps == 11:
            for height in (-3,2):
                outer = span(sites(11,height)) - {0}
                assert len(outer) == 127 and outer <= excluded
                combined |= outer
    return combined


def map_seeds(seeds, case):
    indices = {}
    units = [1 << indices.setdefault((s,y if s in case else 0),len(indices))
             for s,y in check_four.CENTERS]
    images = set()
    for mask in seeds:
        x, image = mask, 0
        while x:
            bit = x & -x
            image ^= units[bit.bit_length()-1]
            x ^= bit
        images.add(image)
    assert 0 not in images
    return images


def init_worker(seeds):
    global RAW, SEEDS
    RAW, SEEDS = check_four.physical_rows(), seeds


def replay(item, emit):
    case, basis, variables, count, closure, additions, seeded, *mode = item
    assert mode in ([], ['long'])
    dim, rows = check_four.fold(RAW, case)
    masks = set().union(*(row.keys() for row in rows))
    prior = map_seeds(SEEDS, case) if seeded else set()
    forbidden, _ = fixed_point(rows, masks | prior, prior)
    assert len(forbidden) == closure
    n, clauses = encode(dim, forbidden, rows, basis, long_rows=bool(mode))
    assert (n,len(clauses)) == (variables,count)
    stem = '-'.join(map(str,case))
    if emit is not None:
        emit.mkdir(parents=True, exist_ok=True)
        write_dimacs(emit/(stem+'.cnf'),n,clauses)
    checked = verify_hints(HERE/'higher_layer_proofs'/(stem+'.lrat.gz'),clauses)
    assert checked == additions
    return case, checked


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so that certificate checks execute.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', nargs='+', type=int)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--emit-cnf',type=Path)
    args = parser.parse_args()
    check_four.controls()
    items = json.loads((HERE/'higher_layer_cases.json').read_text(encoding='utf-8'))
    cases = {tuple(item[0]) for item in items}
    assert len(cases) == len(items)
    assert set(c for c in combinations(range(2,10),6) if {3,4,5,7} <= set(c)) <= cases
    if args.case:
        items = [item for item in items if item[0] == args.case]
        if not items:
            parser.error('No archived certificate for that list of unrestricted layers.')
    seeds = proven_global_masks() if any(item[6] for item in items) else set()
    if args.workers == 1:
        init_worker(seeds)
        results = [replay(item,args.emit_cnf) for item in items]
    else:
        with ProcessPoolExecutor(max_workers=args.workers, initializer=init_worker,
                                 initargs=(seeds,)) as p:
            results = list(p.map(replay,items,[args.emit_cnf]*len(items)))
    for case, steps in results:
        print(tuple(case),'verified;',steps,'RUP additions')
