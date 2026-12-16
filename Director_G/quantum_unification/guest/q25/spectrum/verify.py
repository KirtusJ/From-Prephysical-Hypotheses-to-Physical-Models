"""Q25.B. Equivariant ranks, cochain contraction, duality and gauge algebra. Standard library."""
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q25B_Spectrum"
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
U = ((0, 0, 0, 0), (-2, -2, 2, 2), (0, 2, -1, -1), (1, -1, 0, 0), (1, 1, -1, -1))
# (trace, determinant) in the natural two-dimensional lift for 1, A, B, AB.
GROUP = ((2, 1), (0, -1), (0, -1), (0, 1))
CHARS = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))


def line(tag, *entries):
    return "Q25B "+tag+" "+" ".join(map(str, entries))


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


def sector(tag, i, j):
    sign = 1 if tag == 3 else -1
    k = tuple(x+sign*y for x, y in zip(V[i], V[j]))
    need(sum(k) == 0, "linearization")
    a = ambient(k)
    b = ambient([x-2 for x in k])
    need(a[0] < 0 or a[0] != b[0], "multiplication rank needed")
    dims = [[0]*4 for _ in range(4)]
    for offset, (deg, *traces) in enumerate((a, b)):
        if deg < 0:
            continue
        q = deg-offset
        need(0 <= q <= 3, "Koszul degree")
        for s, chi in enumerate(CHARS):
            v = sum(t*u for t, u in zip(chi, traces))
            need(v >= 0 and v % 4 == 0, "multiplicity")
            dims[q][s] += v//4
    index = 2*sum(prod(c) for c in combinations(k, 3)) + 2*sum(k)
    for s in range(4):
        need(4*sum((-1)**q*dims[q][s] for q in range(4)) == index, "equivariant index")
    return line("sector", tag, i, j, *k, *a, *b, *sum(dims, [])), k, dims


def all_sectors():
    cases = [(0, 0, 0)]
    for i in range(1, 5):
        cases.extend([(1, i, 0), (2, 0, i)])
        for j in range(1, 5):
            if i < j:
                cases.append((3, i, j))
            if i != j:
                cases.append((4, i, j))
    rows, by_k, matter = [], {}, {}
    for tag, i, j in cases:
        row, k, dims = sector(tag, i, j)
        rows.append(row)
        by_k[k] = dims
        if dims[1][0]:
            matter[tag, i, j] = dims[1][0]
    for k, dims in by_k.items():
        need(by_k[tuple(-x for x in k)] == dims[::-1], "Serre duality")
    need(matter == {(1, 1, 0): 1, (1, 3, 0): 1, (1, 4, 0): 1, (3, 2, 4): 1,
                    (4, 1, 2): 1, (4, 1, 3): 2, (4, 3, 1): 2, (4, 3, 2): 4, (4, 4, 3): 3},
         "downstairs spectrum")
    need(by_k[(-1, 0, 2, -1)][2][0] == 1, "pair target")
    return rows


def gauge_test():
    # Three visible and three hidden traceless generators.
    def image(matrix, x):
        return tuple(sum(t*y for t, y in zip(x, row)) for row in zip(*matrix[1:]))

    def det(m):
        if len(m) == 1:
            return m[0][0]
        return sum((-1)**j*v*det([row[:j]+row[j+1:] for row in m[1:]])
                   for j, v in enumerate(m[0]))

    def rank(m):
        for k in range(min(len(m), len(m[0])), 0, -1):
            for cols in combinations(range(len(m[0])), k):
                for rows in combinations(m, k):
                    if det([[row[j] for j in cols] for row in rows]):
                        return k
        return 0

    basis = [(1, 0, 0, -1), (0, 1, 0, -1), (0, 0, 1, -1)]
    v, u = [[image(matrix, x) for x in basis] for matrix in (V, U)]
    need((rank(v), rank(u), rank(v+u)) == (3, 2, 3), "axion ranks")
    kernel = [(-4, 3, 1, 0, 2, 3, -3, -2), (1, -2, 0, 1, 0, -1, 1, 0),
              (0, 0, 0, 0, 1, -3, -3, 5)]
    need(rank(kernel) == 3, "independent generators")
    for x in kernel:
        need(sum(x[:4]) == sum(x[4:]) == 0, "traceless")
        need(image(V, x[:4]) == tuple(-a for a in image(U, x[4:])), "axion kernel")
    # Q25.C shift row imported as a conditional input, up to a common multiple.
    shift = (0, -8, 0, 8, 16, -16, 8, -8)
    need([sum(t*a for t, a in zip(x, shift)) for x in kernel] == [-48, 48, 0],
         "conditional kernel")
    allowed = [(i, j) for i, j in combinations_with_replacement((1, 3, 4), 2)
               if sorted((i, j, 2, 4)) == [1, 2, 3, 4]]
    need(allowed == [(1, 3)], "charge selection")


def eigenvectors(det_sign):
    # Characters on the H^1(-2) factor give det_sign in both generators.
    A = (1, -1, -1, 1)
    return [v for v in product((-1, 0, 1), repeat=4) if any(v)
            and all(v[i] == det_sign*A[i]*v[i] == det_sign*v[3-i] for i in range(4))]


def monomial(pole, i, j, code):
    coords = (2*i+code//2, 2*j+code%2)
    return tuple(int(n in coords)-int(n//2 == pole) for n in range(8))


def products():
    coeff = (0, 1, -1, 0)
    need(eigenvectors(-1) == [tuple(-x for x in coeff), coeff], "signed lift")
    need(eigenvectors(1)[-1] == (1, 0, 0, 1), "missing determinant control")
    rows = [line("invariant", *coeff)]
    factors = [(0, 2, 3), (3, 0, 2), (2, 0, 3)]
    for i, j in product(range(4), repeat=2):
        for l in (-1, 0, 1, 2, 3):
            terms = (i, j) if l < 0 else (i, j, l)
            z = [monomial(*f, n) for f, n in zip(factors, terms)]
            ex = tuple(map(sum, zip(*z)))
            k = tuple(x+y for x, y in zip(ex[::2], ex[1::2]))
            need(k == ((-1, 0, 2, -1) if l < 0 else (0, 0, 0, 0)), "multidegree")
            # A Cech 1-class on the first P^1 survives only with two strict poles.
            need(max(ex[:2]) >= 0, "Laurent obstruction")
            poles = [r[0] for r in factors[:len(terms)]]
            orient = (-1)**sum(a > b for a, b in combinations(poles, 2))
            c = orient*prod(coeff[n] for n in terms)
            if not c:
                continue
            # delta(s_x,s_y) = s_y - s_x, choosing s_y when both are allowed.
            sx, sy = min(((u, v) for u, v in product((-1, 0, 1), repeat=2)
                          if v-u == c and (not u or ex[1] >= 0) and (not v or ex[0] >= 0)),
                         key=lambda p: abs(p[0]))
            rows.append(line("primitive", i, j, l, c, *ex, sx, sy, sy-sx-c))

    # H^3(-3,-2,0,-3) is dual to H^1(1,0,-2,1) on the ambient fourfold.
    # Wedge order 1,2,4,3 gives the negative identity in monomial dual bases.
    trace = [-int(i == j) for i, j in product(range(4), repeat=2)]
    pairing = -sum(c*c for c in coeff)
    need(pairing == -2, "nonzero duality control")
    rows.append(line("trace", *trace, pairing))
    return rows


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q25B ")]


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
    need(rows == reference, "character, cochain or pairing")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"sector": 5, "primitive": 5, "invariant": 2, "trace": 2}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "Q25B invariant 0 1 -1 0", "Q25B invariant 1 0 0 1"
    yield "Q25B fail 0", "Q25B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    gauge_test()
    rows = all_sectors()+products()+['Q25B fail 0']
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
    print(f"PASS Q25.B | 27 sectors | 16 pairs | 64 triples | Serre pairing -2 | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
