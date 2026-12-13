"""Regenerate the six-bit DIMACS instance from physical paths. See certificate.md.

Dependency: python-sat==1.9.dev27. Use python build_proof_cnf.py output.cnf.
The proof can be checked without running the original SAT search.
"""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
from itertools import accumulate, combinations, product
import json
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

from cancellation import build, check_cone, peel, span


HERE = Path(__file__).resolve().parent
CNF_HASH = "242857268935c5e36079d951be7aa9257234bca421486fb958334263ce1798b6"
BASIS = (0x1, 0x2, 0x880, 0x410000)


def path_rows(law="vertex"):
    """Generate rows in the original proof's traversal order, with explicit visit vectors."""
    plaquettes = [(s, y) for s in range(1, 9) for y in range(1-s, s, 2)]
    endpoints = defaultdict(list)
    for steps in product((-1, 1), repeat=10):
        positions = (0, *accumulate(steps))
        sign = (-1)**sum(a == b == -1 for a, b in zip((1, *steps), steps))
        visits = tuple(positions[:-1].count(x) for x in range(-9, 10))
        side = sum(1 << i for i, (s, y) in enumerate(plaquettes) if y < positions[s])
        endpoints[positions[-1], steps[-1]].append((side, visits, sign))
    rows = defaultdict(Counter)
    for endpoint, histories in endpoints.items():
        for (a, p, s), (b, q, h) in combinations(histories, 2):
            d = tuple(i-j for i, j in zip(p, q))
            location = endpoint if law == "vertex" else endpoint[0]
            key = (location, max(d, tuple(-w for w in d)))
            rows[key][a^b] += s*h
    return [{k:v for k, v in row.items() if v} for row in rows.values()]


def parity_classes(rows, masks):
    """Expressions for each indicator in GF(2) free variables after exact elimination."""
    index = {mask:i for i, mask in enumerate(masks)}
    basis = {}
    for row in rows:
        v = sum(1 << index[k] for k, a in row.items() if k in index and a % 2)
        while v:
            j = v.bit_length()-1
            if j not in basis:
                basis[j] = v
                break
            v ^= basis[j]
    for i in sorted(basis):
        for j in basis:
            if j > i and (basis[j] >> i) & 1:
                basis[j] ^= basis[i]
    return {k:basis.get(i, 0) ^ (1 << i) for k, i in index.items()}


def deductions(rows, forbidden):
    """Deduce indicator zeros using parity equalities, XOR closure and one-sign sums."""
    remaining = sorted(set().union(*rows) - forbidden)
    expressions = parity_classes(rows, remaining)
    groups = defaultdict(list)
    for k, key in expressions.items():
        groups[key].append(k)
    extra = set(groups.pop(0, []))
    for group in groups.values():
        # The generated classes here contain at most four indicators.
        if len(group) > 1 and not span(group).isdisjoint(forbidden):
            extra.update(group)
    for row in rows:
        reduced = Counter()
        for k, coefficient in row.items():
            if expressions.get(k, 0):
                reduced[expressions[k]] += coefficient
        terms = [(key, a) for key, a in reduced.items() if a]
        if terms and (all(a > 0 for _, a in terms) or all(a < 0 for _, a in terms)):
            for key, _ in terms:
                extra.update(groups[key])
    return extra


def build_input():
    # The exact cone certificate indexes the ordered output of cancellation.build.
    ordered, raw, pairs = build()
    pruned, forbidden, waves = peel(ordered)
    cone = json.loads((HERE/"cone.json").read_text(encoding="utf-8"))
    added = check_cone([row for row in pruned if row], cone)
    assert (len(ordered), raw, pairs) == (6632, 7917, 48108)
    assert waves == [2681, 247, 54, 11, 1, 1] and len(added) == 296
    assert added.isdisjoint(forbidden) and span(BASIS)-{0} <= forbidden

    # Confirm that both path generators describe exactly the same equations,
    # allowing different ordering and different representatives for the Fourier sign.
    rows = path_rows()
    def multiset(system):
        return Counter(tuple(sorted(row.items())) for row in system)
    assert multiset(rows) == multiset(ordered)
    rows = [{k:v for k, v in row.items() if k not in forbidden} for row in rows]
    rows = [r for r in rows if r]
    forbidden.update(added)
    for expected in (335, 48, 32, 5, 0):
        delta = deductions(rows, forbidden)
        assert len(delta) == expected
        forbidden.update(delta)
    order = json.loads((HERE/"drat_mask_order.json").read_text(encoding="ascii"))
    assert len(order) == len(forbidden) == 3711 and set(order) == forbidden
    return rows, forbidden, order


def reduced_mask(k):
    """Separate a domain mask into a complementary vector and fixed output offset."""
    offset = 0
    for i, b in reversed(list(enumerate(BASIS))):
        if (k >> (b.bit_length()-1)) & 1:
            k ^= b
            offset ^= 1 << i
    return k, offset


def generate(rows, forbidden, order, width=6):
    pool, clauses = IDPool(), []
    pivots = {b.bit_length()-1 for b in BASIS}
    images = {q:tuple(pool.id(("k", q, j)) for j in range(width))
              for q in range(36) if q not in pivots}

    def xor(a, b):
        z = pool.id()
        clauses.extend([[-a,-b,-z], [a,b,-z], [a,-b,z], [-a,b,z]])
        return z

    def either(a, b):
        z = pool.id()
        clauses.extend([[-a,z], [-b,z], [a,b,-z]])
        return z

    @lru_cache(None)
    def coordinates(k):
        if k.bit_count() == 1:
            return images[k.bit_length()-1]
        low, high = (k & -k).bit_length()-1, k.bit_length()-1
        bit = (high ^ low).bit_length()-1
        pivot = (high >> bit) << bit
        left = k & ((1 << pivot)-1)
        return tuple(xor(a,b) for a,b in zip(coordinates(left), coordinates(k^left)))

    # Extend the fixed four independent images in order. First appearances
    # of new coordinates can be e4, then e5, by an output-basis change.
    prefix = [None] * (width - 4)
    for values in images.values():
        for j in range(4, width):
            current = values[j]
            if j == 5:
                clauses.append([-current] + ([prefix[0]] if prefix[0] else []))
            before = prefix[j-4]
            for low in values[:j]:
                clauses.append(([before] if before else []) + [-current,-low])
        prefix = [either(old,new) if old else new for old,new in zip(prefix, values[4:])]

    for k in order:
        vector, offset = reduced_mask(k)
        if vector:
            clauses.append([-v if (offset >> j) & 1 else v
                            for j, v in enumerate(coordinates(vector))])
        else:
            assert offset
    reduced = [{k:v for k,v in row.items() if k not in forbidden} for row in rows]
    masks = sorted(set().union(*reduced))
    expressions = parity_classes(reduced, masks)
    indicators = {k:pool.id(("m", key)) for k, key in expressions.items()}
    assert all(expressions.values())
    for k, flag in indicators.items():
        vector, offset = reduced_mask(k)
        assert vector
        unequal = [-v if (offset >> j) & 1 else v
                   for j,v in enumerate(coordinates(vector))]
        clauses.append([flag] + unequal)
        clauses.extend([[-flag, -v] for v in unequal])

    seen = set()
    for row in reduced:
        combined = Counter()
        for k, coefficient in row.items():
            combined[indicators[k]] += coefficient
        terms = tuple(sorted((j, a) for j, a in combined.items() if a))
        if not terms:
            continue
        if terms[0][1] < 0:
            terms = tuple((j, -a) for j, a in terms)
        if terms in seen:
            continue
        seen.add(terms)
        if len(terms) <= 5:
            for bits in product((0,1), repeat=len(terms)):
                if sum(a*b for (_,a), b in zip(terms,bits)):
                    clauses.append([-j if b else j for (j,_), b in zip(terms,bits)])
        else:
            literals = [j if a > 0 else -j for j, a in terms for _ in range(abs(a))]
            target = -sum(a for _,a in terms if a < 0)
            clauses.extend(CardEnc.equals(lits=literals, bound=target, vpool=pool,
                                          encoding=EncType.totalizer).clauses)
    return pool.top, clauses


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run with assertions enabled (omit -O).")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New DIMACS file")
    args = parser.parse_args()
    n, formula = generate(*build_input())
    assert (n, len(formula)) == (112296, 424076)
    # The archived input used CRLF. Set it explicitly on Unix and Windows.
    sha = hashlib.sha256()
    with args.output.open("xb") as out:
        def emit(line):
            data = (line+"\r\n").encode("ascii")
            sha.update(data)
            out.write(data)
        emit(f"p cnf {n} {len(formula)}")
        for clause in formula:
            emit(" ".join(map(str, clause))+" 0")
    assert sha.hexdigest() == CNF_HASH, sha.hexdigest()
    print(f"Verified 3,711 exclusions. Regenerated {n} variables and {len(formula)} clauses.")
    print(f"SHA-256 {sha.hexdigest()}")
