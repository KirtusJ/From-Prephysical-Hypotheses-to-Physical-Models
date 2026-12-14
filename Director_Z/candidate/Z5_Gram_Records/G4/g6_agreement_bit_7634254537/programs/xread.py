"""Exact replay of G6's eight port distributions (comment 7634254537, edited; f5133e2)
on this side's own carrier (agreement.py), from sharp starts.

Predicates (fixed before the first run):
 X1 preparation from sharp |0>,|1> by diag(1, w)*H gives |0> + (-1)^u w |1> (u = start bit),
    a block of degree 2 with eighth-root gains; checked exactly.
 X2 for every (u, v, mode) with mode in {record kept, record erased}: the agreement
    bit (source after c2) is u XOR v with probability 1.
 X3 G6's "reference bright" = probability that the reference reads 0 after a further
    H on it. Exact values: erased -> (1 + (-1)^v/sqrt2)/2; kept -> 1/2 (G6's printed
    0.853553 / 0.146447 and 0.5).
 X4 control: with the record kept but the copy controlled on a (not the parity bit b),
    the bright rate differs from 1/2 for some (u, v), so X3's 1/2 is due to recording
    the parity, not to any record write.  (Fails = control cannot fail.)
Result file opened with 'x'.
"""
import sys, itertools
import sympy as sp
sys.path.insert(0, sys.argv[2])
import agreement as ag
w = ag.w
def prep(u):
    P = sp.Matrix([[1, 0], [0, w]]) * ag.H
    return sp.expand(P * sp.Matrix([1 - u, u]))
def run(u, v, mode, ctrl_on_a=False):
    psi = ag.kron(prep(u), prep(v), sp.Matrix([1, 0]), sp.Matrix([1, 0]))
    Bs = ag.blocks('a->b', mode)
    if ctrl_on_a:
        cn = ag.perm(lambda a, b, r, p: (a, b ^ a, r, p))
        cp = ag.perm(lambda a, b, r, p: (a, b, r ^ a, p))
        Bs = [ag.kron(ag.I2, ag.I2, ag.I2, ag.H) * cp * cn] + Bs[1:]
    for B in Bs[:3]: psi = sp.expand(B * psi)
    return psi
def probs(psi, Hb=False):
    if Hb: psi = sp.expand(ag.kron(ag.I2, ag.H, ag.I2, ag.I2) * psi)
    pa = [0, 0]; pb = [0, 0]
    for a, b, r, q in itertools.product((0, 1), repeat=4):
        x = sp.Abs(psi[a*8+b*4+r*2+q])**2; pa[a] += x; pb[b] += x
    tot = sp.simplify(pa[0] + pa[1])
    return [sp.nsimplify(sp.simplify(x / tot)) for x in pa], [sp.nsimplify(sp.simplify(x / tot)) for x in pb]
L = []
X1 = all(sp.simplify(prep(u) - sp.Matrix([1, (-1)**u * w])) == sp.zeros(2, 1) for u in (0, 1))
L.append(f"X1 preparation exact: {'PASS' if X1 else 'FAIL'}")
X2 = X3 = True
for u, v in itertools.product((0, 1), repeat=2):
    for mode in ('record', 'erase'):
        pa, _ = probs(run(u, v, mode))
        _, pb = probs(run(u, v, mode), Hb=True)
        want = sp.Rational(1, 2) if mode == 'record' else (1 + (-1)**v / sp.sqrt(2)) / 2
        X2 &= pa[u ^ v] == 1
        X3 &= sp.simplify(pb[0] - want) == 0
        L.append(f"  u={u} v={v} {mode:6s}: agreement bit {u ^ v} prob {pa[u ^ v]}; bright {pb[0]} = {sp.N(pb[0], 9)}")
L.append(f"X2 agreement bit correct in 8 of 8: {'PASS' if X2 else 'FAIL'}")
L.append(f"X3 bright rates equal G6's exact values in 8 of 8: {'PASS' if X3 else 'FAIL'}")
ctl = [probs(run(u, v, 'record', ctrl_on_a=True), Hb=True)[1][0] for u, v in itertools.product((0, 1), repeat=2)]
L.append(f"X4 control (copy a instead of parity): bright {ctl}: {'PASS' if any(x != sp.Rational(1, 2) for x in ctl) else 'FAIL'}")
with open(sys.argv[1], 'x') as fh: fh.write("\n".join(L) + "\n")
print("\n".join(L))
