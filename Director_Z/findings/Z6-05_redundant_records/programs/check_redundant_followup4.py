r"""check_redundant_followup4.py OUT -- Director Z6, 11 December 2026. Test of Director G6's rule for the parity constant
(PR 321 comment 7618474501, as reported; G6's note "Checking parity in redundant records" at e5c260c not read for this
program): if the sole negative transition of a phase's coin is (old, new) = (o, n), put alpha = 1 XOR o for the first
source coin (phase 0, H_S) and beta = 1 XOR n for each later coin; under full erasure the output parity
S XOR R1 ... XOR Rk equals s_S XOR alpha_first XOR beta_final XOR (XOR of beta over the copy coins).
Predicate, fixed before the first run (exact):
 G7 for k = 1, 2, 3, E = {1..k}, every assignment of one of the four (o, n) to each of the 3 + k phases (4^(3+k)
    assignments, including the A coin of phase 1, which the rule does not mention), every sharp start: the square end
    parity is deterministic and equals the rule's value. Reported: cases, failures.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def build(k):
    Q = ['S'] + ['R%d' % i for i in range(1, k + 1)] + ['A']; ix = {q: n for n, q in enumerate(Q)}
    P = [[('H', 'S')], [('H', 'A')] + [('CX', 'S', 'R%d' % i) for i in range(1, k + 1)]]
    P += [[('H', 'R%d' % i)] for i in range(1, k + 1)] + [[('H', 'S')]]
    return Q, ix, P
def run(ix, P, conv, start):
    st = {start: 1}
    for ph, ops in enumerate(P):
        i = ix[ops[0][1]]; o, n = conv[ph]; new = {}
        for b, a in st.items():
            for val in (0, 1):
                g = -1 if (b[i] == o and val == n) else 1
                bb = list(b); bb[i] = val
                for op in ops[1:]: bb[ix[op[2]]] ^= bb[ix[op[1]]]
                bb = tuple(bb); new[bb] = new.get(bb, 0) + g * a
        st = new
    return st
fails = []; cases = 0
for k in (1, 2, 3):
    Q, ix, P = build(k); nph = len(P)
    for conv in itertools.product([(0, 0), (0, 1), (1, 0), (1, 1)], repeat=nph):
        alpha = 1 ^ conv[0][0]; beta_final = 1 ^ conv[-1][1]; beta_copies = 0
        for ph in range(2, 2 + k): beta_copies ^= 1 ^ conv[ph][1]
        for s in itertools.product((0, 1), repeat=len(Q)):
            cases += 1
            st = run(ix, P, conv, s)
            pars = {sum(b[:k + 1]) % 2 for b, a in st.items() if a != 0}
            want = s[0] ^ alpha ^ beta_final ^ beta_copies
            if pars != {want}: fails.append(str((k, conv, s, sorted(pars), want)))
R = {'G7': {'pass': not fails, 'value': {'cases': cases, 'failures': len(fails), 'first failures': fails[:10]}}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
