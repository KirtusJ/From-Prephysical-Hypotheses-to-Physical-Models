"""Recover the complete backward circle map from exact wall intersections."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
NAME = "Q17B_Transport"
KERNEL = "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550"
DISK = "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65"
RUNNER = "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b"
TIMES = (3, 3), (3, 6), (3, 9), (9, 6), (9, 9), (6, 12), (12, 15), (27, 27)


def need(condition, label):
    if not condition:
        raise ValueError(label)


def backward(left, right, d, x, t, walls):
    """x, t are affine in final phase y, represented by values at y=0,1.

    Trace a whole open sector back to this slab's start. Split exactly
    when the next hit changes from inside the slab to before its start.
    """
    p, v = walls[0 if d > 0 else 1]
    start = tuple(z - d*s for z, s in zip(x, t))
    hit = tuple((z-p)/(v-d) for z in start)
    need(hit[1] != hit[0], "degenerate hit map")
    root = hit[0]/(hit[0] - hit[1])
    cuts = (left, root, right) if left < root < right else (left, right)
    for lo, hi in zip(cuts, cuts[1:]):
        y = (lo + hi)/2
        time = hit[0] + y*(hit[1] - hit[0])
        if time < 0:
            yield lo, hi, d, start
        else:
            need(0 < time < t[0] + y*(t[1]-t[0]), "invalid time ordering")
            position = tuple(p + v*s for s in hit)
            yield from backward(lo, hi, -d, position, hit, walls)


def maps():
    for h, j in TIMES:
        for indices in product((-1, 0, 1), repeat=4):
            a, b, c, d = (F(k, 3) for k in indices)
            A, B = 36 + a*h, 48 + b*h
            X, Y = A + c*j, B + d*j
            L = Y - X
            if min(B-A, L) < 3:
                continue
            sectors = []
            for l, r, direction, x in (
                (F(0), L, -1, (X, X+1)),
                (L, 2*L, 1, (X+2*L, X+2*L-1)),
            ):
                for step in backward(l, r, direction, x, (j, j), ((A, c), (B, d))):
                    for lo, hi, ray, pos in backward(*step, (h, h), ((36, a), (48, b))):
                        slope = -ray * (pos[1] - pos[0])
                        need(slope > 0, "orientation")
                        z = -ray * (pos[0] - 36)
                        sectors.append((lo, z + lo*slope, z + hi*slope, slope))
            need(sum(s[2]-s[1] for s in sectors) == 24, "degree")
            sites = []
            for k, (lo, z0, z1, slope) in enumerate(sectors):
                prev = sectors[k-1]
                need((z0-prev[2]) % 24 == 0, "discontinuous circle map")
                ratio = slope/prev[3]
                power = ratio.numerator.bit_length() - ratio.denominator.bit_length()
                need(ratio == F(2)**power, "non-dyadic ratio")
                q = lo * (1 << 25)
                need(q.denominator == 1, "position off grid")
                sites.extend((int(q), power))
            yield (h, j, *indices, *sites)


def parse(data, raw):
    need(data["application"] == NAME and data["qemu_reaped"] is True, "session")
    need(data["disk"] == DISK and data["kernel"] == KERNEL, "boot inputs")
    need(data["serial"] == sha256(raw).hexdigest(), "transcript")
    s = raw.decode("utf-8", "replace")
    need("UEFI v" in s and "display: Bochs, 1920x1080" in s, "configuration")
    need(KERNEL + " (measured; equal" in s, "kernel measurement")
    elf = data["elf"]
    need(re.fullmatch("[0-9a-f]{64}", elf) and
         re.findall(r"starting Research \(\d+ bytes, SHA-256 ([0-9a-f]+)\)", s) == [elf],
         "loaded program")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s
         and "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "guest exit")
    lines = [line for line in s.splitlines() if line.startswith("Q17B ")]
    need(lines == data["payload"] and lines[-1:] == ["Q17B fail 0"], "payload")
    return [tuple(map(int, line.split()[1:])) for line in lines[:-1]]


def compare(rows, expected):
    need(len(rows) == len(expected), "case count")
    for actual, target in zip(rows, expected):
        need(actual == target, ("ray mismatch", actual, target))


def main():
    log = HERE / "logs" / NAME
    data = json.loads(log.with_suffix(".json").read_bytes())
    raw = log.with_suffix(".serial").read_bytes()
    need(sha256((HERE / (NAME+".c")).read_bytes()).hexdigest() == data["source"], "source")
    need(data["loader"] == RUNNER, "runner")
    expected = list(maps())
    rows = parse(data, raw)
    compare(rows, expected)
    # Paired changes preserve the sum of log jumps. Refresh the serial
    # hash and copied payload so only the physics check catches them.
    tests = []
    for line in data["payload"][:-1]:
        fields = line.split()
        fields[8] = str(int(fields[8]) + 1)
        fields[-1] = str(int(fields[-1]) - 1)
        tests.append((line, " ".join(fields)))
    tests += [("Q17B fail 0", "Q17B fail 1"), ("DONE: exit 0", "DONE: exit 1"),
              (data["elf"], "0"*64), (KERNEL + " (measured", "0"*64 + " (measured")]
    for old, new in tests:
        changed = raw.replace(old.encode(), new.encode(), 1)
        need(changed != raw, "mutation missed")
        copied = dict(data, serial=sha256(changed).hexdigest(), payload=[
            line for line in changed.decode("utf-8", "replace").splitlines()
            if line.startswith("Q17B ")])
        try:
            compare(parse(copied, changed), expected)
        except ValueError:
            continue
        raise RuntimeError(("mutation accepted", old))
    counts = Counter(len(row[7::2]) for row in rows)
    smooth = [row for row in rows if not any(row[7::2])]
    print("PASS Q17B", len(rows), "cases,", sum(counts.elements()), "sites,",
          len(smooth), "continuous slopes,",
          sum(any(row[2:6]) for row in smooth), "moving,",
          len(tests), "mutations rejected. Sites per case", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
