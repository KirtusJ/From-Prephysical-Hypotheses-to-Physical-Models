"""Q21.B. Exact rational rank checks on wedge amplitudes, stdlib only."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q21B_Constitutive"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
PAIRS = ((1, 1), (1, 2), (2, 1), (2, 3), (3, 2))
RAYS = ((0, 0, 1), (-1, 2, 2), (3, 4, 0))
SPEEDS = ((0, 1), *PAIRS, (4, 3))


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def rank(rows):
    matrix = [list(map(F, row)) for row in rows]
    r = 0
    for j in range(6):
        for i in range(r, len(rows)):
            if matrix[i][j]:
                matrix[i], matrix[r] = matrix[r], matrix[i]
                break
        else:
            continue
        for i in range(r+1, len(rows)):
            fac = matrix[i][j]/matrix[r][j]
            if fac:
                matrix[i] = [x-fac*y for x, y in zip(matrix[i], matrix[r])]
        r += 1
    return r


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))


def grid():
    for h, (p, q), r, (a, b) in product(range(2), PAIRS, range(3), SPEEDS):
        for sign in ((1, -1) if a else (1,)):
            yield h, p, q, r, sign*a, b


def test(params):
    h, p, q, r, a, b = params
    k = tuple(b*i for i in RAYS[r])
    w = a*isqrt(dot(RAYS[r], RAYS[r]))
    # n wedge a for a=e^0 and two spatial representatives modulo k.
    pivot = next(i for i, v in enumerate(k) if v)
    span = [(k, (0, 0, 0))]
    for j in range(3):
        if j != pivot:
            e = tuple(int(i == j) for i in range(3))
            span.append((tuple(w*t for t in e), cross(e, k)))
    # All representatives are negated together, so the Hessian is unchanged.
    if h == 0:
        diag = 4*p*p+q*q, p*p+4*q*q
        z = 2*(q*q-p*p)
        A = ((diag[0], z), (z, diag[1]))
        C = 5*p*p
    else:
        C = 2*p*q
        A = ((C, 0), (0, C))
    t = h*(p*p-q*q)
    D = ((1, -1+t), (-1-t, 2))

    def restricted(i, j, wrong=False):
        c, l = divmod(i, 3)
        d, s = divmod(j, 3)
        x, y = span[l]
        u, v = span[s]
        return (A[c][d]*dot(x, u)-C*(c == d)*dot(y, v)
                + D[c][d]*dot(x, v)+(D[c][d] if wrong else D[d][c])*dot(y, u))

    def gram(wrong=False):
        return [[restricted(i, j, wrong) for j in range(6)] for i in range(6)]

    matrix = gram()
    need(matrix == [list(x) for x in zip(*matrix)], "reciprocity")
    null = int(abs(a) == b)
    m = 6-rank(matrix)
    predicted = 2*int(abs(a)*q == b*p)+2*(int(abs(a)*p == b*q) if h else null)
    need(m == predicted, "polarization count")
    wrong = bool(t) and rank(gram(True)) != 6-m
    return (m+null, 6-rank(matrix[:3])+null, m+1), wrong


def expected():
    rows = []
    no_b = no_h = transpose = 0
    for params in grid():
        (full, partial, dual), lost = test(params)
        rows.append("Q21B "+" ".join(map(str, (*params, full, partial, dual))))
        no_b += partial != full
        no_h += dual != full
        transpose += lost
    print(f"Nullity changes | omit constitutive rows {no_b}, omit H identity {no_h}, wrong transpose {transpose}")
    return rows + ["Q21B fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q21B ")]


def check(receipt, data, reference, source):
    need(all(receipt[k] == v for k, v in PINS.items()), "configuration")
    need(receipt["application"] == APP and receipt["qemu_reaped"] is True, "run")
    need(receipt["source"] == source and receipt["serial"] == digest(data), "digest")
    text = data.decode(errors="replace")
    need("UEFI v" in text and "display: Bochs, 1920x1080" in text, "boot")
    need(receipt["kernel"]+" (measured; equal" in text, "kernel")
    starts = re.findall(r"starting Research \(\d+ bytes, SHA-256 ([0-9a-f]{64})\)", text)
    need(starts == [receipt["elf"]], "ELF")
    need(text.count("Research ended") == 1 and "Research ended DONE: exit 0 " in text
         and "ended FAULT" not in text and "KERNEL STOPPED:" not in text, "exit")
    need(payload(data) == receipt["payload"] == reference, "numeric record")


def changes(rows, elf):
    for row in rows[:-1]:
        for i in (-3, -2, -1):
            fields = row.split()
            fields[i] = str(int(fields[i])+1)
            yield row, " ".join(fields)
    yield "Q21B fail 0", "Q21B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    need(all(1000003 % j for j in range(2, isqrt(1000003)+1)), "field characteristic")
    rows = expected()
    check(receipt, data, rows, source)
    rejected = 0
    for old, new in changes(rows, receipt["elf"]):
        need(old != new and data.count(old.encode()) == 1, "mutation")
        altered = data.replace(old.encode(), new.encode(), 1)
        edited = dict(receipt, serial=digest(altered), payload=payload(altered))
        try:
            check(edited, altered, rows, source)
        except RuntimeError:
            rejected += 1
        else:
            raise RuntimeError("mutation accepted")
    print(f"PASS Q21.B | {len(rows)-1} rows | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
