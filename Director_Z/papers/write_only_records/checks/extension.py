"""extension.py OUT -- Director Z5, 5 December 2026. Checks for Remarks "Edge phases and balanced coins",
"Continuation" and the cyclic-coin sentence of the introduction (revision 3), prompted by an external review
supplied by the author. Seed 20261205. No input files.

Predicates, fixed before the first run:
 E0 control: zero phases, Hadamard coin: the 3-bit W5 word and the 2-bit word give the binomial vertex law at t=5,
    and each merges exactly four pairs, all with x_2 = x_4 = 0 and x_3 = +1 in one history, -1 in the other,
    and all other steps equal.
 E1 edge phases: an independent uniformly random phase on every directed space-time edge (s-1,x) -> (s,x+b);
    both words at t=5, and the "every later horizon" run (2-bit word, then [a=-1] into a fresh bit after
    ticks 5..t-1) at t=6 and t=7, give the binomial vertex law (max abs deviation < 1e-12), 30 draws each.
 E2 balanced coins: an independent random coin D_out H D_in (random diagonal unitaries, random global phase)
    at every space-time point; same runs, same tolerance, 30 draws each.
 E2c control: one non-balanced real coin at (tick 2, site 1) gives a deviation > 1e-3 for both words at t=5.
 E3 cyclic coins (no register, no potential; M coins, all starting right, coin (s-1) mod M is flipped by H at
    tick s and the walker moves by its new state): exact integer arithmetic, M = 1..8. Claim: P = B_t for
    every t <= M+1, and at t = M+2, P(t-2) = (t+2)/2^t != B_t(t-2) = t/2^t.
 E4 continuation: V = 0, exact integer arithmetic; continue to t = 6 and 7 with no writes after tick 3.
    Report the total-variation distance of the position law from B_t for no register, the 2-bit word and the
    3-bit word. Claim to test: at t=6 the two words differ (3/32 and 1/16), at t=7 both 3/16; no register
    gives 3/8 and 15/32.
State-vector simulation over (site, rail, tag): the coin acts on the rail, the walker moves by the new rail,
the edge phase of that move is applied, then the writes after that tick.
"""
import sys, os, json, cmath, math, random
from collections import defaultdict
from fractions import Fraction
from itertools import product

out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
s2 = 1 / math.sqrt(2)
R = {1: 0, -1: 1}


def Hc():
    return [[s2, s2], [s2, -s2]]  # rows new rail (+,-), cols old rail (+,-)


def write(word, t, x, a, c, T):
    if word == 3:
        if t in (1, 2) and a == -1:
            c ^= 1 << (t - 1)
        if t == 3 and a == -1 and x != -1:
            c ^= 4
    if word in (2, 'every'):
        if t == 2:
            c ^= int(x == 0) | (int(x == 0 and a == 1) << 1)
        if t == 3 and a == -1 and x != -1:
            c ^= 2
    if word == 'every' and 5 <= t <= T - 1 and a == -1:
        c ^= 1 << (2 + t - 5)
    return c


def run(word, T, coin, edge):
    st = {(0, 1, 0): 1 + 0j}
    for t in range(1, T + 1):
        nx = defaultdict(complex)
        for (x, a, c), A in st.items():
            U = coin(t, x)
            for b in (1, -1):
                y = x + b
                nx[(y, b, write(word, t, y, b, c, T))] += U[R[b]][R[a]] * A * edge(t, x, b)
        st = nx
    P = defaultdict(float)
    for (x, a, c), A in st.items():
        P[(x, a)] += abs(A) ** 2
    return P


def binom_vertex(T):
    B = defaultdict(float)
    for w in product((1, -1), repeat=T):
        B[(sum(w), w[-1])] += 2.0 ** -T
    return B


dev = lambda P, B: max(abs(P[k] - B[k]) for k in set(B) | set(P))
rng = random.Random(20261205)
rec = {'argv': sys.argv[1:]}

# E0
B5 = binom_vertex(5)
rec['E0_law'] = all(dev(run(w, 5, lambda t, x: Hc(), lambda t, x, b: 1), B5) < 1e-12 for w in (2, 3))


def tag(word, h, T):
    x, a, c = 0, 1, 0
    for t, b in enumerate(h, 1):
        x += b; a = b; c = write(word, t, x, a, c, T)
    return c


def sites(h):
    xs = [0]
    for b in h:
        xs.append(xs[-1] + b)
    return xs


pairs_ok = {}
for w in (2, 3):
    cls = defaultdict(list)
    for h in product((1, -1), repeat=5):
        cls[(sum(h), h[-1], tag(w, h, 5))].append(h)
    merged = [v for v in cls.values() if len(v) > 1]
    ok = len(merged) == 4 and all(len(v) == 2 for v in merged)
    for h, g in merged:
        xh, xg = sites(h), sites(g)
        ok &= xh[2] == xg[2] == 0 and xh[4] == xg[4] == 0 and {xh[3], xg[3]} == {1, -1}
        ok &= all(xh[i] == xg[i] for i in (0, 1, 2, 4, 5))
    pairs_ok[w] = ok
rec['E0_pairs'] = pairs_ok[2] and pairs_ok[3]

runs = [(2, 5), (3, 5), ('every', 6), ('every', 7)]
# E1
w1 = 0.0
for _ in range(30):
    th = {}
    e = lambda t, x, b: th.setdefault((t, x, b), cmath.exp(1j * rng.uniform(0, 2 * math.pi)))
    for w, T in runs:
        w1 = max(w1, dev(run(w, T, lambda t, x: Hc(), e), binom_vertex(T)))
rec['E1_worst'] = w1
rec['E1'] = w1 < 1e-12


def randbal():
    p = [cmath.exp(1j * rng.uniform(0, 2 * math.pi)) for _ in range(5)]
    h = Hc()
    return [[p[4] * p[i] * h[i][j] * p[2 + j] for j in range(2)] for i in range(2)]


# E2
w2 = 0.0
for _ in range(30):
    cs = {}
    cf = lambda t, x: cs.setdefault((t, x), randbal())
    for w, T in runs:
        w2 = max(w2, dev(run(w, T, cf, lambda t, x, b: 1), binom_vertex(T)))
rec['E2_worst'] = w2
rec['E2'] = w2 < 1e-12
nb = [[math.cos(0.6), math.sin(0.6)], [math.sin(0.6), -math.cos(0.6)]]
gaps = [dev(run(w, 5, lambda t, x: nb if (t, x) == (2, 1) else Hc(), lambda t, x, b: 1), B5) for w in (2, 3)]
rec['E2c_gaps'] = gaps
rec['E2c'] = min(gaps) > 1e-3


# E3: cyclic coins, exact. Amplitudes times 2^(t/2) are integers.
def cyclic(M, T):
    st = {(0, (1,) * M): 1}
    for s in range(1, T + 1):
        k = (s - 1) % M
        nx = defaultdict(int)
        for (x, cs), A in st.items():
            old = cs[k]
            for b in (1, -1):
                sgn = -1 if (old == -1 and b == -1) else 1
                nc = cs[:k] + (b,) + cs[k + 1:]
                nx[(x + b, nc)] += sgn * A
        st = nx
    P = defaultdict(int)  # times 2^T
    for (x, cs), A in st.items():
        P[x] += A * A
    return P


e3 = {}
ok3 = True
for M in range(1, 9):
    for T in range(1, M + 3):
        P = cyclic(M, T)
        binom = {2 * k - T: math.comb(T, k) for k in range(T + 1)}
        isb = all(P[x] == binom.get(x, 0) for x in set(P) | set(binom))
        if T <= M + 1:
            ok3 &= isb
        else:
            e3[f'M{M}_t{T}'] = {'P(t-2)*2^t': P[T - 2], 't+2': T + 2, 'binomial': isb}
            ok3 &= (P[T - 2] == T + 2) and not isb
rec['E3_edge'] = e3
rec['E3'] = ok3


# E4: continuation, exact (integer amplitudes times 2^(t/2)).
def run_int(word, T):
    st = {(0, 1, 0): 1}
    for t in range(1, T + 1):
        nx = defaultdict(int)
        for (x, a, c), A in st.items():
            for b in (1, -1):
                y = x + b
                sgn = -1 if (a == -1 and b == -1) else 1
                nx[(y, b, write(word, t, y, b, c, 5) if word else 0)] += sgn * A
        st = nx
    P = defaultdict(int)
    for (x, a, c), A in st.items():
        P[x] += A * A
    return P


for T in (6, 7):
    for w in (0, 2, 3):
        P = run_int(w, T)
        binom = {2 * k - T: math.comb(T, k) for k in range(T + 1)}
        tv = Fraction(sum(abs(P[x] - binom.get(x, 0)) for x in set(P) | set(binom)), 2 * 2 ** T)
        rec[f'E4_t{T}_word{w}'] = str(tv)
rec['E4'] = (rec['E4_t6_word2'], rec['E4_t6_word3'], rec['E4_t7_word2'], rec['E4_t7_word3'],
             rec['E4_t6_word0'], rec['E4_t7_word0']) == ('3/32', '1/16', '3/16', '3/16', '3/8', '15/32')
rec['all_pass'] = all(rec[k] for k in ('E0_law', 'E0_pairs', 'E1', 'E2', 'E2c', 'E3', 'E4'))
with open(out, 'x') as f:
    f.write(json.dumps(rec, indent=1) + '\n')
print(json.dumps(rec, indent=1))
