"""Independently replay the single-row integer deductions in the Neon review.

Run python -B row_probe.py. Use --ticks 9, 10, or 11 for a shorter panel.
The parent directory supplies the physical cancellation rows and the two
previously archived, law-specific integer cone vectors. No solver is used.

A reported count here is the fixed point of these particular deductions.
An unrefuted mask need not occur in the kernel of any passing register.
"""
from collections import defaultdict
from pathlib import Path
import argparse
import json
import sys

if not __debug__:
    raise RuntimeError("Rerun without -O or -OO so the replay checks execute.")

PARENT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PARENT))
from cancellation import build, check_cone, peel, span


def strip(ticks, left):
    """Nonempty masks on the two-height strip [left,left+1]."""
    basis = []
    for clock in range(1, ticks-1):
        heights = [y for y in (left, left+1)
                   if abs(y)<clock and (y+clock-1)%2==0]
        if heights:
            assert len(heights)==1
            basis.append(plaquette_bit(clock, heights[0]))
    return span(basis)-{0}


def plaquette_bit(clock, y):
    assert abs(y)<clock and (clock+y-1)%2==0
    j = (clock+y-1)//2
    return 1 << (clock*(clock-1)//2+j)


def row_index(rows):
    index = defaultdict(list)
    for i, row in enumerate(rows):
        for k, coefficient in row.items():
            if coefficient:
                index[k].append(i)
    return index


def conditional_range(row, h, forbidden):
    """Bound one signed integer row when the nonzero mask h is merged.

    In its quotient by span(h), k and k XOR h have equal kernel indicators.
    The zero coset has value one. Any coset touching forbidden has value zero.
    For the remaining cosets separately allow either Boolean value. Ignoring
    dependencies between these unknowns only widens the bounds.
    """
    assert h and h not in forbidden
    low = high = row[h]
    visited = {h}
    for k, coefficient in row.items():
        if k in visited:
            continue
        partner = k ^ h
        visited.update((k, partner))
        if k in forbidden or partner in forbidden:
            continue
        merged = coefficient + row.get(partner, 0)
        low += min(0, merged)
        high += max(0, merged)
    return low, high


def single_row_proofs(rows, index, candidates, forbidden):
    """Return one witnessing row and inclusive interval per refuted hypothesis."""
    found = {}
    for h in sorted(candidates - forbidden):
        for number in index[h]:
            low, high = conditional_range(rows[number], h, forbidden)
            if low > 0 or high < 0:
                found[h] = (number, low, high)
                break
    return found


def sign_closure(rows, forbidden):
    """Ordinary sign peeling with an initial set of individually proved zeros."""
    reduced = [{k: a for k, a in row.items() if k not in forbidden} for row in rows]
    _, extras, _ = peel(reduced)
    return forbidden | extras


def fixed_point(rows, candidates, seed=()):
    index = row_index(rows)
    forbidden = sign_closure(rows, set(seed))
    totals = [len(forbidden & candidates)]
    while True:
        proofs = single_row_proofs(rows, index, candidates, forbidden)
        if not proofs:
            return forbidden, totals
        forbidden = sign_closure(rows, forbidden | set(proofs))
        totals.append(len(forbidden & candidates))


def archived_cone(law):
    """Check an archived T10 vector on its own law before using its units."""
    rows, _, _ = build(10, law)
    left, base, _ = peel(rows)
    name = "position_cone.json" if law == "position" else "cone.json"
    weights = json.loads((PARENT/name).read_text(encoding="utf-8"))
    unit_masks = check_cone([row for row in left if row], weights)
    assert base.isdisjoint(unit_masks)
    return unit_masks


def vertex_transfer_control(eleven_vertex, ten_position):
    """An explicit passing T11 quotient merges a T10-vertex forbidden mask."""
    basis = [0x8008c8, 0x400200c0, 0x800100c0]
    kernel = span(basis)
    disputed = 0x80810808
    assert len(kernel)==8 and disputed in kernel
    assert disputed in archived_cone("vertex")
    for rows in (ten_position, eleven_vertex):
        assert all(sum(row.get(k, 0) for k in kernel)==0 for row in rows)
    print("  Transfer control: a 42-bit T11 quotient kills 0x80810808 and passes "
          "all T11 vertex and T10 position rows; the T10 vertex cone forbids it.")


def six_dimensional_check(rows):
    coordinates = ((1,0), (6,-3), (7,-4), (8,-3), (9,-4))
    basis = [plaquette_bit(s,y) for s,y in coordinates]
    second = plaquette_bit(2,-1) ^ plaquette_bit(3,-2) ^ plaquette_bit(4,-3)
    basis.insert(1, second)
    assert basis == [0x1, 0x4a, 0x10000, 0x400000, 0x40000000, 0x4000000000]
    target = span(basis)-{0}
    assert len(target)==63
    # Only the eleven-step vertex law participates in this short S6 proof.
    _, forbidden, _ = peel(rows)
    assert len(target & forbidden)==44
    index = row_index(rows)
    first = single_row_proofs(rows, index, target, forbidden)
    assert len(first)==16
    before = forbidden | set(first)
    forbidden = sign_closure(rows, before)
    assert len(forbidden-before)==27 and len(target & forbidden)==60
    second = single_row_proofs(rows, index, target, forbidden)
    assert set(second) == {0x40000000, 0x4000410000, 0x4040010000}
    assert target <= forbidden | set(second)
    print("S6: 44 of 63 from vertex-only sign peeling, 16 from conditional rows, "
          "27 other sign deductions, then the final 3 S6 directions.")


def run(t):
    vertex, _, _ = build(t, "vertex")
    target = set().union(*vertex)
    assert len(target)=={9:2176, 10:7540, 11:26450}[t]
    assert len(vertex)=={9:2518, 10:6632, 11:16690}[t]
    rows = vertex
    if t==11:
        position = [r for r in build(10, "position")[0] if r]
        assert len(position)==5144 and set().union(*position)<=target
        # Summing the two child-vertex equations at tick 11 yields the
        # position law at tick 10. A T10 vertex restriction is not implied.
        rows = vertex+position
        six_dimensional_check(vertex)
        vertex_transfer_control(vertex, position)
    expected = {
        9: [1204,1623,1906,1921],
        10: [2995,3787,4362,4520,4549,4559,4562],
        11: [7960,9701,10726,11361,11460,11492,11499],
    }
    final, totals = fixed_point(rows, target)
    assert totals==expected[t]
    if t==11:
        remaining = [sum(bool(row.keys() - final) for row in block) for block in (vertex, position)]
        assert remaining == [4590, 1294]
        print("  Residual rows: 4590 vertex plus 1294 position, 5884 total before deduplication.")
    print(f"t={t} pure: {totals}; {totals[-1]}/{len(target)} effective columns forbidden.")
    survivors = [len(strip(t,z)-final) for z in (-3,-2,1,2)]
    assert survivors=={9:[0,0,0,0],10:[2,36,41,2],11:[26,153,147,28]}[t]
    print(f"  unrefuted masks on [-3,-2],[-2,-1],[1,2],[2,3]: {survivors}.")
    if t==9:
        assert len(strip(9,-2))==len(strip(9,1))==63
        return
    # At T11 only the T10 position certificate is transferable.
    law = "vertex" if t==10 else "position"
    seed = archived_cone(law)
    assert len(seed)==(296 if t==10 else 55)
    supplemented, extra_totals = fixed_point(rows, target, seed)
    expected_extra = ([3291,4014,4504,4648,4673,4683,4686] if t==10 else
                      [8015,9736,10742,11368,11466,11498,11505])
    assert extra_totals==expected_extra and final<=supplemented
    print(f"  archived T10 {law} cone: {len(seed)} positive columns; "
          f"{extra_totals[-1]} forbidden at fixed point.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticks", type=int, choices=(9,10,11), nargs="+", default=(9,10,11))
    for horizon in parser.parse_args().ticks:
        run(horizon)
