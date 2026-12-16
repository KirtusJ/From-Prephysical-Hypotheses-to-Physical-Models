"""Q27.B. Equivariant filtration, extension arrows and E6 gauge traces. Standard library."""
from hashlib import sha256
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q27B_Matter"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


L = ((0, 0, 0), (-2, 1, 1), (0, 1, -1), (2, -2, 0))
TWIST = (1, 1, -1, -1)
GROUP = ((2, 1), (0, -1), (0, -1), (0, 1))
CHARS = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))


def line(tag, *entries):
    return "Q27B "+tag+" "+" ".join(map(str, entries))


def factor(d, tr, det):
    a, b = 0, 1
    for _ in range(d if d >= 0 else -d-2):
        a, b = b, tr*b-det*a
    return b*(det if d < 0 else 1)


def representation(i, j):
    k = tuple(x-y for x, y in zip(L[i], L[j]))
    q = -1 if -1 in k else sum(x < 0 for x in k)
    twist = TWIST[i]*TWIST[j]
    traces = [prod(factor(d, a, b) for d in k)*(1 if b == 1 else twist)
              if q >= 0 else 0 for a, b in GROUP]
    mult = [sum(x*y for x, y in zip(traces, c))//4 for c in CHARS]
    need(all(sum(mult[i]*CHARS[i][g] for i in range(4)) == tr
             for g, tr in enumerate(traces)), "finite character transform")
    return k, int(twist < 0), q, traces, mult


def graded():
    rows = []
    for i, j in product(range(4), repeat=2):
        if i == j == 0:
            continue
        k, t, q, traces, mult = representation(i, j)
        need(q <= 1 and min(mult) >= 0, "cohomological support")
        need((q == 0) == (i == j), "endomorphism filtration")
        # Cross-check against the index on X computed from the Koszul resolution.
        index = prod(1+x for x in k)+prod(x-1 for x in k)
        _, _, r, _, rev = representation(j, i)
        for x, y in zip(mult, rev):
            need(4*((x if q == 0 else -x)-(y if r == 0 else -y)) == index, "cover index")
        rows.append(line("graded", i, j, *k, t, q, *traces, *mult))
    # Intersection convention for three distinct factors of the tetraquadric.
    c3 = 2*sum(prod(L[i+1][p[i]] for i in range(3)) for p in permutations(range(3)))
    need(c3 == -8, "Chern number")
    return rows


def first_degree(entries):
    values = [representation(i, j) for i, j in entries]
    return [sum(v[c] for _, _, q, _, v in values if q == 1) for c in range(4)]


def interpolate(fn, degree):
    # Degree-bounded interpolation from independent affine evaluations.
    values = list(range(-degree//2, -degree//2+degree+1))
    result = [Fraction(0)]*(degree+1)
    for v in values:
        polynomial = [Fraction(fn(v))]
        for w in values:
            if w == v:
                continue
            polynomial = [(x-w*y)/(v-w) for x, y in zip([0]+polynomial, polynomial+[0])]
        result = [x+y for x, y in zip(result, polynomial)]
    need(all(x.denominator == 1 for x in result), "integer polynomial")
    return list(map(int, result))


def arrows():
    def g(x):
        return 1+x*x

    def b(x, e, r):
        # e and r select e_0/e_1 and x_4/y_4 by substitution.
        a, c = 1-e, e
        t, u = 1-r, r
        return g(x)*(a*u-c*t)+2*(1-x*x)*(a*u+c*t)+3*x*(a*t-c*u)

    alpha = interpolate(g, 2)
    beta = [v for e, r in product(range(2), repeat=2)
            for v in interpolate(lambda x: b(x, e, r), 2)]
    rows = [line("arrows", *alpha, *beta)]
    for e, s in product(range(2), repeat=2):
        cup = interpolate(lambda x: g(x)*b(x, e, 1-s), 4)
        edge = [n*(1 if s else -1) for n in cup]
        flip = interpolate(lambda x: g(x)*b(x, 1-e, s), 4)
        need(cup == [-v for v in reversed(flip)], "swap")
        need(all(not n or (idx+s+e) % 2 == 0 for idx, n in enumerate(edge)), "sign")
        rows.append(line("edge", e, s, *cup, *edge))
    return rows, alpha, beta


def filtered(alpha, beta):
    rows = []
    for a, b in product(range(3), repeat=2):
        cols = []
        for x, y, z in ((1, -1, 0), (0, 1, -1)):
            cols.append([a*(x-y)*v for v in alpha]+[b*(y-z)*v for v in beta])
        gram = [sum(u*v for u, v in zip(cols[i], cols[j]))
                for i, j in ((0, 0), (0, 1), (1, 1))]
        # Each connected component in the nonzero arrow graph supports
        # one scalar endomorphism. Euler characteristics then determine H^1.
        rank = sum(v != 0 for v in (a, b))
        det = gram[0]*gram[2]-gram[1]**2
        need(det == 684*a*a*b*b and (det > 0) == (rank == 2), "diagonal action")
        families = first_degree([(i, 0) for i in (1, 2, 3)])
        antifamilies = first_degree([(0, j) for j in (1, 2, 3)])
        moduli = first_degree(list(product(range(1, 4), repeat=2)))
        moduli[0] -= rank
        need(families == [2, 2, 2, 1] and antifamilies == [1, 1, 1, 0], "matter")
        need(moduli == [11-rank, 11, 11, 9], "singlets")
        rows.append(line("filtered", a, b, *gram, rank, 2-rank,
                         *families, *antifamilies, *moduli))
    return rows


def anomaly():
    # Direct Spin(10) weights at twice ordinary Cartan coordinates, then U(1).
    spin = [w+(1,) for w in product((-1, 1), repeat=5) if prod(w) == 1]
    vector = [w+(-2,) for w in product((-2, 0, 2), repeat=5) if sum(map(abs, w)) == 2]
    one = [(0, 0, 0, 0, 0, 4)]
    rows = [line("roots", 78-6, 8-2, *([27]*6))]
    for tag, omit in [(k, 0) for k in range(6)]+[(0, q) for q in (1, -2, 4)]:
        blocks = [[w for w in block if w[-1] != omit] for block in (spin, vector, one)]
        sign = (-1)**tag
        weights = [w for block in blocks for w in block]
        lin = [sign*sum(w[i] for w in weights) for i in range(6)]
        cubic = [sign*sum(w[i]*w[j]*w[k] for w in weights)
                 for i, j, k in combinations_with_replacement(range(6), 3)]
        need(any(cubic) == bool(omit) == any(lin), "anomaly and controls")
        rows.append(line("moments", tag, omit, len(weights), *map(len, blocks), *lin, *cubic))
    # Reflection through (1/2,...,1/2) on (x_1,...,x_5,t,t,t).
    # Require the cubic A t^3 + B t sum x_i^2 to remain zero when t=0.
    test = []
    for x in ((1, 0, 0, 0, 0), (1, 1, 1, 1, 1)):
        y = [4*q-sum(x) for q in x]
        test.append((sum(x)**2, sum(q*q for q in y)))
    (a, b), (c, d) = test
    need(a*d-b*c == -320, "no invariant cubic")
    return rows


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q27B ")]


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
    need(rows == reference, "extension, character or weight moments")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"graded": 4, "arrows": 2, "edge": 4, "filtered": 4,
                 "roots": 2, "moments": 4}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "Q27B fail 0", "Q27B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    edges, alpha, beta = arrows()
    rows = graded()+edges+filtered(alpha, beta)+anomaly()+['Q27B fail 0']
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
    print(f"PASS Q27.B | 15 graded sectors | 9 rank controls | 240 roots | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
