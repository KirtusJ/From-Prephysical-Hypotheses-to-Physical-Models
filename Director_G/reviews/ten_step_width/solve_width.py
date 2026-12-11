"""Independent OR-Tools CP-SAT decision model for a fixed B5 register width."""
import argparse
import json
from pathlib import Path
from functools import cache
from ortools.sat.python import cp_model
from cancellation import build, peel, check_cone, span


def decide(width, workers, seconds, ticks, log, law):
    rows, _, _ = build(ticks, law)
    reduced, forced, _ = peel(rows)
    active = [r for r in reduced if r]
    basis = []
    if ticks == 10:
        weights = json.loads(Path(__file__).with_name("cone.json" if law == "vertex" else "position_cone.json").read_text())
        forced.update(check_cone(active, weights))
        basis = [1, 2, 0x880, 0x410000]
    if not span(basis) - {0} <= forced:
        raise ValueError("Uncertified basis normalization")
    # Extend the forced-injective subspace, if the actual forbidden set permits it.
    space = span(basis)
    while len(basis) < width:
        extension = next((v for v in sorted(forced) if all(v ^ s in forced for s in space)), None)
        if extension is None:
            break
        space.update([v ^ extension for v in space])
        basis.append(extension)
    model = cp_model.CpModel()
    @cache
    def bits(mask):
        result = tuple(model.new_bool_var("") for _ in range(width))
        tail = mask & (mask - 1)
        if tail:
            for x, y, z in zip(bits(tail), bits(mask ^ tail), result):
                model.add_bool_xor([x, y, z.Not()])
        return result
    for i, v in enumerate(basis):
        for j, bit in enumerate(bits(v)):
            model.add(bit == int(i == j))
    for mask in sorted(forced):
        model.add_bool_or(bits(mask))
    @cache
    def merged(mask):
        zero = model.new_bool_var("")
        image = bits(mask)
        model.add_bool_or([zero, *image])
        for bit in image:
            model.add_implication(zero, bit.Not())
        return zero
    count = 0
    for row in active:
        terms = [a * merged(k) for k, a in row.items() if k not in forced]
        if terms:
            model.add(sum(terms) == 0)
            count += 1
    # Extend an ordered basis of the image as each new independent column appears.
    seen = [model.new_constant(int(i < len(basis))) for i in range(width)]
    for i in range((ticks - 1) * (ticks - 2) // 2):
        column = bits(1 << i)
        for j in range(len(basis), width):
            if j:
                model.add_implication(column[j], seen[j - 1])
            for low in column[:j]:
                model.add_bool_or([column[j].Not(), seen[j], low.Not()])
        following = list(seen)
        for j in range(len(basis), width):
            following[j] = model.new_bool_var("")
            model.add_max_equality(following[j], [seen[j], column[j]])
        seen = following
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = workers
    if seconds:
        solver.parameters.max_time_in_seconds = seconds
    solver.parameters.log_search_progress = log
    print(law, "T, width, basis masks, forbidden masks, active equations, cached images:", ticks, width,
          [hex(x) for x in basis], len(forced), count, bits.cache_info().currsize, flush=True)
    status = solver.solve(model)
    print(solver.response_stats(), flush=True)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        table = [sum(solver.value(bit) << j for j, bit in enumerate(bits(1 << i)))
                 for i in range((ticks - 1) * (ticks - 2) // 2)]
        def image(mask):
            value = 0
            while mask:
                bit = mask & -mask
                value ^= table[bit.bit_length()-1]
                mask ^= bit
            return value
        if any(sum(a for k, a in row.items() if image(k) == 0) for row in rows):
            raise ArithmeticError("Returned assignment violates an original equation")
        print("verified fluxes", *map(hex, table))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=6)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--seconds", type=float, default=0)
    parser.add_argument("--ticks", type=int, default=10)
    parser.add_argument("--law", choices=("vertex", "position"), default="vertex")
    parser.add_argument("--log", action="store_true")
    args = parser.parse_args()
    decide(args.width, args.workers, args.seconds, args.ticks, args.log, args.law)
