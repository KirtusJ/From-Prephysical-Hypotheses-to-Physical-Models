"""Check the supplied seven-bit register on physical arrival writes, at all potentials.

Run python -B check_witness.py. With --writes, also print every nonzero physical
write. This file checks the ten-step upper bound; it does not run a width-six
solver or depend on a search engine, generated equations or external packages.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Rerun without -O or -OO to enable the checks.")

T = 10
# Plaquette rows, increasing time and increasing center coordinate.
FLUX = (
    (0x01,),
    (0x02, 0x06),
    (0x76, 0x00, 0x5f),
    (0x61, 0x17, 0x10, 0x2e),
    (0x76, 0x13, 0x30, 0x62, 0x6c),
    (0x42, 0x2f, 0x38, 0x5e, 0x7e, 0x76),
    (0x5c, 0x27, 0x53, 0x00, 0x47, 0x48, 0x6f),
    (0x29, 0x05, 0x20, 0x60, 0x67, 0x67, 0x3c, 0x07),
)
SITES = tuple(range(1-T, T))
ZERO = (0,)*len(SITES)


def xor_values(values):
    result = 0
    for value in values:
        result ^= value
    return result


def make_writes(flux):
    """After step s at arrival (x,a), write L_s(x), independent of the old tag.

    The leftmost L_s(-s) is zero. Differences L_s(y-1) XOR L_s(y+1)
    on the diamond centered at y reproduce the specified s-th flux row.
    """
    table = {}
    for tick in range(1, T+1):
        row = flux[tick-1] if tick <= len(flux) else (0,)*tick
        assert len(row) == tick
        label = 0
        for j in range(tick+1):
            x = -tick+2*j
            for rail in (1, -1):
                if abs(x-rail) <= tick-1:
                    table[tick, x, rail] = label
            if j < tick:
                label ^= row[j]
    assert len(table) == T*(T+1)
    for s, row in enumerate(flux, 1):
        for i, expect in enumerate(row):
            y = 1-s+2*i
            upper = table[s, y+1, 1] ^ table[s+1, y, -1]
            lower = table[s, y-1, -1] ^ table[s+1, y, 1]
            assert upper ^ lower == expect
    return table


def walk(writes, initial_rail=1):
    """Exact local step, carrying signed path amplitudes and departure visits."""
    level = {(0, initial_rail, 0, ZERO): 1}
    for time in range(1, T+1):
        following = Counter()
        for (x, previous, tag, visits), amplitude in level.items():
            counts = list(visits)
            counts[x-SITES[0]] += 1
            for out in (-1, 1):
                destination = x+out
                new_tag = tag ^ writes[time, destination, out]
                sign = -1 if previous == out == -1 else 1
                following[destination, out, new_tag, tuple(counts)] += sign*amplitude
        level = {key: value for key, value in following.items() if value}
    terminals = defaultdict(dict)
    for (x, out, tag, visits), amplitude in level.items():
        terminals[x, out, tag][visits] = amplitude
    return terminals


def probabilities(writes, initial_rail=1):
    """Sum |amplitude polynomial|² over tags as an ordered Laurent polynomial."""
    amplitudes = walk(writes, initial_rail)
    by_vertex = defaultdict(Counter)
    for (x, out, _), polynomial in amplitudes.items():
        for left, a in polynomial.items():
            for right, b in polynomial.items():
                frequency = tuple(l-r for l, r in zip(left, right))
                by_vertex[x, out][frequency] += a*b
    for x, out in by_vertex:
        previous_x = x-out
        expected = comb(T-1, (T-1+previous_x)//2)
        by_vertex[x, out][ZERO] -= expected
    residual = {key: {d: v for d, v in poly.items() if v} for key, poly in by_vertex.items()}
    assert set(residual) == {(x+out, out) for x in range(1-T,T,2) for out in (1,-1)}
    return residual


def separate_pair_audit():
    """Distinct physical word enumeration for occurrence, cancellation and S4.

    Give every diamond its own formal unit bit in a second physical write
    table. Signed sums grouped after enumeration never enter the upper check.
    """
    one_hot = [tuple(1 << (s*(s-1)//2+j) for j in range(s)) for s in range(1,T-1)]
    edges = make_writes(one_hot)
    real_edges = make_writes(FLUX)
    groups = defaultdict(list)
    for word in range(1 << T):
        x, old, mask, tag, sign = 0, 1, 0, 0, 1
        visits = [0]*len(SITES)
        for s in range(1,T+1):
            out = 1 if word & (1 << (s-1)) else -1
            visits[x-SITES[0]] += 1
            x += out
            mask ^= edges[s, x, out]
            tag ^= real_edges[s, x, out]
            if old == out == -1:
                sign = -sign
            old = out
        groups[x, old].append((mask, tag, sign, tuple(visits)))

    equations = defaultdict(Counter)
    merged_coeff = Counter()
    real_pairs = Counter()
    occurrence = set()
    for vertex, words in groups.items():
        for left,right in combinations(words,2):
            mask = left[0] ^ right[0]
            assert mask
            occurrence.add(mask)
            delta = tuple(a-b for a, b in zip(left[3], right[3]))
            canonical = min(delta, tuple(-n for n in delta))
            row = vertex, canonical
            sign = left[2]*right[2]
            equations[row][mask] += sign
            real_pairs["all"] += 1
            if left[1] == right[1]:
                merged_coeff[row] += sign
                real_pairs[sign] += 1
    assert not any(merged_coeff.values())
    active = [{m: coeff for m, coeff in coefs.items() if coeff}
              for coefs in equations.values() if any(coefs.values())]
    effective = set().union(*(set(row) for row in active))
    assert (len(groups), real_pairs["all"], len(occurrence), len(active), len(effective)) == (
        20, 48108, 7917, 6632, 7540)
    initial_active = len(active)
    forced = set()
    passes = []
    while True:
        new = set()
        for row in active:
            if all(value > 0 for value in row.values()) or all(value < 0 for value in row.values()):
                new.update(row)
        if not new:
            break
        forced.update(new)
        passes.append(len(new))
        reduced = [{m: v for m, v in row.items() if m not in new} for row in active]
        active = [row for row in reduced if row]
    assert len(forced)==2995 and len(active)==2316
    s4 = (0x1,0x2,0x880,0x410000)
    s4span = {xor_values(m for j,m in enumerate(s4) if i & (1<<j)) for i in range(1,16)}
    assert len(s4span)==15 and s4span <= forced
    flat = sum(FLUX, ())
    mapped = [xor_values(value for i,value in enumerate(flat) if m & (1<<i)) for m in s4]
    assert mapped == [1,2,4,8]
    print(f"{real_pairs['all']} unordered same-vertex word pairs; {real_pairs[1]} positive "
          f"and {real_pairs[-1]} negative equal-tag pairs cancel across {len(merged_coeff)} keys.")
    print(f"{len(occurrence)} geometric masks, {len(effective)} with any nonzero coefficient, "
          f"{len(occurrence-effective)} vanish columnwise; {initial_active} nonempty rows.")
    print(f"Sign-peeling new units per pass {passes}; {len(active)} rows remain; "
          "all 15 nonzero S4 masks forced, basis images 01,02,04,08.")


def staircase():
    staircase_rows = []
    for direction in (1, -1):
        values = []
        for s in range(2, T-1):
            y = direction*(1+(s%2))
            values.append(FLUX[s-1][(y+s-1)//2])
        span = {xor_values(value for j, value in enumerate(values) if i & (1 << j))
                for i in range(1 << len(values))}
        assert len(span) == 128
        staircase_rows.append(" ".join(f"{v:02x}" for v in values))
    zeros = [(s, 1-s+2*j) for s,row in enumerate(FLUX,1) for j,value in enumerate(row) if value==0]
    assert zeros == [(3,0),(7,0)]
    print(f"Zero plaquettes {zeros}; both shifted staircases have rank 7: {staircase_rows}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--writes", action="store_true", help="print nonzero (tick, arrival x, outgoing rail) writes")
    args = parser.parse_args()
    writes = make_writes(FLUX)
    assert all(0 <= label < 128 for label in writes.values())
    if args.writes:
        for (s,x,a),value in sorted(writes.items()):
            if value:
                print(f"tick={s:2d} x={x:3d} rail={a:+d} xor={value:02x}")
    result = probabilities(writes)
    assert all(not polynomial for polynomial in result.values())
    print("All 20 vertex Laurent residuals identically zero for every static real potential.")
    print("For each final rail the classical numerators over increasing x are "
          "1,9,36,84,126,126,84,36,9,1; probabilities have denominator 1024.")
    separate_pair_audit()
    staircase()
    # Flip one bit in exactly one legal edge write, leaving every other edge intact.
    mutated = writes.copy()
    mutated[1, 1, 1] ^= 1
    bad = probabilities(mutated)
    bad_vertices = {v:p for v,p in bad.items() if p}
    spoiled = sorted((v, sum(poly.values())) for v,poly in bad_vertices.items() if sum(poly.values()))
    assert bad_vertices and spoiled
    print(f"Single write mutation (tick 1,x=+1,rail=+1, xor 01): "
          f"{len(bad_vertices)} vertices fail; at V=0 the first residual numerator is {spoiled[0]}.")


if __name__ == "__main__":
    main()
