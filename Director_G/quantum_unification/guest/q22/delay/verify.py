"""Exact Q22.B profile, clock and polarization checks. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q22B_Delay"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def record(label, values):
    need(all(int(x) == x for x in values), "noninteger encoding")
    return "Q22B "+label+" "+" ".join(str(int(x)) for x in values)


def expected():
    rows = []
    adverse = 0
    for t, loc, lam, error in product((-8, 0, 8), (0, 1), range(3), (-1, 0, 1)):
        # m = 8 pi G = 1. exp(x) is 1 or 2 and y=0.
        r = F(1+loc)
        a, b = t, t*(r+1/r)/2
        K = -t*t*((r-1/r)/2)**2
        optical = K+4*lam*(a*a+b*b)
        sig = optical/2+error
        wave = optical-2*sig
        no_dual_x, no_dual_y = wave-4*lam*b*b, wave-4*lam*a*a
        adverse += (no_dual_x != no_dual_y)
        rows.append(record("form", (t, loc, lam, error, K, sig, 1, 0, 0, wave, 0, wave,
                                    no_dual_x, no_dual_y)))
    unit = 5898240
    for n, b, c, length, lam in product(range(1, 4), range(-1, 2), range(-1, 2), (1, 3), range(3)):
        poly = (1, b, c)
        integral = sum(F(x*y, j+k+1) for j, x in enumerate(poly) for k, y in enumerate(poly))
        fluence = F(n, 16)**2*length*integral
        delay = 4*lam*fluence  # observer proper time divided by sqrt(2)
        vals = (fluence, -delay, 1, length+1+delay, delay)
        rows.append(record("clock", (n, b, c, length, lam, *(unit*z for z in vals))))
    need(adverse == 12, "off-axis dual control")
    return rows + ["Q22B fail 0"]


# Host-only, center at unit amplitude. Build the 110 by 110 reduced matrix
# directly from coordinate contractions, rather than specifying its eigenspaces.
def basis(i, j):
    return [[int((a, b) == (i, j))-int((a, b) == (j, i))
             for b in range(4)] for a in range(4)]


def pair(X, Y):
    dual = [1, 0, 2, 3]  # null metric in the u,v slots
    return sum(X[i][j]*Y[dual[i]][dual[j]] for i, j in combinations(range(4), 2))


def wedge(X, Y):
    return sum(X[0][i]*Y[j][k]+Y[0][i]*X[j][k] for i, j, k in ((1, 2, 3), (2, 3, 1), (3, 1, 2)))


def commutator(X, Y):
    A = [[sum(X[i][k]*Y[j][l] for k, l in enumerate((1, 0, 2, 3)))
          for j in range(4)] for i in range(4)]
    return [[A[i][j]-A[j][i] for j in range(4)] for i in range(4)]


def columns():
    active = {0: basis(0, 2), 1: basis(0, 3)}
    L = basis(1, 0)
    pairs = list(combinations(range(10), 2))
    for species, axis in product([*range(10), *pairs], (2, 3)):
        W = basis(1, axis)
        gram, long = Counter(), Counter()
        for j, U in active.items():
            for parity, contraction in enumerate((pair, wedge)):
                gram[parity, species, j] += contraction(W, U)
                gram[parity, j, species] += contraction(W, U)
        for i, j in pairs:
            if species == i and j in active:
                long[i, j] -= pair(L, commutator(W, active[j]))
            if species == j and i in active:
                long[i, j] -= pair(L, commutator(active[i], W))
            if species == (i, j):
                if j in active:
                    long[i] -= pair(W, commutator(L, active[j]))
                if i in active:
                    long[j] -= pair(W, commutator(active[i], L))
        yield gram, long


def dot(x, y):
    return sum(a*y[i] for i, a in x.items())


def nullity(matrix, root):
    rows = [[F(a-(root if i == j else 0)) for j, a in enumerate(row)]
            for i, row in enumerate(matrix)]
    n = len(rows)
    r = 0
    for j in range(n):
        for i in range(r, n):
            if rows[i][j]:
                rows[r], rows[i] = rows[i], rows[r]
                break
        else:
            continue
        for i in range(r+1, n):
            if rows[i][j]:
                f = rows[i][j]/rows[r][j]
                for h in range(j, n):
                    rows[i][h] -= f*rows[r][h]
        r += 1
    return n-r


def spectrum():
    cols = list(columns())
    need(len(cols) == 110, "polarization count")
    for kappa, lam in ((1, 1), (2, 1), (3, 1), (1, 0), (0, 1), (0, 0)):
        H = [[2*lam*dot(g, h)-kappa**2*dot(c, d) for h, d in cols] for g, c in cols]
        values = Counter()
        for root, mult in ((8*lam, 81), (8*lam-kappa**2, 18),
                           (8*lam-2*kappa**2, 9), (16*lam, 2)):
            values[root] += mult
        for root, mult in values.items():
            need(nullity(H, root) == mult, (kappa, lam, root, mult))


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q22B ")]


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
        for i in range(6 if " form " in row else 7, len(row.split())):
            fields = row.split()
            fields[i] = str(int(fields[i])+1)
            yield row, " ".join(fields)
        if " clock " in row:
            # Treat the changed v coordinate as an uncorrected arrival marker.
            fields = row.split()
            fields[-1] = str(-int(fields[-3]))
            yield row, " ".join(fields)
    yield "Q22B fail 0", "Q22B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    rows = expected()
    check(receipt, data, rows, source)
    spectrum()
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
    print(f"PASS Q22.B | {len(rows)-1} rows | six 110-dimensional spectra | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
