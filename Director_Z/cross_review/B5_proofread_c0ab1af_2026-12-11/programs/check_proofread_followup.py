"""Follow-up to runs/run1, where P2b FAILED through a defect of the program (see runs/run1/DIAGNOSIS.txt).

Usage: python3 check_proofread_followup.py <new result.json>   (refuses to overwrite)

Exact arithmetic: potentials V(y) = pi*k_y/12 with integer k_y, so every phase is a power of
zeta = exp(i pi/12), a primitive 24th root of unity. Elements of Z[zeta] are integer polynomials
reduced modulo the 24th cyclotomic polynomial x^8 - x^4 + 1; equality there is equality of numbers.
Control first: the reduction sends zeta^12 to -1 and zeta^24 to 1, and 1 + zeta^8 + zeta^16 to 0.

Predicates, fixed before the run (t=5, same 41 potentials as run1, seed 20261211):
P2b'  For three registers (the W5 register, the empty register, and a 2-bit register with writes
      [a=-1] after tick 2 and [x>0] after tick 3), for every end site x and every potential:
      2^t P(x) - (number of histories to x) = sum over unordered same-class pairs at x of
      sigma sigma' (zeta^{k.d} + zeta^{-k.d}),  d = n_h - n_h'.
      Denominator reported: registers x potentials x sites.
P2b'' At t=5 the empty register has unordered same-class pairs with d = 0 (count reported), so the
      constant term is present and "1" must be counted once among the independent functions.
P2c'  The pair sums C_x(d) of the third register are not all zero and its position law differs from
      binomial at some potential (the identity is tested on a failing register as well as a passing one).
"""
import sys, os, json, random
from itertools import product, combinations
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
N = 24
def red(p):
    p = list(p) + [0] * (N - len(p)) if len(p) < N else list(p)
    # reduce exponents mod 24 first
    q = [0] * N
    for i, c in enumerate(p): q[i % N] += c
    # x^8 = x^4 - 1
    for i in range(N - 1, 7, -1):
        c = q[i]
        if c: q[i] = 0; q[i - 4] += c; q[i - 8] -= c
    return tuple(q[:8])
def mono(e, c=1):
    p = [0] * N; p[e % N] = c; return p
def add(a, b): return [x + y for x, y in zip(a, b)]
def mul(a, b):
    r = [0] * N
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[(i + j) % N] += x * y
    return r
def conj(a):
    r = [0] * N
    for i, x in enumerate(a): r[(-i) % N] += x
    return r
zero = tuple([0] * 8)
control = red(add(mono(12), mono(0))) == zero and red(mono(24)) == red(mono(0)) and red(add(add(mono(0), mono(8)), mono(16))) == zero

t = 5
H = list(product((1, -1), repeat=t))
def xs(h):
    x = [0]
    for a in h: x.append(x[-1] + a)
    return x
def sigma(h):
    a = (1,) + h
    return (-1) ** sum(1 for s in range(1, t + 1) if a[s - 1] == -1 and a[s] == -1)
def visits(h):
    x = xs(h); n = {}
    for s in range(t): n[x[s]] = n.get(x[s], 0) + 1
    return n
regs = {
 "w5": lambda h: (int(h[0] == -1), int(h[1] == -1), int(h[2] == -1 and xs(h)[3] != -1)),
 "empty": lambda h: (),
 "third": lambda h: (int(h[1] == -1), int(xs(h)[3] > 0)),
}
random.seed(20261211)
sites = list(range(-4, 5))
pots = [{y: 0 for y in sites}] + [{y: random.randrange(0, 24) for y in sites} for _ in range(40)]
R = {}; ok = True; denom = 0; d0 = 0; third_nonbinomial = False; third_C_nonzero = False
for name, tagf in regs.items():
    cl = {}
    for h in H: cl.setdefault((xs(h)[t], h[-1], tagf(h)), []).append(h)
    Cx = {}
    for (x, a, c), m in cl.items():
        for h, g in combinations(m, 2):
            va, vb = visits(h), visits(g)
            d = tuple(sorted((y, va.get(y, 0) - vb.get(y, 0)) for y in set(va) | set(vb) if va.get(y, 0) != vb.get(y, 0)))
            dn = tuple((y, -v) for y, v in d)
            if name == "empty" and d == (): d0 += 1
            Cx[(x, min(d, dn))] = Cx.get((x, min(d, dn)), 0) + sigma(h) * sigma(g)
    if name == "third": third_C_nonzero = any(v != 0 for v in Cx.values())
    for V in pots:
        lhs = {}; rhs = {}; cnt = {}
        for (x, a, c), m in cl.items():
            amp = [0] * N
            for h in m:
                e = sum(V[y] * n for y, n in visits(h).items())
                amp = add(amp, mono(-e, sigma(h)))
            lhs[x] = add(lhs.get(x, [0] * N), mul(amp, conj(amp)))
            cnt[x] = cnt.get(x, 0) + len(m)
            for h, g in combinations(m, 2):
                va, vb = visits(h), visits(g)
                e = sum(V[y] * (va.get(y, 0) - vb.get(y, 0)) for y in set(va) | set(vb))
                rhs[x] = add(rhs.get(x, [0] * N), add(mono(e, sigma(h) * sigma(g)), mono(-e, sigma(h) * sigma(g))))
        for x in cnt:
            denom += 1
            diff = add(add(lhs[x], mono(0, -cnt[x])), [-v for v in rhs.get(x, [0] * N)])
            if red(diff) != zero: ok = False
            if name == "third" and red(add(lhs[x], mono(0, -cnt[x]))) != zero: third_nonbinomial = True
R["control"] = {"result": "PASS" if control else "FAIL"}
R["P2b'"] = {"result": "PASS" if ok and control else "FAIL", "value": {"registers x potentials x sites": denom}}
R["P2b''"] = {"result": "PASS" if d0 > 0 else "FAIL", "value": {"pairs with d=0, empty register": d0}}
R["P2c'"] = {"result": "PASS" if third_C_nonzero and third_nonbinomial else "FAIL", "value": {"C nonzero": third_C_nonzero, "law differs from binomial at some potential": third_nonbinomial}}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
for k in sorted(R): print(k, R[k])
