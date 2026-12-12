"""Optional bounded, unrestricted seven-bit trial. Requires python-sat 1.9.dev25.

The archival proof of the interval needs no SAT solver. A satisfying model
is checked on all original rows here. A timeout supplies no width conclusion.
"""
from functools import cache
from itertools import product
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

from probe_kernel import stairs
from row_probe import build, fixed_point
from subspace_census import outer_eleven
from verify_kernels import span, verify


def run():
    outer_eleven()
    rows = build(11)[0] + build(10, "position")[0]
    masks = set().union(*rows)
    _, position, _ = verify(Path(__file__).with_name("t10_position.json.gz"))
    excluded, _ = fixed_point(rows, masks, position)
    anchors = stairs(11, -3)
    assert len(anchors) == 7 and len(excluded) == 14731
    excluded |= span(anchors) - {0}
    pivots = sum(anchors)
    ids = IDPool()
    with Solver(name="cadical195") as solver:
        put = solver.add_clause
        images = {1 << i: [ids.id() for _ in anchors] for i in range(45)
                  if not ((1 << i) & pivots)}

        @cache
        def coordinates(mask):
            if mask in images:
                return images[mask]
            low = (mask & -mask).bit_length() - 1
            high = mask.bit_length() - 1
            bit = (low ^ high).bit_length() - 1
            split = (high >> bit) << bit
            left = mask & ((1 << split) - 1)
            out = []
            for a, b in zip(coordinates(left), coordinates(mask ^ left)):
                z = ids.id()
                for clause in ([-a,b,z], [a,-b,z], [a,b,-z], [-a,-b,-z]):
                    put(clause)
                out.append(z)
            return out

        def mismatch(mask):
            offset = mask & pivots
            return [-x if offset & basis else x
                    for x, basis in zip(coordinates(mask ^ offset), anchors)]

        for mask in sorted(excluded):
            if mask & ~pivots:
                put(mismatch(mask))
        flags = {}
        for mask in sorted(masks - excluded):
            flag = ids.id()
            flags[mask] = flag
            different = mismatch(mask)
            put([flag] + different)
            for v in different:
                put([-flag, -v])
        seen = set()
        for row in rows:
            terms = tuple(sorted((flags[k], a) for k, a in row.items() if k in flags))
            if not terms:
                continue
            if terms[0][1] < 0:
                terms = tuple((j, -a) for j, a in terms)
            if terms in seen:
                continue
            seen.add(terms)
            if len(terms) <= 6:
                for bits in product((0, 1), repeat=len(terms)):
                    if sum(a*v for (_, a), v in zip(terms, bits)):
                        put([-j if v else j for (j, _), v in zip(terms, bits)])
            else:
                literals = [j if a > 0 else -j for j, a in terms for _ in range(abs(a))]
                bound = -sum(a for _, a in terms if a < 0)
                for clause in CardEnc.equals(lits=literals, bound=bound, vpool=ids,
                                              encoding=EncType.totalizer).clauses:
                    put(clause)
        print("Variables, solver clauses and distinct residual equations:",
              ids.top, solver.nof_clauses(), len(seen), flush=True)
        for budget in (1000, 5000, 40000):
            solver.conf_budget(budget)
            result = solver.solve_limited()
            print("Additional conflict budget", budget, "result", result,
                  "cumulative conflicts", solver.accum_stats()["conflicts"], flush=True)
            if result is False:
                print("A fresh refutation would require independent proof checking.")
                return
            if result is True:
                assignment = set(solver.get_model())
                flux = {k: 1 << j for j, k in enumerate(anchors)}
                flux.update({k: sum(1 << j for j, v in enumerate(bits) if v in assignment)
                             for k, bits in images.items()})
                def value(mask):
                    tag = 0
                    while mask:
                        bit = mask & -mask
                        tag ^= flux[bit]
                        mask ^= bit
                    return tag
                assert all(sum(a for k, a in row.items() if value(k) == 0) == 0 for row in rows)
                print("Passing seven-bit columns:", [flux[1 << i] for i in range(45)])
                return


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    run()
