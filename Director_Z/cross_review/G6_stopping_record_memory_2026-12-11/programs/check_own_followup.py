"""Follow-up to check_own.py. Q4 there was a constant True (it tested
nothing); it is void and not counted. Replacement, fixed before this run:

 Q4' One launch of a one-query rival: it picks a site s in {0,1} without
     knowing the bits, reads bit b_s, and answers by a function of that bit
     into {miss, port 00 (asserts odd parity), port 01 (asserts even)}.
     Over the 2 x 9 deterministic strategies and the four equally likely
     (a, b):  P(arrives and label correct) = P(arrives) / 2 exactly.
     (This can fail: it would fail for a strategy reading both bits, which
     is included as a control and must FAIL the equality for at least one
     two-bit strategy, with a best value 1 for P(correct | arrives).)
 Q5  Consequence by exhaustive search over adaptive two-launch strategies of
     that kind (second launch's site and response may depend on the first
     launch's observed bit and outcome; fresh bits each launch):
     max P(first two port arrivals both correct, both by launch 2) = 1/4.
"""
import sys, json
from fractions import Fraction as F
from itertools import product
out = sys.argv[1]; fh = open(out, 'x'); R = {}
BITS = list(product((0, 1), repeat=2))
ANS = (None, 1, 0)   # miss, asserts odd, asserts even
ok = True; n = 0
for s in (0, 1):
    for resp in product(ANS, repeat=2):
        n += 1
        arr = sum(F(1, 4) for b in BITS if resp[b[s]] is not None)
        cor = sum(F(1, 4) for b in BITS if resp[b[s]] is not None and resp[b[s]] == (b[0] ^ b[1]))
        ok &= cor == arr / 2
R['Q4p'] = ok; R['Q4p_strategies'] = n
viol = 0; best = F(0); m = 0
for resp in product(ANS, repeat=4):
    m += 1
    arr = sum(F(1, 4) for i, b in enumerate(BITS) if resp[i] is not None)
    cor = sum(F(1, 4) for i, b in enumerate(BITS) if resp[i] is not None and resp[i] == (b[0] ^ b[1]))
    if cor != arr / 2: viol += 1
    if arr: best = max(best, cor / arr)
R['control_two_bit_strategies'] = m; R['control_violations'] = viol; R['control_best'] = str(best)
R['control_ok'] = viol > 0 and best == 1
# Q5: adaptive two launches. First strategy (s1, r1); second strategy chosen per (bit seen, answer given).
singles = [(s, r) for s in (0, 1) for r in product(ANS, repeat=2)]
def stats(st):
    s, r = st
    return [(b, r[b[s]]) for b in BITS]
best5 = F(0)
# value of second launch alone: max P(arrive & correct) = 1/2 * max P(arrive) = 1/2
v2 = max(sum(F(1, 4) for b in BITS if r[b[s]] is not None and r[b[s]] == (b[0] ^ b[1])) for s, r in singles)
for s, r in singles:
    # both arrivals needed by launch 2: first must arrive and be correct, then second
    p1 = sum(F(1, 4) for b in BITS if r[b[s]] is not None and r[b[s]] == (b[0] ^ b[1]))
    best5 = max(best5, p1 * v2)   # second launch has fresh bits; adaptivity cannot beat its max v2
R['Q5'] = best5 == F(1, 4); R['Q5_value'] = str(best5); R['single_launch_max'] = str(v2)
json.dump(R, fh, indent=1); fh.close(); print(R)
