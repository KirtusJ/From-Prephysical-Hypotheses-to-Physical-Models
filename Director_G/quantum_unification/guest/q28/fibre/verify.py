"""Q28.B. Independent determinant, elementary modifications and incidence checks."""
from hashlib import sha256
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q28B_Fibre"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


V = ((-3, -1, 2, 2), (1, 1, 0, -2), (1, -1, -1, 1), (1, 1, -1, -1))
U = ((0, -2, 1, 1), (0, 0, 1, -1), (0, 2, -2, 0))
G = (1, 0, 1)


def row(tag, *entries):
    return "Q28B "+tag+" "+" ".join(map(str, entries))


def times(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i+j] += x*y
    return tuple(out)


def trim(f):
    while f and not f[-1]:
        f.pop()
    return f


def gcd_degree(f, g):
    a, b = list(map(Fraction, f)), list(map(Fraction, g))
    while b:
        while len(a) >= len(b):
            scale = a[-1]/b[-1]
            for i in range(1, len(b)+1):
                a[-i] -= b[-i]*scale
            trim(a)
        a, b = b, a
    return len(a)-1


def derivative(f):
    return tuple(i*x for i, x in enumerate(f) if i)


def evaluate(f, t, p):
    return sum(x*pow(t, i, p) for i, x in enumerate(f)) % p


def projective():
    # Independent expansion on x=1. Leading coefficient also checks infinity.
    for p in (11, 13, 17, 47):
        for k in (3, 4):
            delta = (3, 0, k*k-10, 0, 3)
            sextic = times(G, delta)
            need(sextic[-1] % p != 0, "infinite root")
            need(gcd_degree(sextic, derivative(sextic)) == (0 if k == 3 else 4), "gcd")
            if k == 4:
                need(sextic == times((3,), times(G, times(G, G))), "collision")
            g0 = {t for t in range(p) if not evaluate(G, t, p)}
            d0 = {t for t in range(p) if not evaluate(delta, t, p)}
            roots = g0 | d0
            repeated = {t for t in roots if not evaluate(derivative(sextic), t, p)}
            need(repeated == (set() if k == 3 else roots), "multiplicity")
            for subset in (g0, d0):
                for t in subset:
                    orbit = {t, p-t, pow(t, -1, p), pow(-t, -1, p)}
                    need(orbit == subset, "base action")
            for t in sorted(roots):
                # k*t is nonzero, so the projectivized kernel is empty or a point.
                need(k*t % p != 0, "rank zero")
                yield row("root", p, k, t, evaluate(G, t, p), evaluate(delta, t, p),
                          evaluate(derivative(sextic), t, p), int(t in d0))
            yield row("counts", p, k, p+1-len(roots), len(g0), len(d0),
                      len(g0 & d0), len(repeated), len(d0))


def intersection(a, b, c):
    return 2*sum(a[i]*b[j]*c[h] for i, j, h in permutations(range(4), 3))


def pairing(lines):
    need(all(sum(c) == 0 for c in zip(*lines)), "c1")
    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    return tuple(sum(intersection(a, b, e) for a, b in combinations(lines, 2))
                 for e in basis)


def numerical_shapes():
    need(pairing(U) == (16, 0, 4, 12) and intersection(*U) == -8, "hidden Chern data")
    need(pairing(V) == (8, 24, 20, 12), "visible Chern data")
    # Each residual pair carries m*J3. Enumerate only necessary conditions.
    out = []
    for count in (1, 2, 3):
        q = 2+2*count
        for ms in combinations_with_replacement(range(1, 4), count):
            h = 6-2*sum(ms)
            for square in range(0, 2*h+1, 4):
                pair = (h+2, 2, h)
                total = tuple(2*(a+b*sum(ms)) for a, b in zip(pair, (2, 0, 2)))
                need(total == (16, 4, 12), "relative c2")
                out.append((q, -2*square, h, ms))
    need({c for q, c, h, ms in out} == {0, -8, -16}, "relative c3")
    need([(q, h, ms) for q, c, h, ms in out if c == -8] ==
         [(4, 4, (1,)), (4, 2, (2,)), (6, 2, (1, 1))], "degree budgets")
    return len(out)


def tree_flow(columns, edges):
    # Cutting the edge makes its flux the sum on its source component.
    flux = []
    residual = list(columns)
    for source, sink in edges:
        side = {source}
        while True:
            before = len(side)
            for edge in edges:
                if edge != (source, sink) and side.intersection(edge):
                    side.update(edge)
            if len(side) == before:
                break
        need(sink not in side, "cycle")
        f = sum(columns[j] for j in side)
        flux.append(f)
        residual[source] -= f
        residual[sink] += f
    need(min(flux) > 0 and not any(residual), "flow")
    return flux


def degrees():
    for corrected in (0, 1):
        def project(lines):
            point = [x+corrected*(c-12) for x, c in zip((-15, -12, -28, 0), pairing(lines))]
            return [sum(a*b for a, b in zip(line, point)) for line in lines]
        v, u = project(V), project(U)
        yield row("degree", corrected, *v, *u,
                  *tree_flow(v, [(0, 1), (2, 1), (3, 2)]),
                  *tree_flow(u, [(2, 0), (0, 1)]))


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q28B ")]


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
    need(rows == reference, "connecting map or degree projection")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"root": 5, "counts": 4, "degree": 3}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "Q28B fail 0", "Q28B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    shapes = numerical_shapes()
    rows = [*projective(), *degrees(), 'Q28B fail 0']
    need(len(rows) == 27, 'coverage')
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
    print(f"PASS Q28.B | 184 projective points | {shapes} numerical possibilities | 2 degree vectors | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
