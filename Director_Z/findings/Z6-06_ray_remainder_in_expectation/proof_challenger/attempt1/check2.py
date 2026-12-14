"""check2 = check.py with Phi in {Phi0/8,Phi0/32,Phi0/128}, 5 random symbols alternating diag(e^-ik,e^ik)C and S C S C2 (S=diag(e^-ik,e^ik)). Same predicates.
Z6-06 proof challenger, attempt 1. Numerical test of steps 0-10 of PROOF_AS_REPORTED.md.

Usage: python3 check.py <result_file> <seed>

Predicates fixed before the first run (ratio = measured / claimed bound; a predicate PASSES if worst ratio <= 1 + tol,
tol = 1e-3, basis: finite-difference error of the constants, measured as the change of K1, K2 between grid sizes,
printed). Identities pass if max abs error <= 1e-9 (basis: double precision with t <= 2000 products).
 Q0  hypothesis: gap g > 0.5 for random symbols (count tried/qualified); example has g = sqrt 2.
 Q1  K1 <= sup||U'||/g                         (step 0)
 Q2  <u_x(k_s)|w_{s-1}> = conj(lam_x(k_s)) <u_x(k_s)|w_s>  identity    (step 2)
 Q3  rho computed from definition = E1 right side   identity          (step 2)
 Q4  V_ba = i(conj(lb) la - 1) M_ba  (finite diff, tol 1e-5 abs)       (step 3)
 Q5  |f_s - f_{s-1}| <= L_f Phi ; |c_s - c_{s-1}| <= L_c Phi ; |f|<=2K1; |c|<=K1/g   (steps 3,5)
 Q6  (alpha,beta)_s = diag(la,lb) O_s (alpha,beta)_{s-1} identity; |O_xx-1|<=K1 Phi; |O_xy|<=K1 Phi;
     |O_ba - Phi M_ba(k_s)| <= K2 Phi^2/2                               (step 4)
 Q7  e_s := gamma_s - lb O_bb gamma_{s-1}: |e_s| <= C1 Phi^2; |gamma_s|<=Phi Gamma; |beta_s|<=Phi B   (step 5)
 Q8  Re(f conj c) = 0 identity                                           (step 6)
 Q9  eps_s := zeta_s - m_s zeta_{s-1}: |eps_s| <= Phi^2 (C1+K1 Gamma); |1-m_s| >= g/2 (Phi<=Phi0);
     |m_{s+1}-m_s| <= L_m Phi                                            (step 7)
 Q10 |H_s| <= 4K1/g; |H_{s+1}-H_s| <= L_H Phi; |sum f_s zeta_s| <= Phi[...] of step 8           (step 8)
 Q11 |rho| <= Cb Phi (Phi<=Phi0)                                         (step 9)
 Q12 |rho| <= 2T sup||U'|| Phi/Phi0^2 for Phi > Phi0 (tested at Phi = 1.5 Phi0, 3 Phi0)     (step 10)
"""
import sys, numpy as np

out_path, seed = sys.argv[1], int(sys.argv[2])
rng = np.random.default_rng(seed)
TOL = 1e-3

def haar(n=2):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z); d = np.diag(r); return q * (d / abs(d))

def ex(k):
    return 2 ** -0.5 * np.array([[np.exp(-1j*k), np.exp(-1j*k)], [np.exp(1j*k), -np.exp(1j*k)]])

def mk_diag(C):
    return lambda k: np.diag([np.exp(-1j*k), np.exp(1j*k)]) @ C

def eig_matched(Uk, prev):
    w, v = np.linalg.eig(Uk)
    v = v / np.linalg.norm(v, axis=0)
    if prev is None:
        order = np.argsort(np.angle(w)); return w[order], v[:, order]
    if abs(np.vdot(prev[:, 0], v[:, 0])) >= abs(np.vdot(prev[:, 0], v[:, 1])):
        return w, v
    return w[::-1], v[:, ::-1]

def constants(U, N):
    ks = np.linspace(0, 2*np.pi, N + 1)[:-1]; h = ks[1] - ks[0]
    # eigen data along a continuous path over [-h, 2pi+h]
    kk = np.concatenate([[ks[0]-h], ks, [ks[-1]+h, ks[-1]+2*h]])
    lam = []; P = []; prev = None
    for k in kk:
        w, v = eig_matched(U(k), prev); prev = v
        lam.append(w); P.append([np.outer(v[:, j], v[:, j].conj()) for j in range(2)])
    lam = np.array(lam); P = np.array(P)  # P[i, a]
    g = np.min(abs(lam[:, 0] - lam[:, 1]))
    Pd = (P[2:] - P[:-2]) / (2*h)  # at kk[1:-1]
    K1 = max(np.linalg.norm(Pd[i, a], 2) for i in range(len(Pd)) for a in range(2))
    LipPd = max(np.linalg.norm(Pd[i+1, a] - Pd[i, a], 2) / h for i in range(len(Pd)-1) for a in range(2))
    K2 = LipPd + K1**2
    om = -np.unwrap(np.angle(lam), axis=0)
    v = (om[2:] - om[:-2]) / (2*h)
    vm = np.max(abs(v)); Dv = np.max(abs(v[:, 0] - v[:, 1]))
    Ud = max(np.linalg.norm((U(k+1e-6) - U(k-1e-6))/2e-6, 2) for k in ks)
    return dict(g=g, K1=K1, K2=K2, vm=vm, Dv=Dv, supUd=Ud)

def derived(c, T):
    g, K1, K2, vm, Dv = c['g'], c['K1'], c['K2'], c['vm'], c['Dv']
    Lc = (vm*K1 + K1**2 + K2)/g + 2*vm*K1/g**2
    C1 = K2/2 + 3*K1**2/g + Lc
    Gam = K1/g + C1*T; B = 2*K1/g + C1*T
    Lf = Dv*K1 + 2*(K1**2 + K2); Lm = Dv + 4*K1; LH = 2*Lf/g + 8*K1*Lm/g**2
    S8 = 8*K1*Gam/g + T*LH*Gam + 4*T*K1*(C1 + K1*Gam)/g + 4*K1*Gam
    Cb = T*B**2*Dv + 2*S8
    return dict(Lc=Lc, C1=C1, Gam=Gam, B=B, Lf=Lf, Lm=Lm, LH=LH, S8=S8, Cb=Cb, Phi0=g/(4*K1))

def proj(U, k, ref):
    w, v = eig_matched(U(k), ref); return w, v

def run_path(U, c, d, k, a, Phi, T, nsub, R):
    """Parallel-transport gauge from k along k_s = k - s Phi."""
    t = int(np.floor(T/Phi + 1e-12))
    w0, v0 = eig_matched(U(k), None)
    if a == 1: w0, v0 = w0[::-1], v0[:, ::-1]
    u = v0.copy()  # columns u_a, u_b
    us = [u.copy()]; lams = [w0.copy()]
    hh = Phi / nsub; kc = k
    for s in range(1, t + 2):
        for j in range(nsub):
            kc = k - (s-1)*Phi - (j+1)*hh
            w, v = eig_matched(U(kc), u)
            for x in range(2):
                Px = np.outer(v[:, x], v[:, x].conj())
                y = Px @ u[:, x]; u[:, x] = y / np.linalg.norm(y)
        us.append(u.copy()); lams.append(w.copy())
    def Mba_at(s):
        ks = k - s*Phi; e = 1e-5
        _, vp = eig_matched(U(ks+e), us[s]); _, vm_ = eig_matched(U(ks-e), us[s])
        Pp = np.outer(vp[:, 0], vp[:, 0].conj()); Pm = np.outer(vm_[:, 0], vm_[:, 0].conj())
        return np.vdot(us[s][:, 1], ((Pp - Pm)/(2*e)) @ us[s][:, 0])
    Mba = np.array([Mba_at(s) for s in range(t + 2)])
    la = np.array([l[0] for l in lams]); lb = np.array([l[1] for l in lams])
    f = 1j*(1 - la.conj()*lb)*Mba
    cc = lb*Mba/(la - lb)
    # walk
    wv = us[0][:, 0].copy(); al = [1+0j]; be = [0j]; rho_def = 0.0; rho_E1 = 0.0
    for s in range(1, t + 1):
        ks = k - s*Phi
        Uk = U(ks); Vk = Uk.conj().T @ (1j*(U(ks+1e-6) - U(ks-1e-6))/2e-6)
        wn = Uk @ wv
        for x in range(2):
            lhs = np.vdot(us[s][:, x], wv); rhs = lams[s][x].conj()*np.vdot(us[s][:, x], wn)
            R['Q2_identity'] = max(R.get('Q2_identity', 0), abs(lhs - rhs))
        # v_a(k_s) from definition v_a = <u_a|V u_a>
        va = np.vdot(us[s][:, 0], Vk @ us[s][:, 0]).real; vb = np.vdot(us[s][:, 1], Vk @ us[s][:, 1]).real
        rho_def += np.vdot(wv, Vk @ wv).real - va
        A = np.vdot(us[s][:, 0], wn); Bt = np.vdot(us[s][:, 1], wn)
        rho_E1 += abs(Bt)**2*(vb - va) + 2*(f[s]*A*Bt.conj()).real
        Vba = np.vdot(us[s][:, 1], Vk @ us[s][:, 0])
        R['Q4_Vba_abs'] = max(R.get('Q4_Vba_abs', 0), abs(Vba - 1j*(lb[s].conj()*la[s] - 1)*Mba[s]))
        al.append(A); be.append(Bt); wv = wn
    R['Q3_E1_identity'] = max(R.get('Q3_E1_identity', 0), abs(rho_def - rho_E1))
    al = np.array(al); be = np.array(be)
    def upd(key, val): R[key] = max(R.get(key, 0), val)
    for s in range(1, t + 1):
        upd('Q5_Lipf', abs(f[s]-f[s-1])/(d['Lf']*Phi)); upd('Q5_Lipc', abs(cc[s]-cc[s-1])/(d['Lc']*Phi))
        upd('Q5_|f|/2K1', abs(f[s])/(2*c['K1'])); upd('Q5_|c|/(K1/g)', abs(cc[s])/(c['K1']/c['g']))
        upd('Q8_Re(f conj c)', abs((f[s]*cc[s].conj()).real))
    O = []
    for s in range(1, t + 2):
        Os = np.array([[np.vdot(us[s][:, x], us[s-1][:, y]) for y in range(2)] for x in range(2)])
        O.append(Os)
        upd('Q6_Oxx', max(abs(Os[0, 0]-1), abs(Os[1, 1]-1))/(c['K1']*Phi))
        upd('Q6_Oxy', max(abs(Os[0, 1]), abs(Os[1, 0]))/(c['K1']*Phi))
        upd('Q6_Oba-PhiM', abs(Os[1, 0]-Phi*Mba[s])/(c['K2']*Phi**2/2))
        if s <= t:
            pred = np.diag([la[s], lb[s]]) @ Os @ np.array([al[s-1], be[s-1]])
            upd('Q6_recursion_identity', np.max(abs(pred - np.array([al[s], be[s]]))))
    O = [None] + O
    gam = be - Phi*cc[:t+1]*al
    zeta = al*gam.conj()
    m = np.array([np.nan] + [la[s]*lb[s].conj()*O[s][0, 0]*O[s][1, 1].conj() for s in range(1, t + 2)])
    # m_{t+1} needs al etc only through O; fine
    for s in range(1, t + 1):
        e = gam[s] - lb[s]*O[s][1, 1]*gam[s-1]
        upd('Q7_e/C1Phi2', abs(e)/(d['C1']*Phi**2))
        upd('Q7_gamma/PhiGamma', abs(gam[s])/(Phi*d['Gam'])); upd('Q7_beta/PhiB', abs(be[s])/(Phi*d['B']))
        eps = zeta[s] - m[s]*zeta[s-1]
        upd('Q9_eps', abs(eps)/(Phi**2*(d['C1']+c['K1']*d['Gam'])))
        upd('Q9_(g/2)/|1-m|', (c['g']/2)/abs(1-m[s]))
        upd('Q9_dm', abs(m[s+1]-m[s])/(d['Lm']*Phi))
    H = np.array([np.nan] + [f[s-1]/(m[s]-1) for s in range(1, t + 2)])
    for s in range(1, t + 1):
        upd('Q10_|H|', abs(H[s])/(4*c['K1']/c['g'])); upd('Q10_dH', abs(H[s+1]-H[s])/(d['LH']*Phi))
    sfz = abs(np.sum(f[1:t+1]*zeta[1:t+1]))
    upd('Q10_sum', sfz/(Phi*d['S8']))
    off = 2*np.sum((f[1:t+1]*al[1:t+1]*be[1:t+1].conj()).real)
    off2 = 2*np.sum((f[1:t+1]*zeta[1:t+1]).real)
    upd('Q8_offdiag_identity', abs(off - off2))
    return rho_def, t

def main():
    T = 2.0
    syms = [('example', ex)]
    tried = 0
    while len(syms) < 6:
        tried += 1; C = haar(); C2 = haar(); U = mk_diag(C) if tried % 2 else (lambda C, C2: (lambda k: np.diag([np.exp(-1j*k), np.exp(1j*k)]) @ C @ np.diag([np.exp(-1j*k), np.exp(1j*k)]) @ C2))(C, C2)
        ks = np.linspace(0, 2*np.pi, 400)
        gg = min(abs(np.diff(np.linalg.eigvals(U(k)))[0]) for k in ks)
        if gg > 0.5: syms.append((f'diagC#{tried}', U))
    lines = [f'seed {seed}; random symbols tried {tried}, qualified (gap>0.5 on 400-pt grid) {len(syms)-1}; T={T}']
    allR = {}
    for name, U in syms:
        c = constants(U, 4000); c2 = constants(U, 8000)
        lines.append(f'{name}: ' + ' '.join(f'{k}={v:.5g}' for k, v in c.items()) +
                     f' | N=8000: K1={c2["K1"]:.5g} K2={c2["K2"]:.5g}')
        # use the larger of the two grids' constants (conservative toward the claim? no: use max, report)
        for kk in ('K1', 'K2', 'vm', 'Dv'): c[kk] = max(c[kk], c2[kk])
        c['g'] = min(c['g'], c2['g'])
        d = derived(c, T)
        lines.append('   derived: ' + ' '.join(f'{k}={v:.5g}' for k, v in d.items()))
        lines.append(f'   Q1 K1/(supU\'/g) = {c["K1"]/(c["supUd"]/c["g"]):.5f}')
        R = {}
        Phis = [d['Phi0']/8, d['Phi0']/32, d['Phi0']/128]
        Phis = [p for p in Phis if T/p <= 1500] or [T/1500]
        for Phi in Phis:
            rmax = 0
            for k in rng.uniform(0, 2*np.pi, 3):
                for a in (0, 1):
                    rho, t = run_path(U, c, d, k, a, Phi, T, 20, R)
                    # also every intermediate t: rho_t for t'<t equals partial sums; test final t only, plus t'=t//2
                    rmax = max(rmax, abs(rho))
                    rho2, _ = run_path(U, c, d, k, a, Phi, (t//2)*Phi + 1e-12, 20, {})
                    rmax = max(rmax, abs(rho2))
            R['Q11_rho/CbPhi'] = max(R.get('Q11_rho/CbPhi', 0), rmax/(d['Cb']*Phi))
            lines.append(f'   Phi={Phi:.5g} (Phi/Phi0={Phi/d["Phi0"]:.3g}) max|rho|={rmax:.4g}  rho/Phi={rmax/Phi:.4g} Cb={d["Cb"]:.4g}')
        for fac in (1.5, 3.0):
            Phi = fac*d['Phi0']; rmax = 0
            if T/Phi > 1500: continue
            for k in rng.uniform(0, 2*np.pi, 3):
                for a in (0, 1):
                    rho, t = run_path(U, c, d, k, a, Phi, T, 20, {})
                    rmax = max(rmax, abs(rho))
            R['Q12'] = max(R.get('Q12', 0), rmax/(2*T*c['supUd']*Phi/d['Phi0']**2))
        for kk, v in sorted(R.items()):
            lines.append(f'   {kk}: {v:.4g}'); allR[kk] = max(allR.get(kk, 0), v)
    lines.append('WORST over symbols:')
    for kk, v in sorted(allR.items()):
        ident = 'identity' in kk or kk.startswith('Q8_Re') or kk.startswith('Q4')
        ok = (v <= 1e-9) if ('identity' in kk or kk.startswith('Q8_Re')) else ((v <= 1e-5) if kk.startswith('Q4') else (v <= 1 + TOL))
        lines.append(f'  {kk}: {v:.4g}  {"PASS" if ok else "FAIL"}')
    with open(out_path, 'x') as fh:
        fh.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

main()
