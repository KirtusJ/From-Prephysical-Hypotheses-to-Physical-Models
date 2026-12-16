"""Q19.A. Compare the coordinate guest to exact scalar, tensor and vector factors."""
import hashlib
import json
import re
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q19A_Locked"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def multiply(p, q):
    values = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            values[i+j] += a*b
    return values


def factors(w, v, d):
    # d=a^2. Eigenvalues are scaled by 2d.
    t = 2*d
    b = w*w
    poly = [1, 2*b-t]
    for _ in range(5):
        poly = multiply(poly, [1, -t-b])
    for _ in range(3):
        poly = multiply(poly, [1, b, -t*(t-b)-2*v*v])
    rank = 40 - int(t == 2*b) - 3*int(t*(t-b)+2*v*v == 0)
    return poly[1:], rank


def expected():
    rows = []
    ranks = Counter()
    mix = 0
    for w, v, d in product((-2, 0, 2), (-3, 0, 3), range(1, 9)):
        energy = v*v + w**4
        coef, rank = factors(w, v, d)
        ranks[rank] += 1
        mix += int(rank != factors(w, 0, d)[1])
        row = (w, v, d, 3*energy, energy, energy, energy, 2*w**3, 12*w**6,
               v, *coef, rank)
        rows.append("Q19A " + " ".join(map(str, row)))
    need(ranks == {40: 64, 39: 6, 37: 2} and mix == 4, "rank controls")
    return rows + ["Q19A fail 0"]


def check_family():
    # Representative crossing, rescaled onto unit initial tori.
    # The times of purely electric initial data are addressed analytically.
    for j in (1, 4, 64, 1024):
        s = F(1, 4+4*j)
        w, v, a, c = 2*s, 3*s*s, 2*s, 5*s*s
        need(a < 1 and v*v+w**4 == c*c, "Friedmann")
        b, e = w*w/(2*a*a), v/(2*a*a)
        need(2*b == 1 and e == F(3, 8), "event")
        need(-4*b*(v/w+c/a)/a == -4, "proper derivative")
        # W^2=c. Condition (W-w)/c < w/c for the earlier envelope.
        need(c < (2*w)**2, "first crossing")
        need((1-a*a)/(2*c) > 0, "time")


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q19A ")]


def check(meta, data, reference):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == reference, "component mismatch")


def mutations(meta, data, rows):
    changes = [("Q19A fail 0", "Q19A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    stem = HERE / "logs" / APP
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    data = stem.with_suffix(".serial").read_bytes()
    check_family()
    ref = expected()
    check(meta, data, ref)
    count = mutations(meta, data, ref)
    print(f"PASS Q19.A | {len(ref)-1} matrices | ranks 40:64 39:6 37:2 "
          f"| 4 ranks changed by omitting time-space terms | {count} mutations rejected")


if __name__ == "__main__":
    main()
