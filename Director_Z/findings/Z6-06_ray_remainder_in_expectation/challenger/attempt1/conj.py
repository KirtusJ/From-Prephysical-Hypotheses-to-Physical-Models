"""Scan of the Conjecture of Z6-06:  sup_k |rho^a_t(k)| <= C(T,U) Phi for t Phi <= T.
Symbols: sym.family() (16 symbols: example, 3 small-gap S(k)Rot(th) with gap 2 sin th = 0.59, 0.20, 0.06,
4 S(k)C Haar, 4 S(k)C1 S(2k)C2, 4 S(k)C1S(k)C2S(k)C3; seed 20261211). Hypotheses checked per symbol (facts.py: 16/16).
k: 64-point grid 2 pi j/64 plus pi/2 + 1e-3 j' (j'=0,1,2) and 8 random points (seed 7): 75 points.
Phi families: 'rat'  Phi = 2pi/N,  'irr' Phi = 2pi(sqrt5-1)/2 / N... (= 0.618.. * 2pi/N), N in NLIST.
Predicates fixed before first run:
 P1 (break test): for each symbol, family and T in {2,10,20}: the ratio q = sup|rho|(N=2048)/sup|rho|(N=1024) <= 0.6.
     Basis: O(Phi) predicts 0.5, O(sqrt Phi) predicts 0.707, no decay predicts 1. A failure of P1 is a candidate
     break, to be followed up with larger N before any claim.
 P2 (ii again, large t): max |sup rho^+ - sup rho^-| <= 1e-8 (ii makes |rho^+| = |rho^-| pointwise).
 P3 (evidence reproduction, example, rat, T=2, 64-point grid only): ratios for N 256->512->1024->2048 lie in [0.45,0.55]
     and sup ||R_t|| at N=2048 within 0.05 of 2.08.
Reported, not predicates: C_est = sup|rho|/Phi and sup||R_t|| per run (growth of C with T or 1/gap is not a break).
Command: python3 conj.py OUTFILE I0 I1   (symbols family()[I0:I1]; outfile opened 'x')
"""
import numpy as np, sys, time
from sym import family, U as Uf

outname = sys.argv[1] if len(sys.argv) > 1 else 'conj_result.txt'
out = open(outname, 'x')
def p(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()

NLIST = [256, 512, 1024, 2048]
TS = [2, 10, 20]
rng = np.random.default_rng(7)
kgrid = 2 * np.pi * np.arange(64) / 64
kev = np.concatenate([kgrid, np.pi / 2 + 1e-3 * np.arange(3), rng.uniform(0, 2 * np.pi, 8)])

def run(S, Phi):
    k = kev
    lp, lm, up, um, Pp, Pm = S.eig(k)
    n = len(k)
    Pi = np.broadcast_to(np.eye(2, dtype=complex), (n, 2, 2)).copy()
    G = np.zeros_like(Pi); Sp = np.zeros(n); Sm = np.zeros(n)
    tmax = int(np.floor(max(TS) / Phi + 1e-9))
    res = {T: dict(rp=np.zeros(n), rm=np.zeros(n), R=np.zeros(n)) for T in TS}
    for s in range(1, tmax + 1):
        ks = k - s * Phi
        Us = Uf(S.factors, ks); Vs = S.V(ks)
        e = S.eig(ks)
        G += np.conj(np.swapaxes(Pi, 1, 2)) @ Vs @ Pi
        Sp += np.real(np.trace(e[4] @ Vs, axis1=1, axis2=2)); Sm += np.real(np.trace(e[5] @ Vs, axis1=1, axis2=2))
        Pi = Us @ Pi
        rp = np.abs(np.real(np.trace(Pp @ G, axis1=1, axis2=2)) - Sp)
        rm = np.abs(np.real(np.trace(Pm @ G, axis1=1, axis2=2)) - Sm)
        R = np.linalg.norm(G - Sp[:, None, None] * Pp - Sm[:, None, None] * Pm, ord=2, axis=(1, 2))
        for T in TS:
            if s * Phi <= T + 1e-12:
                d = res[T]
                d['rp'] = np.maximum(d['rp'], rp); d['rm'] = np.maximum(d['rm'], rm); d['R'] = np.maximum(d['R'], R)
    return res

p('# symbol family N Phi T sup|rho+| sup|rho-| C_est=sup|rho|/Phi sup||R|| | sup|rho+| on 64-grid only, argmax k')
allres = {}
fails = []
t0 = time.time()
for S in family()[int(sys.argv[2]):int(sys.argv[3])]:
    for fam, c in (('rat', 2 * np.pi), ('irr', 2 * np.pi * (np.sqrt(5) - 1) / 2)):
        for N in NLIST:
            Phi = c / N
            res = run(S, Phi)
            for T in TS:
                d = res[T]
                sp, sm = d['rp'].max(), d['rm'].max()
                allres[(S.name, fam, N, T)] = (sp, d['rp'][:64].max(), d['R'][:64].max())
                p(S.name, fam, N, '%.6f' % Phi, T, '%.6e %.6e %.4f %.4f | %.6e k=%.4f' % (sp, sm, sp / Phi, d['R'].max(),
                  d['rp'][:64].max(), kev[np.argmax(d['rp'])]))
                if abs(sp - sm) > 1e-8:
                    fails.append(('P2', S.name, fam, N, T, sp - sm))
        for T in TS:
            q = allres[(S.name, fam, 2048, T)][0] / allres[(S.name, fam, 1024, T)][0]
            qs = [allres[(S.name, fam, NLIST[i + 1], T)][0] / allres[(S.name, fam, NLIST[i], T)][0] for i in range(3)]
            p('RATIO', S.name, fam, 'T=%d' % T, ' '.join('%.4f' % x for x in qs), 'P1', 'PASS' if q <= 0.6 else 'FAIL')
            if q > 0.6:
                fails.append(('P1', S.name, fam, T, qs))
    p('# elapsed %.1f s' % (time.time() - t0))
ex = 'example'
if (ex, 'rat', 2048, 2) in allres:
  qs = [allres[(ex, 'rat', NLIST[i + 1], 2)][1] / allres[(ex, 'rat', NLIST[i], 2)][1] for i in range(3)]
  Rx = allres[(ex, 'rat', 2048, 2)][2]
  p('P3 example T=2 64-grid ratios', ['%.4f' % x for x in qs], 'sup||R||=%.4f' % Rx,
    'PASS' if all(0.45 <= x <= 0.55 for x in qs) and abs(Rx - 2.08) <= 0.05 else 'FAIL')
p('FAILS', fails)
out.close()
