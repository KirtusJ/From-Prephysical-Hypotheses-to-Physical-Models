"""Z5 cross-check for G6's comment 7634254537 (PR 321): the agreement bit circuit
on a clocked class carrier, with a record of the intermediate parity and an eraser.

Map cell: records-and-measurement row; no cell expected to move (a check G6 asked for).

Objects (as G6 words them): source and reference each in a phase state
|0> + s w |1>, s in {+1,-1}, w = exp(i pi/4) (unnormalised; weight 2 each).
Circuit: a controlled bit flip, a joint diagonal (1,1,-i,1) on |00>,|01>,|10>,|11>
(first symbol = first bit = source), a Hadamard on the first bit.
G6's comment does not say which bit controls the flip; this program tries both
(a checker must not supply the convention) and reports which fits G6's description.

Clocked carrier (one homogeneous step, D8 style): clock Z_4 x source x reference x
record r x pad p.  Blocks, all of degree 2:
  c0: CNOT (x) [record write: copy parity bit into r, if flag] (x) H_p
  c1: diag(1,1,-i,1) (x) [eraser: copy again into r, if eraser flag] (x) H_p
  c2: H on source (x) I_p
  c3: walk on nothing: H_p  ... padding tick so the clock closes (degree 2).
Record modes: none, record (written at c0, kept), record+erase (undone at c1).

Predicates (fixed before the first run).
  A1 class: the clocked U has exactly 2 non-zero entries per row and column,
     all eighth roots of unity, and U*U = 2I, in every mode.
  A2 for at least one orientation, in mode none, after c0..c2 the source bit is
     deterministic and equals agreement (s == t -> some fixed value) for all
     four (s,t); report the orientation(s) and the value map.
  A3 in that orientation and mode none, the reference factor after c2 is the
     input reference phase state exactly, up to a global factor (G6: "returns the
     second phase state exactly").
  A4 mode record: the agreement bit is still deterministic and correct.
  A5 mode record: the reference's reduced state has zero off-diagonal element
     (local reference coherence removed).
  A6 mode record+erase: the joint state after c2 equals mode none's state with
     r = 0 (exact reversal of the write inside the carrier).
  A7 phase-sensitive reference read: weight of projecting the reference onto its
     input phase state, normalised: equals 1 in modes none and record+erase,
     and is strictly less than 1 in mode record (value printed).
  A8 control: replacing the diagonal by the identity, A2 fails (the diagonal is
     needed); a control that cannot fail is not a control.
Result file opened with 'x'.
"""
import sys, itertools
import sympy as sp

w = sp.exp(sp.I * sp.pi / 4)
H = sp.Matrix([[1, 1], [1, -1]]); I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]])
def kron(*Ms):
    out = Ms[0]
    for M in Ms[1:]: out = sp.kronecker_product(out, M)
    return out
# qubit order: source a, reference b, record r, pad p  (index a*8+b*4+r*2+p)
def perm(f):
    M = sp.zeros(16, 16)
    for a, b, r, p in itertools.product((0, 1), repeat=4):
        a2, b2, r2, p2 = f(a, b, r, p)
        M[a2*8+b2*4+r2*2+p2, a*8+b*4+r*2+p] = 1
    return M
def diag(f):
    return sp.diag(*[f(a, b, r, p) for a, b, r, p in itertools.product((0, 1), repeat=4)])

def blocks(orient, mode, use_diag=True):
    if orient == 'a->b':
        cn = perm(lambda a, b, r, p: (a, b ^ a, r, p)); par = lambda a, b: b   # parity sits on b
    else:
        cn = perm(lambda a, b, r, p: (a ^ b, b, r, p)); par = lambda a, b: a   # parity sits on a
    copy = perm(lambda a, b, r, p: (a, b, r ^ par(a, b), p))
    Hp = kron(I2, I2, I2, H); Ha = kron(H, I2, I2, I2)
    Dg = diag(lambda a, b, r, p: (-sp.I if (a, b) == (1, 0) else 1)) if use_diag else sp.eye(16)
    B0 = Hp * (copy if mode in ('record', 'erase') else sp.eye(16)) * cn
    B1 = Hp * (copy if mode == 'erase' else sp.eye(16)) * Dg
    B2 = Ha
    B3 = Hp * Hp / 2 * 0 + Hp  # pad tick (degree 2); pad then H applied three times overall
    return [B0, B1, B2, B3]

def clocked(Bs):
    L = len(Bs); U = sp.zeros(16 * L, 16 * L)
    for c, B in enumerate(Bs):
        n = (c + 1) % L
        U[n*16:(n+1)*16, c*16:(c+1)*16] = B
    return U

def is_class(U):
    n = U.shape[0]
    for i in range(n):
        if sum(1 for j in range(n) if U[i, j] != 0) != 2: return False
        if sum(1 for j in range(n) if U[j, i] != 0) != 2: return False
    for e in U:
        if e != 0 and sp.simplify(sp.expand(e**8) - 1) != 0: return False
    return sp.simplify(U.H * U - 2 * sp.eye(n)) == sp.zeros(n, n)

def phase_state(s):
    return sp.Matrix([1, s * w])

def run(orient, mode, s, t, use_diag=True):
    psi = kron(phase_state(s), phase_state(t), sp.Matrix([1, 0]), sp.Matrix([1, 0]))
    for B in blocks(orient, mode, use_diag)[:3]:
        psi = sp.expand(B * psi)
    return psi

def marg_a(psi):
    p = [0, 0]
    for a, b, r, q in itertools.product((0, 1), repeat=4):
        p[a] += sp.Abs(psi[a*8+b*4+r*2+q])**2
    return [sp.nsimplify(sp.simplify(x)) for x in p]

def rho_b(psi):
    R = sp.zeros(2, 2)
    for a, r, q in itertools.product((0, 1), repeat=3):
        v = sp.Matrix([psi[a*8+0*4+r*2+q], psi[a*8+1*4+r*2+q]])
        R += v * v.H
    return sp.simplify(R)

def ref_read(psi, t):
    R = rho_b(psi); ph = phase_state(t)
    num = sp.simplify((ph.H * R * ph)[0]); den = sp.simplify(R.trace() * (ph.H * ph)[0])
    return sp.nsimplify(sp.simplify(num / den))

def b_factor_is(psi, t):
    # psi = u (x) phase_state(t) (x) e0 (x) v ? test rank-1 with b factor parallel
    ph = phase_state(t)
    for a, r, q in itertools.product((0, 1), repeat=3):
        v = sp.Matrix([psi[a*8+0*4+r*2+q], psi[a*8+1*4+r*2+q]])
        if sp.simplify(v[0] * ph[1] - v[1] * ph[0]) != 0: return False
    return True

def main(out):
    L = []
    st = list(itertools.product((1, -1), repeat=2))
    A1 = all(is_class(clocked(blocks(o, m))) for o in ('a->b', 'b->a') for m in ('none', 'record', 'erase'))
    L.append(f"A1 class (2 per row/col, eighth roots, U*U=2I), 2 orientations x 3 modes: {'PASS' if A1 else 'FAIL'}")
    fit = []
    for o in ('a->b', 'b->a'):
        vals = {}
        ok = True
        for s, t in st:
            p = marg_a(run(o, 'none', s, t))
            tot = p[0] + p[1]
            if p[0] == 0: vals[(s, t)] = 1
            elif p[1] == 0: vals[(s, t)] = 0
            else: ok = False; vals[(s, t)] = (p[0] / tot)
        agree = ok and len({vals[x] for x in st if x[0] == x[1]}) == 1 and len({vals[x] for x in st if x[0] != x[1]}) == 1 and vals[(1, 1)] != vals[(1, -1)]
        L.append(f"  orientation {o}: source bit after c2 per (s,t) {vals}; agreement bit: {agree}")
        if agree: fit.append(o)
    L.append(f"A2 an orientation writes the agreement bit: {'PASS' if fit else 'FAIL'} ({fit})")
    for o in fit:
        A3 = all(b_factor_is(run(o, 'none', s, t), t) for s, t in st)
        L.append(f"A3 [{o}] reference returned exactly (mode none): {'PASS' if A3 else 'FAIL'}")
        A4 = True
        for s, t in st:
            p0 = marg_a(run(o, 'none', s, t)); p1 = marg_a(run(o, 'record', s, t))
            A4 &= (p0[0] == 0) == (p1[0] == 0) and (p1[0] == 0 or p1[1] == 0)
        L.append(f"A4 [{o}] agreement bit unchanged by the record: {'PASS' if A4 else 'FAIL'}")
        offs = [sp.simplify(rho_b(run(o, 'record', s, t))[0, 1]) for s, t in st]
        L.append(f"A5 [{o}] reference off-diagonal with record: {offs}: {'PASS' if all(x == 0 for x in offs) else 'FAIL'}")
        A6 = all(sp.simplify(run(o, 'erase', s, t) - run(o, 'none', s, t)) == sp.zeros(16, 1) for s, t in st)
        L.append(f"A6 [{o}] record then erase = no record, exactly: {'PASS' if A6 else 'FAIL'}")
        reads = {m: [ref_read(run(o, m, s, t), t) for s, t in st] for m in ('none', 'record', 'erase')}
        A7 = all(x == 1 for x in reads['none']) and all(x == 1 for x in reads['erase']) and all(x < 1 for x in reads['record'])
        L.append(f"A7 [{o}] phase-sensitive reference read {reads}: {'PASS' if A7 else 'FAIL'}")
    # control
    ctrl_fit = []
    for o in ('a->b', 'b->a'):
        ok = True; vals = {}
        for s, t in st:
            p = marg_a(run(o, 'none', s, t, use_diag=False))
            if p[0] != 0 and p[1] != 0: ok = False
            vals[(s, t)] = p
        if ok and vals[(1, 1)] != vals[(1, -1)]: ctrl_fit.append(o)
    L.append(f"A8 control (diagonal -> identity): orientations still writing a deterministic bit: {ctrl_fit}: {'PASS' if not ctrl_fit else 'FAIL'}")
    with open(out, 'x') as fh: fh.write("\n".join(L) + "\n")
    print("\n".join(L))

if __name__ == '__main__':
    main(sys.argv[1])
