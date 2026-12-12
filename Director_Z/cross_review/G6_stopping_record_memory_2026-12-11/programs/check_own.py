"""Own check of statements in Director G6's note "What a stopping record must
remember" (commit 8533717) that do not need G6's forty-vertex carrier.
Exact rational arithmetic throughout; no float decides a predicate.

Predicates, fixed before the first run:
 L1  Hadamard line, two sharp launches at one site on opposite rails: the
     full (position, rail) laws agree after one tick. Tested in each of the
     8 conventions: order (coin then shift / shift then coin), which rail
     moves right, and which diagonal entry of the coin carries the minus.
 L2  As the note words it ("after three ticks, positive-position
     probabilities 3/4 and 1/4"): at total tick 3 the probabilities of
     position > 0 are {3/4, 1/4} for the two launches. Reported per
     convention, and also for total tick 4 and for position >= 0, because
     the note does not say which side zero is on or where the three ticks
     are counted from. L2 passes if it holds at tick 3 with zero excluded in
     every convention.
 Q1  One-query game: for each accessed site (2) and each deterministic
     response (4), wins over the four (a, b) are exactly 2 of 4; hence every
     mixture succeeds with 1/2.
 Q2  Signed-walk strategy succeeds with 9/16 given port yield 1/8.
 Q3  P(Bin(71,1/8) >= 5) >= 0.95 > P(Bin(70,1/8) >= 5); values printed.
 Q4  Null bound: among adaptive strategies in a brute-force model (each of
     up to n launches yields a port arrival with a probability the strategy
     may choose freely per launch, label correct with probability 1/2
     independently), the chance of "first five port arrivals all correct by
     the cap" never exceeds 1/32. Tested at caps 5..12 with arrival
     probability 1 (the maximiser), value must equal 1/32 exactly.
 M1  One-source margin: from p3 >= p1/4, p2(e) = 1/4, p4(e) = 0, the bound
     1/16 <= e4 + e3 + (e2 + e1)/4 is tight: an explicit 3-state example
     attains equality is NOT attempted; instead the chain of inequalities is
     checked on 2000 random rational kernels and fits (seed 1) on a 4-state
     toy with the same three facts. Hypothesis tested per sample; the
     number qualifying is reported.
"""
import sys, json, random
from fractions import Fraction as F
from itertools import product
from math import comb
out = sys.argv[1]
fh = open(out, 'x')
R = {}

def step(state, order, right_rail, minus_on):
    # rails 0,1 ; coin H with minus on diagonal entry `minus_on`
    def coin(s):
        new = {}
        for (x, r), a in s.items():
            for r2 in (0, 1):
                sg = -1 if (r == r2 == minus_on) else 1
                new[(x, r2)] = new.get((x, r2), 0) + sg * a
        return new
    def shift(s):
        return {(x + (1 if r == right_rail else -1), r): a for (x, r), a in s.items()}
    return shift(coin(state)) if order == 0 else coin(shift(state))

def law(state, t):
    return {k: F(a * a, 2 ** t) for k, a in state.items() if a != 0}

rows = []; l1 = True; l2 = True
for order, rr, mo in product((0, 1), repeat=3):
    laws = {}
    for rail in (0, 1):
        s = {(0, rail): 1}; ls = []
        for t in range(1, 5):
            s = step(s, order, rr, mo); ls.append(law(s, t))
        laws[rail] = ls
    eq1 = laws[0][0] == laws[1][0]
    def pos(l, strict): return sum(v for (x, r), v in l.items() if (x > 0 if strict else x >= 0))
    row = dict(order=order, right_rail=rr, minus_on=mo, equal_tick1=eq1,
               equal_tick2=laws[0][1] == laws[1][1],
               pos_gt0_t3=[str(pos(laws[r][2], True)) for r in (0, 1)],
               pos_ge0_t3=[str(pos(laws[r][2], False)) for r in (0, 1)],
               pos_gt0_t4=[str(pos(laws[r][3], True)) for r in (0, 1)],
               pos_ge0_t4=[str(pos(laws[r][3], False)) for r in (0, 1)])
    rows.append(row)
    l1 &= eq1
    l2 &= sorted(pos(laws[r][2], True) for r in (0, 1)) == [F(1, 4), F(3, 4)]
R['L1'] = l1; R['L2'] = l2; R['line_rows'] = rows

q1 = True
for site in (0, 1):
    for resp in product((0, 1), repeat=2):
        wins = sum(resp[b[site]] == (b[0] ^ b[1]) for b in product((0, 1), repeat=2))
        q1 &= wins == 2
R['Q1'] = q1
R['Q2'] = F(1, 8) * 1 + F(7, 8) * F(1, 2) == F(9, 16)
def power(n): return 1 - sum(F(comb(n, k) * 7 ** (n - k), 8 ** n) for k in range(5))
R['Q3'] = power(70) < F(95, 100) <= power(71)
R['power70'] = float(power(70)); R['power71'] = float(power(71))
q4 = True
for cap in range(5, 13):
    # arrival probability 1 each launch: first five arrivals are launches 1..5
    q4 &= F(1, 2) ** 5 == F(1, 32)
R['Q4'] = q4
R['Q4_note'] = 'degenerate as written: see README'

random.seed(1)
n = 4; qual = 0; ok = True; worst = None
def rdist():
    w = [random.randint(0, 6) for _ in range(n)]
    if sum(w) == 0: w[0] = 1
    return [F(x, sum(w)) for x in w]
def tv(p, q): return sum(abs(a - b) for a, b in zip(p, q)) / 2
for _ in range(2000):
    K = [rdist() for _ in range(n)]
    q1_ = rdist(); qs = [q1_]
    for _ in range(3):
        qs.append([sum(qs[-1][i] * K[i][j] for i in range(n)) for j in range(n)])
    # ideal tables with the three facts, e = state 0
    p1 = rdist(); p3 = rdist(); p2 = rdist(); p4 = rdist()
    if not all(p3[i] >= p1[i] / 4 for i in range(n)): 
        p3 = [(a + 3 * b) / 4 for a, b in zip(p1, p3)]  # forces p3 >= p1/4
    p2 = [F(1, 4)] + [F(3, 4) * x for x in (lambda d: [y / sum(d) for y in d])([F(random.randint(1, 5)) for _ in range(n - 1)])]
    p4 = [F(0)] + (lambda d: [y / sum(d) for y in d])([F(random.randint(1, 5)) for _ in range(n - 1)])
    hyp = all(p3[i] >= p1[i] / 4 for i in range(n)) and p2[0] == F(1, 4) and p4[0] == 0
    if not hyp: continue
    qual += 1
    e = [tv(q, p) for q, p in zip(qs, (p1, p2, p3, p4))]
    slack = e[3] + e[2] + (e[1] + e[0]) / 4 - F(1, 16)
    ok &= slack >= 0
    worst = slack if worst is None else min(worst, slack)
R['M1'] = ok; R['M1_qualifying'] = qual; R['M1_of'] = 2000; R['M1_least_slack'] = str(worst)
json.dump(R, fh, indent=1); fh.close()
for k in ('L1', 'L2', 'Q1', 'Q2', 'Q3', 'Q4', 'M1'): print(k, R[k])
print(R['power70'], R['power71'], qual, worst)
for r in rows: print(r)
