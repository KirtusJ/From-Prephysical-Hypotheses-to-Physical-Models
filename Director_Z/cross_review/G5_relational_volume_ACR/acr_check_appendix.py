"""ACR Z5, follow-up to acr_check.py run 1 (kept as acr_check_result_run1_two_false.json), appendix only.
Run 1 had A1 and A2 false. Predicates here fixed before this run:
 A1' as A1, with the j-transport done as an operator kernel (kernel conjugated by the Jacobian, which is what
     "transforming the source, integration weights and physical aperture kernel" must mean). Expect True.
     (Run 1's A1 was false because the director's code transported source and weights but not the kernel.)
 A2' the unchanged-radii maximum discrepancy, recomputed in 40-digit arithmetic (mpmath), equals the manuscript's
     0.0711480464 to 5e-11. Expect False on the evidence of run 1 (0.07114804540); the 40-digit value is reported.
 A2s sensitivity: the same quantity under three alternative readings of the appendix text (renormalize the zero-filled
     state per shell: no change expected; cells counted from 1 instead of 0; position kernel e^{+2 pi i k z/9}).
     Reported, no expectation; shows whether some reading gives ...464.
Exit 0 iff A1' True and A2' False (the outcome expected before the run). Refuses to overwrite.
Command: python3 acr_check_appendix.py
"""
import json, sys, math, itertools
import numpy as np, mpmath as mp
R = {}; V = {}
kn = 1 + (np.arange(64) + 0.5)/64; g = np.sqrt(2)*np.sin(np.pi*(kn - 1)); d = 0.7; om1 = np.sqrt(kn**2 + 1); t = 15; c = 12.2
D = kn[:, None] - kn[None, :]; O = om1[:, None] - om1[None, :]
K = d/np.pi*np.sinc(d*D/np.pi)*np.cos(D*c - t*O)                      # physical kernel in k
P122 = float((g/64) @ K @ (g/64))
djdk = kn/np.sqrt(kn**2 + 1); Wg = g/np.sqrt(djdk); wj = djdk/64
Kt = K/np.sqrt(djdk)[:, None]/np.sqrt(djdk)[None, :]                    # transported kernel
Pj = float((Wg*wj) @ Kt @ (Wg*wj))
jn = om1 - 1; Dj = jn[:, None] - jn[None, :]
Pc = float((Wg*wj) @ (d/np.pi*np.sinc(d*Dj/np.pi)*np.cos(Dj*c - t*O)) @ (Wg*wj))
V.update(P122=P122, Pj_transported=Pj, Pj_canonical=Pc)
R["A1p"] = bool(abs(P122 - 0.1780172418) < 5e-11 and abs(Pj - P122) < 1e-14 and abs(Pc - 0.1148782398) < 5e-11)
mp.mp.dps = 40
def probs(mu_, sign=-1, off=0):
    ks = list(range(-4, 5)); out = [mp.mpf(0)]*8
    for r2 in (mp.mpf('1.25'), mp.mpf('6.25')):
        init = [k for k in ks if k*k - r2 > 0]; allow = [k for k in ks if k*k + mu_*mu_ - r2 > 0]
        nrm = mp.sqrt(sum(abs(mp.mpc(1, k)/(1 + abs(k)))**2 for k in init))
        amp0 = [mp.mpc(1, k)/(1 + abs(k))/nrm*mp.sqrt(mp.mpf(1)/2) if k in init else mp.mpc(0) for k in allow]
        om = [mp.sqrt(k*k + mu_*mu_ - r2) for k in allow]
        for idx, outc in enumerate(itertools.product([0, 1], repeat=3)):
            st = amp0[:]
            for t_, z_, o_ in zip((mp.mpf(1), mp.mpf('0.4'), mp.mpf('0.7')), (2, 4, 1), outc):
                st = [mp.e**(-1j*t_*o)*a for o, a in zip(om, st)]
                v = [mp.e**(sign*2j*mp.pi*k*(z_ + off)/9)/3 for k in allow]; cc = mp.sqrt(sum(abs(x)**2 for x in v))
                ip = sum(mp.conj(x)*a for x, a in zip(v, st))
                st = [x*ip/cc for x in v] if o_ else [a - x*ip/(1 + mp.sqrt(1 - cc*cc)) for x, a in zip(v, st)]
            out[idx] += sum(abs(a)**2 for a in st)
    return out
def maxd(**kw): return max(abs(a - b) for a, b in zip(probs(0, **kw), probs(2, **kw)))
m0 = maxd(); V["A2_max_discrepancy_40digit"] = mp.nstr(m0, 15); V["A2_manuscript"] = "0.0711480464"
V["A2_difference_from_manuscript"] = mp.nstr(m0 - mp.mpf('0.0711480464'), 5)
R["A2p_equals_manuscript_to_5e-11"] = bool(abs(m0 - mp.mpf('0.0711480464')) < mp.mpf('5e-11'))
V["A2s_cells_from_1"] = mp.nstr(maxd(off=-1), 15); V["A2s_plus_sign_kernel"] = mp.nstr(maxd(sign=1), 15)
V["A2_flat_probs"] = [mp.nstr(p, 12) for p in probs(0)]; V["A2_unchanged_probs"] = [mp.nstr(p, 12) for p in probs(2)]
out = {"predicates": R, "values": V, "command": "python3 acr_check_appendix.py", "versions": [sys.version.split()[0], np.__version__, mp.__version__]}
open("acr_check_appendix_result.json", "x").write(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
sys.exit(0 if R["A1p"] and not R["A2p_equals_manuscript_to_5e-11"] else 1)
