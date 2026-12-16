"""U4C. Rational quartic arithmetic versus independent finite-field local Jacobians."""
from hashlib import sha256
from fractions import Fraction
from itertools import combinations, product, permutations
from functools import lru_cache
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U4C_Transfer"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


R = (53, 0, 200, 0, 98)
Z = (0, 1, 0, 0)
ONE = (1, 0, 0, 0)
B = (100, 0, 98, 0)
CASES = ((1, 0, 0), (1, 1, 0), (3, 1, 0), (1, 98, 53), (1, 98, -53), (1, 392, 53))


def line(name, *entries):
    return "U4C "+name+" "+" ".join(map(str, entries))


def plus(*vectors):
    return tuple(map(sum, zip(*vectors)))


def times(k, x):
    return tuple(k*y for y in x)


def mul(*vectors):
    result = ONE
    for x in vectors:
        a = [0]*7
        for i, y in enumerate(result):
            for j, w in enumerate(x):
                a[i+j] += y*w
        for i in range(6, 3, -1):
            t = Fraction(a[i], R[4])
            for j, c in enumerate(R):
                a[i-4+j] -= t*c
        result = tuple(a[:4])
    return result


def det(m):
    n = len(m)
    return sum((-1)**sum(p[i] > p[j] for i, j in combinations(range(n), 2))
               *prod(m[i][j] for i, j in enumerate(p)) for p in permutations(range(n)))


def columns(h):
    return list(zip(*(mul(h, (0,)*k+(1,)+(0,)*(3-k)) for k in range(4))))


@lru_cache(None)
def inverse(h):
    # Solve h*x=1 by Cramer's rule.
    m = columns(h)
    d = det(m)
    need(d != 0, "nonunit")
    result = tuple(Fraction(det([row[:i]+(e,)+row[i+1:] for row, e in zip(m, ONE)]), d)
                   for i in range(4))
    need(mul(h, result) == ONE, "inverse")
    return result


def trace(*xs):
    return Fraction(mul(*xs)[3], R[4])


def residue(x, p):
    return x.numerator*pow(x.denominator, -1, p) % p


def at(x, z, p):
    return sum(residue(v, p)*z**i for i, v in enumerate(x)) % p


def base_table():
    table = {}
    for off, neg in product(range(2), repeat=2):
        def form(a, b):
            return a[0]*b[off]+(-1)**neg*a[1]*b[1-off]
        x, w = (1, 2), (1, -2)
        a, b = form(x, (1, 0)), form(x, (0, 1))
        # The determinant of the degree -2 factor changes both signs.
        k = 2*(1-off)+(1-neg)
        sign = -1 if k == 0 else 1
        table[k] = (Fraction(-a, b), sign*form(x, w))
    need(len(table) == 4, "character basis")
    return tuple(zip(*(table[i] for i in range(4))))


XI, TEN = base_table()


def spinors(s, xi):
    return (ONE, Z, (0, 0, -s*xi, s))


@lru_cache(None)
def exact(c):
    s, u, v = CASES[c]
    h = plus(ONE, times(u, Z), times(v, inverse(Z)))
    need(trace(h, Z) == 0 and trace(Z, Z, Z) != 0, "lift condition")
    norm = det(columns(h))
    ih = inverse(h)
    if v == 0:
        need(98*norm == 98+200*u**2+53*u**4, "norm")
    results = {}
    for i, j in product(range(4), repeat=2):
        left, right = spinors(s, XI[i]), spinors(s, XI[j])
        need(all(trace(plus(Z, times(XI[i], ONE)), p) == 0 for p in left), "hyperplane")
        m = [[trace(a, b, ih) for b in right] for a in left]
        bad = [[trace(a, b, ih, ih, ih) for b in right] for a in left]
        inverse_test = Fraction(u, 98)-XI[i]*XI[j]*Fraction(v, 53)
        need(det(m) == s*s*inverse_test/(98**2*norm), "mixed determinant")
        if c == 1 and i == j == 0:
            need(det(m) == Fraction(1, 3371004), "marked determinant")
            need(det(bad) == Fraction(277, 706311333), "missing Jacobian")
        results[i, j] = (m, det(m), det(bad))
    terms = [s*trace(ih, B, *([Z]*i)) for i in range(3)]
    need(any(terms), "outer obstruction")
    if not v:
        v0 = (-2*u*(50*u*u+49), 2*(50*u*u+49), u*(53*u*u+100))
        need(all(a*98*norm == s*b for a, b in zip(terms, v0)), "outer moments")
    return h, results, terms


def records(p, c):
    s, _, _ = CASES[c]
    h, results, terms = exact(c)
    roots = [z for z in range(p) if not at(R, z, p)]
    need(len(roots) == 4, "nonsplit control")
    for z in roots:
        value, b = at(h, z, p), at(B, z, p)
        j = s*b*(392*z**3+400*z)*pow(value, -2, p) % p
        yield line("root", p, c, z, b, value, j, pow(j, -1, p))
    for (i, j), (m, d, bad) in results.items():
        rank = 3 if residue(d, p) else 2
        yield line("family", p, c, i, j, *(residue(x, p) for row in m for x in row),
                   rank, residue(d, p), residue(bad, p), rank if TEN[i ^ j] else 0)
    for delta in range(4):
        parts = []
        for term in terms:
            t = residue(term, p)
            by_index = {4*i+(i ^ delta): t*TEN[i]*TEN[i ^ delta] % p for i in range(4)}
            parts.extend((t, sum(1 << i for i, x in by_index.items() if x),
                         sum((i+1)*x for i, x in by_index.items()) % p))
        yield line("outer", p, c, delta, *parts)


def sectors():
    # Construct each ordered partner by flipping the four other signs.
    # Quarter-turn character -1 occurs for zero or four minus signs.
    # Half-turn character -1 occurs for equal weak signs.
    for delta, weak in ((1, 2), (2, 1), (3, 1)):
        def code(w):
            a = delta if w.count(-1) != 2 else 0
            return a ^ (weak if w[3] == w[4] else 0)
        groups = [[] for _ in range(4)]
        for w in product((-1, 1), repeat=5):
            if prod(w) != 1:
                continue
            for j in range(5):
                opposite = tuple(x if j == k else -x for k, x in enumerate(w))
                i, n = code(w), code(opposite)
                key = (delta if w[j] > 0 else 0) ^ (weak if j >= 3 else 0)
                need(i ^ n ^ key == delta, "compensation")
                groups[key].append(4*i+n)
        for k, pairs in enumerate(groups):
            need(len(pairs) == (24 if k in (0, delta) else 16), "weight count")
            yield line("spin", delta, k, len(pairs)//8, len(pairs),
                       sum(1 << v for v in set(pairs)), TEN[k ^ delta])


def geometry():
    # Work in homogeneous squared coordinates. Faces of size 0 or 1
    # cannot be singular when all coefficients are nonzero.
    c = (5, 2, 4, 7, 4, 1, 2, 2)
    c += c[::-1]
    need(all(c) and sum(c) == 54 and sum(v*(-1)**i.bit_count()
         for i, v in enumerate(c)) == 6, "fixed loci")
    dims = [0]*5
    for pattern in product((-1, 0, 1), repeat=4):
        k = pattern.count(-1)
        dims[k] += 1
        d = [v for q, v in zip(product((0, 1), repeat=4), c)
             if all(t < 0 or t == i for t, i in zip(pattern, q))]
        if k == 2:
            need(d[0]*d[3]-d[1]*d[2] in {27, 6, -3, -6, 9}, "two active")
        if k == 3:
            a, g = d[0]*d[6]-d[2]*d[4], d[1]*d[7]-d[3]*d[5]
            b = d[0]*d[7]+d[1]*d[6]-d[2]*d[5]-d[3]*d[4]
            need(b*b-4*a*g in {252, -72}, "three active")
    need(dims == [16, 32, 24, 8, 1], "strata")
    # Binary determinant in x,y has bidegree (2,2) in z,w.
    D = [[0]*3 for _ in range(3)]
    for i, j in product(range(4), repeat=2):
        D[i//2+j//2][i%2+j%2] += c[i]*c[12+j]-c[4+i]*c[8+j]
    disc = [sum(D[i][1]*D[n-i][1]-4*D[i][0]*D[n-i][2] for i in range(3)
                if 0 <= n-i < 3) for n in range(5)]
    need(disc == [-72, -648, -747, -648, -72], "four active")
    need(72**2-4*8*67 == 3040 and all(8*t*t+72*t+67 for t in (-2, 2)), "quartic")
    # Restrict to x=2, w=-2 before the affine diagonal y=z.
    a = [sum(c[8*i+2*j+k]*4**(i+k) for i, k in product(range(2), repeat=2))
         for j in range(4)]
    need(a == [53, 100, 100, 98], "marked fibre")
    need(200**2-4*98*53 and 53*98-100**2, "simple roots and branch points")


def bundles():
    def dims(k):
        return None if -1 in k else (sum(i <= -2 for i in k), prod(abs(i+1) for i in k))

    def on_x(k, expected, label):
        need(dims(k) == expected and dims(tuple(q-2 for q in k)) is None, label)

    n, m = (0, 0, 1, -1), (-1, 0, 1, 0)
    d, c = (1, 1, -2, 0), (0, -1, 0, 1)
    need(plus(n, m, d, c) == (0,)*4, "determinant")
    for k in (n, m, c, plus(n, c), plus(m, c), plus(m, times(-1, c)),
              plus(d, times(-1, c)), plus(n, times(-1, m))):
        on_x(k, None, "acyclicity")
    for k in (d, plus(d, c), plus(n, times(-1, c))):
        on_x(k, (1, 4), "regular")
    for i, k in enumerate((n, m)):
        on_x(plus(d, times(-1, k)), (1, 16-4*i), "restriction source")
    for a in (0, 1, -1):
        k = plus(m, times(a, c))[1:3]
        need(dims(k) == {0:(0, 2), 1:None, -1:(0, 4)}[a]
             and dims(tuple(q-2 for q in k)) is None, "restricted section count")
    # Unit wall, ordinary displacement and loop-shifted displacement.
    dot = lambda x, y: sum(a*b for a, b in zip(x, y))
    k = (n, m, d, c)
    need([dot(j, (-1, 1, 0, 1)) for j in k] == [-1, 1, 0, 0], "wall")
    for scale in range(2):
        h = plus((-9, 12, 0, 22), times(scale, (-4, 4, -4, -4)))
        v = [dot(j, h) for j in k]
        need(v == [[-22, 9, 3, 10], [-22, 9, 11, 2]][scale], "degrees")
        for mask in range(1, 15, 2):
            need(sum(x for j, x in enumerate(v) if mask & (1 << j)) < 0, "subset")
    need((sum(v[:2])+12-1+2, v[2]-12+1, v[3]-2) == (0, 0, 0), "moment signs")


def controls():
    need(trace(Z, B) == 1, "lift excludes B")
    # The omitted Jacobian uses h^3 in the inverse-pairing test.
    f = plus(Z, times(2, ONE))
    coeffs = [trace(f, f, *([Z]*i))*m*98 for i, m in enumerate((1, 3, 3, 1))]
    need(coeffs == [0, 3, 12, Fraction(96, 49)], "wrong-rank polynomial")
    need(196**2-4*32*49 == 28**2*41, "real controls")
    for i in range(4):
        for j in range(4):
            for c in range(len(CASES)):
                h, outputs, terms = exact(c)
                a, d, bad = outputs[i, j]
                if not d:
                    need(any(det([[a[k][m] for m in js] for k in ks])
                             for ks in combinations(range(3), 2)
                             for js in combinations(range(3), 2)), "rank two")
                # The perturbed weight is equivalent to replacing h with h^3.
                s = CASES[c][0]
                value = trace(h, h, h, plus(Z, times(XI[i], ONE)), plus(Z, times(XI[j], ONE)))
                need(bad == s*s*value/(98**2*det(columns(h))**3), "bad cofactor")
    need(4+2*16*Fraction(1, 2)+10 == 8+8*2+6 == 30, "trace indices")


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U4C ")]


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
    need(rows == reference, "trace or character")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"root": 5, "family": 6, "outer": 5, "spin": 4}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U4C fail 0", "U4C fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    geometry()
    bundles()
    controls()
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    rows = [r for p in (139, 181) for c in range(len(CASES)) for r in records(p, c)]
    rows.extend(sectors())
    rows.append('U4C fail 0')
    need(len(rows) == 301, 'coverage')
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
    print(f"PASS U4C | 301 records | 96 exact mixed matrices | 240 ordered channels | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
