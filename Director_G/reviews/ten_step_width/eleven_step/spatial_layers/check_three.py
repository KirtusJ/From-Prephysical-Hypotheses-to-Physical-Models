"""Check the three-exceptional-layer lower bound using short signed rows and LRAT."""
import argparse
from collections import Counter
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path
import gzip

spec = spec_from_file_location('spatial_layers_basis', Path(__file__).with_name('check.py'))
check = module_from_spec(spec)
spec.loader.exec_module(check)

PROOFS = Path(__file__).resolve().with_name('three_layer_proofs')
SHORT_CASES = {(3,5,7),(3,6,7),(4,5,6),(4,5,7),(4,6,7),(4,7,8),
               (4,8,9),(5,6,8),(5,7,8),(5,8,9),(6,7,8),(6,8,9)}

def peel(rows):
    """Both excluded signatures and the remaining signed equations are needed."""
    forbidden = set()
    while True:
        wave = set()
        for row in rows:
            if min(row.values()) > 0 or max(row.values()) < 0:
                wave.update(row)
        if not wave:
            return forbidden, rows
        forbidden.update(wave)
        rows = [{k:v for k,v in r.items() if k not in wave} for r in rows if r.keys()-wave]

def high_conditions(forbidden):
    # Low six pure-time images have already been fixed. D(u) is the set of
    # possible LOW images for a signature whose high image bit equals zero.
    domains = {}
    for m in forbidden:
        u, low = divmod(m, 64)
        if u:
            domains.setdefault(u, set(range(64))).discard(low)
    linear = sorted(u for u,d in domains.items() if not d)
    nonempty = sorted((len(d),u) for u,d in domains.items() if d)
    planes = []
    for i,(su,u) in enumerate(nonempty):
        for sv,v in nonempty[i+1:]:
            if su+sv > 64:
                break
            w = u ^ v
            c = domains.get(w)
            if not c or (len(c),w) < (sv,v) or sv+len(c) > 64:
                continue
            if not any(x ^ y in c for x in domains[u] for y in domains[v]):
                planes.append((u,v))
    return linear, planes

def reduce_equation(basis, u, b):
    # Return an equivalent affine equation modulo the previously imposed rows.
    for pivot in sorted(basis, reverse=True):
        if u & (1 << pivot):
            v, c = basis[pivot]
            u ^= v
            b ^= c
    return u, b

def constrain(basis, u, b):
    u, b = reduce_equation(basis,u,b)
    if not u:
        return basis if not b else None
    return {**basis, u.bit_length()-1:(u,b)}

def high_feasible(linear, planes):
    # Exact DPLL over GF(2) equations. h(u) or h(v) is true for each plane.
    basis = {}
    for u in linear:
        basis = constrain(basis,u,1)
        if basis is None:
            return False
    def search(known):
        for u,v in planes:
            a,b = reduce_equation(known,u,1)
            c,d = reduce_equation(known,v,1)
            if (not a and not b) or (not c and not d):
                continue
            if not a and not c:
                return False
            if not a:
                return search(constrain(known,c,d))
            if not c:
                return search(constrain(known,a,b))
            if a == c:
                if b == d:
                    return search(constrain(known,a,b))
                continue
            # Branch on the first literal. When it is false the second is forced.
            left = constrain(known,a,b)
            right = constrain(constrain(known,a,1-b),c,d)
            return search(left) or (right is not None and search(right))
        return True
    return search(basis)

def cnf_for(forbidden, remaining, shortest=5):
    # Only necessary clauses enter this encoding. Correlated signed rows of
    # support at most 'shortest' are encoded by their truth tables.
    clauses = []
    last = 0
    def variables(n):
        nonlocal last
        last += n
        return tuple(range(last-n+1,last+1))
    @cache
    def word(u):
        assert u
        bits = variables(7)
        if u & (u-1):
            a, b = word(u&(u-1)), word(u&-u)
            for x,y,z in zip(a,b,bits):
                clauses.extend(((x,y,-z),(-x,-y,-z),(-x,y,z),(x,-y,z)))
        return bits
    def mismatch(m):
        u, low = divmod(m,64)
        return tuple((-b if (low >> i) & 1 else b) for i,b in enumerate(word(u)))
    for m in sorted(forbidden):
        if m//64:
            clauses.append(mismatch(m))
        else:
            assert m%64
    @cache
    def merged(m):
        z, = variables(1)
        if m//64:
            ms = mismatch(m)
            clauses.append((z,)+ms)
            clauses.extend((-z,-v) for v in ms)
        else:
            clauses.append((z,) if m==0 else (-z,))
        return z
    # Safe deduplication: rows must each vanish independently.
    small = sorted({tuple(sorted(r.items())) for r in remaining if len(r)<=shortest})
    for row in small:
        ind = [merged(m) for m,_ in row]
        for values in product((0,1),repeat=len(row)):
            if sum(a*v for (_,a),v in zip(row,values)):
                clauses.append(tuple(-i if v else i for i,v in zip(ind,values)))
    return last,clauses

def write_dimacs(path, nv, clauses):
    with path.open('w',encoding='ascii',newline='\n') as out:
        out.write(f'p cnf {nv} {len(clauses)}\n')
        for row in clauses:
            out.write(' '.join(map(str,row))+' 0\n')

def verify_hints(path, clauses):
    # Verify ordered reverse unit propagation only. Each hint must be unit
    # under the assumptions or be the final falsified clause.
    db = {i:row for i,row in enumerate(clauses,1)}
    latest = len(clauses)
    additions = 0
    with gzip.open(path,'rt',encoding='ascii') as inp:
        for line in inp:
            fields = line.split()
            if not fields:
                continue
            if fields[1] == 'd':
                assert fields[-1] == '0'
                for v in map(int,fields[2:-1]):
                    db.pop(v,None)
                continue
            vals = list(map(int,fields))
            key = vals[0]
            stop = vals.index(0)
            claim, hints = tuple(vals[1:stop]), vals[stop+1:-1]
            assert key > latest and vals[-1] == 0 and all(v>0 for v in hints)
            latest = key
            assigned = {-v for v in claim}
            assert len(assigned)==len(claim) and not any(-v in assigned for v in assigned)
            conflict = False
            for h in hints:
                assert not conflict
                clause = db[h]
                assert not any(v in assigned for v in clause)
                open_lits = {v for v in clause if -v not in assigned}
                if not open_lits:
                    conflict = True
                else:
                    assert len(open_lits)==1
                    assigned.update(open_lits)
            assert conflict
            db[key] = claim
            additions += 1
            if not claim:
                return additions
    raise ValueError('No checked empty clause')

def affine_control():
    # Compare to all eight linear functionals on three input bits for EVERY
    # subset of the seven individual requirements and seven projective lines.
    points = list(range(1,8))
    lines = [(u,v) for u,v in combinations(points,2) if u < v < (u ^ v)]
    assert len(lines)==7
    for yes in range(128):
        linear = [u for i,u in enumerate(points) if yes >> i & 1]
        candidates = [h for h in range(8) if all((h & u).bit_count() % 2 for u in linear)]
        for mask in range(128):
            planes = [uv for i,uv in enumerate(lines) if mask >> i & 1]
            brute = any(all((h & u).bit_count() % 2 or (h & v).bit_count() % 2
                            for u,v in planes) for h in candidates)
            assert high_feasible(linear, planes) == brute
    print('Affine positive/negative controls: 16384 finite systems checked against exhaustive enumeration.')

def run(out, selected):
    if not selected:
        affine_control()
    raw, pairs = check.row_system(check.region_words(),False)
    assert len(raw)==16690 and pairs==183732
    parity = {m:check.layer_parity(m) for m in set().union(*(r.keys() for r in raw.values()))}
    cases = [selected] if selected else list(combinations(range(2,10),3))
    counts = Counter()
    for case in cases:
        size, compressed = check.compress(raw,parity,case)
        forbidden, remaining = peel(compressed)
        assert size==64 and set(range(1,64))<=forbidden and 0 not in forbidden
        linear, planes = high_conditions(forbidden)
        possible = high_feasible(linear,planes)
        assert possible == (case in SHORT_CASES), case
        if not possible:
            counts['affine'] += 1
            print(case,'quotient excluded;',len(linear),'required signs and',len(planes),'disjunctions',flush=True)
            continue
        nv, cnf = cnf_for(forbidden, remaining)
        stem = '-'.join(map(str,case))
        if out is not None:
            out.mkdir(parents=True,exist_ok=True)
            write_dimacs(out/(stem+'.cnf'),nv,cnf)
            print(case,nv,len(cnf),'DIMACS generated',flush=True)
        else:
            steps = verify_hints(PROOFS/(stem+'.lrat.gz'),cnf)
            print(case,nv,len(cnf),'CNF verified;',steps,'RUP additions',flush=True)
        counts['rup'] += 1
    if not selected:
        assert counts == {'affine':44,'rup':12}
        print('Totals:',dict(counts),flush=True)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit-cnf',type=Path)
    parser.add_argument('--case',nargs=3,type=int)
    args = parser.parse_args()
    run(args.emit_cnf,tuple(args.case) if args.case else None)
