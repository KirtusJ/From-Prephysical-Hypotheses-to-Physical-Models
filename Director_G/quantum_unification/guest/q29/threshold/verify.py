"""Q29.B. Independent cohomology, Casimirs, matter thresholds and degrees."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod, log, pi
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q29B_Threshold"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def row(tag, *entries):
    return "Q29B "+tag+" "+" ".join(map(str, entries))


def sym_power(n, tr, det):
    # Character at degree n of Sym^n(C^2).
    a, b = 1, tr
    for _ in range(n):
        a, b = b, tr*b-det*a
    return a


def chars(k, twist):
    if -1 in k:
        return [0]*4
    need(sum(j < 0 for j in k) == 1, "ambient degree")
    out = []
    for tr, det in ((2, 1), (0, -1), (0, -1), (0, 1)):
        p = prod(sym_power(j, tr, det) if j >= 0 else det*sym_power(-j-2, tr, det)
                 for j in k)
        out.append(p*(det if twist else 1))
    return out


def spectrum():
    lines = ((-2, 1, 1), (0, 1, -1), (2, -2, 0))
    for dual in (0, 1):
        total = 0
        for i, line in enumerate(lines):
            k = tuple(-d if dual else d for d in line)
            values = chars(k, i != 0)
            inv, rest = divmod(sum(values), 4)
            need(not rest and inv >= 0, "character projection")
            total += inv
            yield row("line", dual, i+1, *values, inv)
        need(total == 2-dual, "charged spectrum")


def quadratic(a, lam):
    # x = A^-1(lambda), x highest weight in simple root coordinates.
    n = len(a)
    mat = [list(map(F, r+[w])) for r, w in zip(a, lam)]
    for j in range(n):
        pivot = mat[j][j]
        mat[j] = [v/pivot for v in mat[j]]
        for i in range(n):
            if i != j:
                mat[i] = [x-mat[i][j]*y for x, y in zip(mat[i], mat[j])]
    return sum((lam[i]+2)*mat[i][-1] for i in range(n))/2


def casimirs():
    # Long roots squared 2. D5 chain 0,1,2,3 plus 4 at 2.
    # E6 chain 0,...,4 plus 5 at 2.
    for n in (5, 6):
        a = [[2*int(i == j) for j in range(n)] for i in range(n)]
        for u, v in [(i, i+1) for i in range(n-2)]+[(2, n-1)]:
            a[u][v] = a[v][u] = -1
        reps = [(0, 10), (4, 16), (1, 45)] if n == 5 else [(0, 27), (5, 78)]
        for pos, dim in reps:
            weight = [int(i == pos) for i in range(n)]
            t = dim*quadratic(a, weight)/reps[-1][1]
            need(t.denominator == 1, "integral index")
            yield dim, int(t)


def running():
    data = list(casimirs())
    for i, (dim, t) in enumerate(data):
        yield row("rep", i, dim, 8*t, 24*t if i >= 3 else 0, t)
    v, s, g, h, a = (r[1] for r in data)
    need((v, s, g, h, a) == (1, 2, 8, 3, 12), "indices")
    for n in range(3, -1, -1):
        w = 3*s+n*v
        yield row("spin", n, w, 3*g-w, g-w)
    for n in (1, 0):
        w = (2*n+1)*h
        yield row("hidden", n, w, 3*a-w, a-w)


def grades():
    atoms = ((0, 2), (2, 1), (2, 3), (4, 0), (4, 2))
    found = []
    for length in range(1, 10):  # Minimum constituent degree 2 in degree 18.
        for terms in combinations_with_replacement(atoms, length):
            if tuple(map(sum, zip(*terms))) == (12, 6):
                found.append(tuple(terms.count(v) for v in atoms))
    need(min(map(sum, found)) == 3, "no elementary composite tadpole")
    # Individual flavour weights after differentiating by any S_i S_j Q_a.
    for i, j in combinations_with_replacement(range(3), 2):
        for a in range(3):
            spin = [4-(k == i)-(k == j) for k in range(3)]
            vec = [2-(k == a) for k in range(3)]
            need(min(spin) >= 2 and min(vec) == 1 and sum(spin+vec) == 15,
                 "flavour support")
    for i, f in enumerate(sorted(found)):
        yield row("grade", i+1, *f, sum(f))


def clifford():
    # Gamma_i = C gamma_i on even Fock states, C product of the five real gammas.
    # Entries are exact fourth roots of unity represented by exponents mod four.
    states = [m for m in range(32) if m.bit_count() % 2 == 0]

    def action(i, m):
        j, imag = divmod(i, 2)
        sign = ((m & ((1 << j)-1)).bit_count() + imag*((m >> j) & 1)) % 2
        return m ^ (1 << j), 2*sign+imag

    def component(i, m):
        t = 0
        for j in (i, 8, 6, 4, 2, 0):
            m, p = action(j, m)
            t += p
        return m, t % 4

    mats = [{m: component(i, m) for m in states} for i in range(10)]
    for a in mats:
        need({k for k, p in a.values()} == set(states), "unitarity")
        for m, (k, p) in a.items():
            need(a[k] == (m, p), "symmetric bilinear")
        for b in mats:
            trace = [0]*4
            for m in states:
                k, p = a[m]
                l, q = b[m]
                if k == l:
                    trace[(q-p) % 4] += 1
                u, s = b[k]
                v, t = a[l]
                need(u == v and (p-s-q+t) % 4 == 2*int(a is not b), "Clifford")
            need(trace[0]-trace[2] == 16*int(a is b) and trace[1] == trace[3], "trace")
    return len(mats), len(states)


def threshold_checks():
    gamma_count, dim_s = clifford()
    v, s, adj, h, e = list(casimirs())
    for g, species, two in ((adj, (v, s), -51), (e, (h,), -336)):
        traced = sum(3*F(t*t*g[0], d) for d, t in species)
        total = sum(3*t for d, t in species)
        need(-6*g[1]**2+2*g[1]*total+4*traced == two, "two loops")
    cv, cs = (F(adj[0]*t, d) for d, t in (v, s))
    gauge = 2*(2*cs+cv)
    need(gauge == F(63, 2) and gauge*dim_s*gamma_count/(2*adj[0]) == 56, "Yukawa")
    need((gauge-15)/(2*gamma_count+3*dim_s//2) == F(3, 8), "fixed ray")
    b9, b9_low, b7 = 3*7-3*2-2, 3*7-2, 3*5
    need((b9, b9_low, b7) == (13, 19, 15), "orthogonal thresholds")
    # Field degrees from (v1)^(-2), (det(Y v1))^2 and 1/det(M_perp).
    need(b9-15+(b9_low-b9)+(b7-b9_low) == 0, "homogeneity")
    need(12-3*3 == 3 and 27-3*3 == 18, "residual index and scale")
    # Every ordered Hom between the three hidden lines has degree at most one in cohomology.
    k = ((-2, 1, 1), (0, 1, -1), (2, -2, 0))
    for u in k:
        for w in k:
            j = [a-b for a, b in zip(u, w)]
            need(-1 in j or sum(i <= -2 for i in j) <= 1, "obstruction space")


def compactification():
    # Global rational bounds under 36 epsilon <= a^2, then an illustration.
    from decimal import Decimal as D, localcontext
    lower, upper = F(3, 4), F(9, 8)
    need((2*lower+1)**2 < 9*F(3, 4) and (3-2*upper)**2 < F(3, 4),
         "Kahler bounds")
    amin = 4*lower**3*36
    need(amin == F(243, 4) and amin > 5*upper-lower > 5*lower-upper > 0, "kinetic signs")
    need(8+8*2+6 == 12+6*3 == 30, "embedding index")
    with localcontext() as ctx:
        ctx.prec = 48
        a, eps = D(3), D("0.01")
        d = (-15, -12, -28, 0)
        r = [(a*a+eps*x/4).sqrt() for x in d]
        t = [sum(r)/2-x for x in r]
        A = sum(prod(t[:j]+t[j+1:]) for j in range(4))/eps
        B = 3*t[1]+2*t[2]-t[0]
        inv = (A+B, A-B)
        residual = inv[0]-D(15)*inv[1]/27
        need(residual > 0 and abs(9*residual-4*A-14*B) < D("1e-40"), "scale order")
        for b, x in zip((15, 27), inv):
            log_scale = -2*pi*float(x)/(b*log(10))
            print(f"a=3 eps=.01 b={b} | inverse alpha={x:.6f} | log10(Lambda/M)={log_scale:.6f}")


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q29B ")]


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
    need(rows == reference, "matter, representation or degree")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"line": 4, "rep": 3, "spin": 3, "hidden": 3, "grade": 3}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "Q29B fail 0", "Q29B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    rows = [*spectrum(), *running(), *grades(), 'Q29B fail 0']
    need(len(rows) == 32, "coverage")
    threshold_checks()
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
    compactification()
    print(f"PASS Q29.B | {len(rows)} records | {len(rows)-18} grades | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
