"""Check 529 positive T11 quotient exclusions. Only the G6 row_probe module is needed.

python -B cascade_certificate.py PATH/TO/eleven_step
--check-strip also repeats the full rule on the 26 originally unresolved strip masks.
--make-from FILE reconstructs the certificate from whitespace-separated target masks.
"""
import argparse
from collections import Counter
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys
from time import perf_counter


def quotient(row, h, seed):
    terms = {}
    for k, a in row:
        other = k ^ h
        if other not in seed:
            q = min(k, other)
            terms[q] = terms.get(q, 0) + a
    return [(k, a) for k, a in terms.items() if a]


def inspect(terms, known):
    constant = 0
    deps, free = set(), []
    for k, a in terms:
        bit = known.get(k)
        if bit is None:
            free.append((k, a))
        else:
            value, cause = bit
            constant += a * value
            if cause >= 0:
                deps.add(cause)
    lo = constant + sum(a for _, a in free if a < 0)
    hi = constant + sum(a for _, a in free if a > 0)
    if lo > 0 or hi < 0:
        return None, deps
    if lo == 0 or hi == 0:
        return [(k, int((a < 0 and lo == 0) or (a > 0 and hi == 0))) for k, a in free], deps
    return [], deps


def discover(rows, h, seed):
    reduced = [quotient(row, h, seed) for row in rows]
    known = {0: (1, -1)}
    history = []
    while True:
        previous = len(history)
        for i, row in enumerate(reduced):
            forced, deps = inspect(row, known)
            if forced is None:
                essential = set(deps)
                pending = list(deps)
                while pending:
                    older = history[pending.pop()][1] - essential
                    essential.update(older)
                    pending.extend(older)
                return [history[j][0] for j in sorted(essential)] + [i]
            if forced:
                event = len(history)
                history.append((i, deps))
                known.update((k, (bit, event)) for k, bit in forced)
        if len(history) == previous:
            return None


def replay(rows, h, seed, chain):
    known = {0: (1, -1)}
    for i, ri in enumerate(chain):
        assert type(ri) is int and 0 <= ri < len(rows)
        forced, _ = inspect(quotient(rows[ri], h, seed), known)
        if i + 1 == len(chain):
            assert forced is None
        else:
            assert forced
            known.update((k, (bit, i)) for k, bit in forced)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("eleven_step", type=Path)
    ap.add_argument("--check-strip", action="store_true")
    ap.add_argument("--make-from", type=Path)
    args = ap.parse_args()
    sys.path.insert(0, str(args.eleven_step.resolve()))
    from row_probe import build, fixed_point, strip
    start = perf_counter()
    source = build(11, "vertex")[0] + build(10, "position")[0]
    active = set().union(*source)
    seed, stages = fixed_point(source, active)
    assert stages == [7960, 9701, 10726, 11361, 11460, 11492, 11499]
    rows = sorted({tuple(sorted((k,a) for k,a in row.items() if k not in seed))
                   for row in source} - {()})
    assert len(active) == 26450 and len(rows) == 5164
    certificate = Path(__file__).with_name("nano_529.json.gz")
    if args.make_from:
        targets = sorted(set(map(int, args.make_from.read_text().split())))
        chains = []
        for h in targets:
            chain = discover(rows, h, seed)
            assert chain
            replay(rows, h, seed, chain)
            chains.append((h, chain))
        certificate.write_bytes(gzip.compress(json.dumps(chains, separators=(",", ":")).encode(), mtime=0))
    chains = json.loads(gzip.decompress(certificate.read_bytes()))
    masks = [h for h, _ in chains]
    assert len(masks) == 529 and masks == sorted(set(masks)) and set(masks) <= active - seed
    for h, chain in chains:
        assert chain
        replay(rows, h, seed, chain)
    strip_open = strip(11, -3) - seed
    five = {0x8000000008, 0x8000010800, 0x8040000000, 0x8040800000, 0x8040810800}
    assert len(strip_open) == 26 and set(masks) & strip_open == five
    if args.check_strip:
        assert {h for h in strip_open if discover(rows,h,seed)} == five
    digest = sha256(("".join(str(h) + "\n" for h in masks)).encode("ascii")).hexdigest()
    print(f"Seed {len(seed)}, fresh certificates {len(masks)}, certified total {len(seed)+len(masks)}.")
    print("Outer strip", len(five), "of", len(strip_open), "; proof rows", sum(len(chain) for _,chain in chains))
    print("SHA-256 of sorted decimal masks, one per ASCII LF line:", digest)
    print(f"Elapsed {perf_counter()-start:.2f} s")
