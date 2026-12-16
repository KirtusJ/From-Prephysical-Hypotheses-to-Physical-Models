"""Q26.B. Cech chambers, ambient obstruction spaces and restriction controls. Standard library."""
from hashlib import sha256
from itertools import combinations, product
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q26B_Ambient"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


V = ((0, 0, 0, 0), (-2, 0, 1, 1), (0, -1, 0, 1), (1, 0, 1, -2), (1, 1, -2, 0))

# (trace, determinant) in the natural two-dimensional lift for 1, A, B, AB.
GROUP = ((2, 1), (0, -1), (0, -1), (0, 1))


def line(tag, *entries):
    return "Q26B "+tag+" "+" ".join(map(str, entries))


def factor(k, tr, det):
    # [z^n] 1/(1-tr(g)z+det(g)z^2). The inverse lift has the same trace.
    n = k if k >= 0 else -k-2
    a, b = 0, 1
    for _ in range(n):
        a, b = b, tr*b-det*a
    return b if k >= 0 else det*b


def ambient(k):
    if -1 in k:
        return [-1, 0, 0, 0, 0]
    return [sum(v <= -2 for v in k),
            *[prod(factor(v, *g) for v in k) for g in GROUP]]


def chambers():
    rows = []
    total = bad = 0
    for lo in range(16):
        size = nd = nh = np = adverse = 0
        trace = [0]*5
        for pair in product(range(4), repeat=2):
            pattern = (lo % 4, lo//4, *pair)
            d = [s.bit_count() for s in pattern]
            n = [v+1 for v in d]
            p = [(1, 0, 0, 2)[s] for s in pattern]
            size += prod(n)
            for i in range(4):
                nd += d[i]*prod(n[:i])*prod(n[i+1:])
                nh += prod(p[:i])*int(d[i] > 0)*prod(n[i+1:])
            np += prod(p)
            for i, j in combinations(range(4), 2):
                adverse += d[i]*d[j]*prod(n[k] for k in range(4) if k not in (i, j))
            if prod(p):
                trace[pattern.count(0)] += 1
        total += size
        bad += adverse
        rows.append(line("cells", lo, size, nd, nh, np, adverse, *trace))
    need(total == 8**4 and bad == 6*4**2*8**2, "tensor counts")
    return rows


def coefficients(tag, i, j, s):
    k = tuple(x+(1 if tag == 3 else -1)*y for x, y in zip(V[i], V[j]))
    if tag == 5:
        k = (-2, -3, 2, 3)
    k = tuple(x-2*s for x in k)
    q, dim, a, b, ab = ambient(k)
    even = (dim+a)//2
    fixed = (-1)**q*(b+ab)//2 if dim else 0
    inv = (dim+a+b+ab)//4
    need(even+(-1)**max(q, 0)*fixed == 2*inv, "projector")
    return line("coefficients", tag, i, j, s, *k, q, dim, even, fixed, inv), (q, dim, inv)


def ambient_spaces():
    cases = [(0, 0, 0)]
    for i in range(1, 5):
        cases.extend([(1, i, 0), (2, 0, i)])
        for j in range(1, 5):
            if i < j:
                cases.append((3, i, j))
            cases.append((4, i, j))
    cases.append((5, 0, 0))
    rows = []
    result = {}
    for s in (0, 1):
        for tag, i, j in cases:
            row, (q, dim, inv) = coefficients(tag, i, j, s)
            rows.append(row)
            if dim:
                key = tag, s, q
                x, y = result.get(key, (0, 0))
                result[key] = x+dim, y+inv
    # (bundle, twist, cohomological degree): (upstairs, invariant).
    # Last two entries are a separate synthetic failure case.
    need(result == {
        (0, 0, 0): (1, 1), (0, 1, 4): (1, 1),
        (1, 0, 1): (12, 3), (2, 1, 3): (12, 3),
        (3, 0, 1): (4, 1), (3, 1, 3): (4, 1),
        (4, 0, 0): (4, 4), (4, 0, 1): (48, 12),
        (4, 1, 3): (48, 12), (4, 1, 4): (4, 4),
        (5, 0, 2): (24, 6), (5, 1, 2): (24, 6)}, "cohomology table")
    return rows


def square_test(order=8):
    """One nonlinear gluing test with opposite arrows on factors 1 and 4.

    Matrices of Laurent sections in the original split bundle, written
    on the dense torus. The labels 0,1 mean U_x,U_y. H_s and W_s glue in
    the first and fourth factors, respectively, with the other patch fixed.
    """
    def add(*terms):
        out = {}
        for sign, matrix in terms:
            for key, val in matrix.items():
                out[key] = out.get(key, 0)+sign*val
        return {key: v for key, v in out.items() if v}

    def mul(a, b):
        return add(*[(c*d, {(i, l, m+u, n+v): 1})
                     for (i, j, m, n), c in a.items()
                     for (k, l, u, v), d in b.items() if j == k])

    def regular(mat, axis, patch):
        for i, j, m, n in mat:
            r = m if axis == 0 else n
            k = V[i][axis]-V[j][axis]
            need(r >= 0 if patch == 0 else k-r >= 0, "patch regularity")

    identity = {(1, 1, 0, 0): 1, (3, 3, 0, 0): 1}
    f = {(1, 3, -1, 1): 1, (1, 3, -2, 2): -1}
    g = {(3, 1, 3, -1): 1, (3, 1, 0, -2): -1}
    for matrix in (f, g):
        for (i, j, m, n), c in matrix.items():
            reverse = (i, j, V[i][0]-V[j][0]-m, V[i][3]-V[j][3]-n)
            need((m+n) % 2 == 0 and matrix[reverse] == -c, "equivariant tangent")
    H = [[identity, f], [identity, f]]
    W = [[identity, g], [identity, g]]

    def residual(r, low):
        left = add(*[(1, mul(H[0][i], W[1][r-i])) for i in range(low, r-low+1)])
        right = add(*[(1, mul(W[0][i], H[1][r-i])) for i in range(low, r-low+1)])
        return add((1, left), (-1, right))

    counts = []
    for r in range(2, order+1):
        err = residual(r, 1)
        counts.append(len(err))
        for chart in H+W:
            chart.append({})
        # Cancel the coefficient using regular edge sections. The only
        # forbidden case is a simultaneous pair of strict two-sided poles.
        for key, c in err.items():
            i, j, m, n = key
            if n <= V[i][3]-V[j][3]:
                H[1][r][key] = c
            elif n >= 0:
                H[0][r][key] = -c
            elif m <= V[i][0]-V[j][0]:
                W[1][r][key] = -c
            elif m >= 0:
                W[0][r][key] = c
            else:
                raise RuntimeError("nonzero obstruction")
    for r in range(order+1):
        need(not residual(r, 0), "square gluing")
        for patch in (0, 1):
            regular(H[patch][r], 3, patch)
            regular(W[patch][r], 0, patch)
    need(all(counts), "uncorrected path should fail at every tested order")
    return counts


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q26B ")]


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
    rows = payload(data)
    need(rows == receipt["payload"] and len(rows) == len(reference), "payload")
    need(rows == reference, "ambient cohomology or Cech contraction")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"cells": 3, "coefficients": 6}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "Q26B fail 0", "Q26B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    print("uncorrected residual terms at orders 2..8", square_test())
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    rows = chambers()+ambient_spaces()+['Q26B fail 0']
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
    print(f"PASS Q26.B | 4096 cochains | 64 weights | 12 tangent directions | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
