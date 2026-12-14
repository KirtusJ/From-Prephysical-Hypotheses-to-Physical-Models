"""Exact brute-force check of "The argument for every k" (Z6-05), k = 1..3, every E, every sharp start.
Builds the walks step by step from the phase rule of ARGUMENT.md (not from the closed formula), integers only.
Predicates (fixed before the first run):
 P1 amplitude: for every walk (x, y, z_E, x'), the product of gains equals the closed formula of the text.
 P2 walk fixed: distinct (x, y, z_E, x') give distinct paths (count of walks = 2^(3+|E|)).
 P3 u>=1: every reachable end vertex has exactly one walk (checked separately for u = 1 and u >= 2).
 P4 u>=1: reachable set equals the F6 set; square law == count law == uniform on it.
 P5 F2 (u>=1): for every copies reading (R1..Rk) of positive square weight, P(S=0 | R) = 1/2 exactly;
    also given (R, A).
 P6 u=0: square: P(S xor R1..Rk = s_S) = 1; count uniform on all 2^(k+2).
 P7 F5': extra copy R_{k+1}, start bit 0 and 1: TV of square law of (S,R1..Rk) = 0 if E proper, = 1/2 if E full.
Result file opened with mode 'x'.
"""
from fractions import Fraction as F
from itertools import product, combinations
import sys

def walks(k, E, s, extra=0):
    # bits: S, R1..Rk(+extra copies), A ; s = tuple start bits
    ncop = k + extra
    out = []
    Es = sorted(E)
    for x, y, x2, *zs in product((0,1), repeat=3+len(Es)):
        b = list(s); g = 1
        # phase 0: H_S
        if b[0] == 1 and x == 1: g = -g
        b[0] = x
        # phase 1: H_A then CNOT S->Ri, all copies incl. extra
        if b[-1] == 1 and y == 1: g = -g
        b[-1] = y
        for i in range(1, ncop+1): b[i] ^= b[0]
        for i, z in zip(Es, zs):
            if b[i] == 1 and z == 1: g = -g
            b[i] = z
        if b[0] == 1 and x2 == 1: g = -g
        b[0] = x2
        out.append(((x, y, tuple(zs), x2), tuple(b), g))
    return out

fails = []; log = []
def chk(name, cond, info):
    if not cond: fails.append((name, info))

cnt = {k: 0 for k in range(1, 8)}
for k in (1, 2, 3):
    for r in range(k+1):
        for E in combinations(range(1, k+1), r):
            u = k - len(E)
            for s in product((0,1), repeat=k+2):
                W = walks(k, E, s)
                cnt[k] += 1
                sS, a = s[0], s[-1]
                for (x, y, zs, x2), end, g in W:
                    f = (x*sS + y*a + sum(z*(s[i]^x) for i, z in zip(sorted(E), zs)) + x*x2) % 2
                    chk("P1", g == (-1)**f, (k, E, s))
                chk("P2", len(set(w[0] for w in W)) == 2**(3+len(E)), (k, E, s))
                amp = {}; num = {}
                for _, end, g in W:
                    amp[end] = amp.get(end, 0) + g; num[end] = num.get(end, 0) + 1
                T = 2**(3+len(E))
                sq = {e: F(v*v, T) for e, v in amp.items() if v != 0}
                ct = {e: F(n, T) for e, n in num.items()}
                if u >= 1:
                    chk("P3u1" if u == 1 else "P3u>=2", all(n == 1 for n in num.values()), (k, E, s))
                    unt = [j for j in range(1, k+1) if j not in E]
                    F6 = {b for b in product((0,1), repeat=k+2)
                          if all(b[i]^b[j] == s[i]^s[j] for i in unt for j in unt)}
                    chk("P4", set(sq) == F6 == set(ct) and sq == ct and len(set(sq.values())) == 1, (k, E, s))
                    for keyf, nm in ((lambda e: e[1:k+1], "P5"), (lambda e: e[1:], "P5A")):
                        tot = {}; z0 = {}
                        for e, p in sq.items():
                            kk = keyf(e); tot[kk] = tot.get(kk, 0) + p
                            if e[0] == 0: z0[kk] = z0.get(kk, 0) + p
                        chk(nm, all(z0.get(kk, 0) / t == F(1, 2) for kk, t in tot.items() if t > 0), (k, E, s))
                else:
                    chk("P6sq", all((e[0] ^ sum(e[1:k+1])) % 2 == sS for e in sq) and sum(sq.values()) == 1, (k, E, s))
                    chk("P6ct", len(ct) == 2**(k+2) and len(set(ct.values())) == 1, (k, E, s))
                # P7
                def marg(Wl, Tn):
                    am = {}
                    for _, end, g in Wl: am[end] = am.get(end, 0) + g
                    m = {}
                    for e, v in am.items():
                        kk = e[:k+1]; m[kk] = m.get(kk, 0) + F(v*v, Tn)
                    return m
                m0 = marg(W, T)
                for rx in (0, 1):
                    s2 = s[:k+1] + (rx,) + s[k+1:]
                    m1 = marg(walks(k, E, s2, extra=1), T)
                    tv = sum(abs(m0.get(q, 0) - m1.get(q, 0)) for q in set(m0) | set(m1)) / 2
                    chk("P7", tv == (F(1, 2) if u == 0 else 0), (k, E, s, rx, tv))
res = "starts per k (all E): %s\nfailures: %d\n%s\n" % ({k: c for k, c in cnt.items() if c}, len(fails), fails[:10])
with open(sys.argv[1], "x") as fh: fh.write(res)
print(res)
