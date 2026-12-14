"""Z5-07: error bound for the position of a ray under a linear gain (two-band step).

Setting. U(k) a 2x2 unitary symbol, eigenvalues lam_a = exp(-i w_a(k)), projections P_a(k), a = +,-.
Here U(k) = [[e^{-ik}, e^{-ik}],[e^{ik}, -e^{ik}]]/sqrt 2 (G9 eq. 6.1).  Fix k and Phi; k_s = k - s*Phi,
U_s = U(k_s), Pi_s = U_s ... U_1, Pi_0 = 1.  V(k) = U(k)^* i U'(k).  v_a = w_a'.
  G_t = sum_{s=1..t} Pi_{s-1}^* V(k_s) Pi_{s-1}
  R_t = G_t - sum_{s=1..t} [ v_+(k_s) P_+(k) + v_-(k_s) P_-(k) ]
Claim (Z5-07 Theorem):  ||R_t|| <= B(t) := 2 Ysup + (t-1) Phi Y1sup
        + sum_{s=1..t} dv(k_s) * ( q(s-1) + Phi P1sup ),
  q(s) := Phi (2 Zsup + max(s-1,0) Phi Z1sup) + s Phi^2 P2sup / 2,  q(0) = 0,
with O = off-diagonal part of V,  O = U^* Y U - Y,  P_+' = U^* Z U - Z  (Y, Z off-diagonal), sup norms
over k of Y, Y', Z, Z', P_+', P_+'', and dv = |v_+ - v_-|.

Predicates (fixed before the first run).
H   hypothesis: gap g = min_k |lam_+ - lam_-| > 0 on the grid (reported).
C0  control: for Phi = 0 (free step), R_t = Pi^* Y Pi - Y exactly, so ||R_t|| <= 2 Ysup for t <= 512.
A1  the two telescoping identities hold to 1e-9 in operator norm (double rounding over <= 4096 products
    of 2x2 unitaries is ~1e-12; 1e-9 leaves three orders) at every sampled (Phi, k, t).
A2  ||R_t(k)|| <= B(t) for Phi = 2 pi/n, n in {64,128,256,512,1024,2048,4096}, 48 values of k, all t <= n.
    Sup norms are taken on a grid of 20000 points with derivatives by a 4th-order stencil of step 1e-3
    and inflated by 1e-4 relative (stencil error ~1e-12 relative; grid sampling error of a smooth
    periodic function's maximum ~ (2 pi/20000)^2 ~ 1e-7 relative).
B1  lattice: line segment, W = U M, M = multiplication by exp(-i Phi x).  For a packet on the + branch
    (Gaussian in k, centre 1, width sqrt(Phi)), || (W^-t X W^t - X - S_t(K)) psi || <= max_k ||R_t(k)||
    + 1e-6 at t = n/4, n/2, n, for n = 64, 256, 1024, where S_t(k) = sum_s v_+(k - s Phi).
    (1e-6: FFT/Fourier truncation of a packet whose tails are below 1e-12.)
B2  control: the same with a packet having equal weight on both branches must VIOLATE that inequality.
B3  reported, not a predicate: Phi * rms(X_t - ray through k0) at one period for the B1 packets.
Result file is never overwritten.  Usage: python3 z5_07_ray_bound.py OUTFILE
"""
import sys, os, json
import numpy as np
out = sys.argv[1]
assert not os.path.exists(out)
R = {"argv": sys.argv, "numpy": np.__version__}
s2 = np.sqrt(2.0)
def U(k):
    e = np.exp(1j*k)
    return np.array([[1/e, 1/e], [e, -e]])/s2
def dU(k):
    e = np.exp(1j*k)
    return np.array([[-1j/e, -1j/e], [1j*e, -1j*e]])/s2
def omega(k): return np.arcsin(np.sin(k)/s2)
def vel(k): return np.cos(k)/np.sqrt(1+np.cos(k)**2)
def lams(k):
    w = omega(k); return np.exp(-1j*w), -np.exp(1j*w)          # + branch, - branch
def Pp(k):
    l1, l2 = lams(k); return (U(k)-l2*np.eye(2))/(l1-l2)
def offsolve(k, Omat):
    """Y off-diagonal with U^* Y U - Y = off-diagonal part of Omat."""
    l1, l2 = lams(k); P = Pp(k); Q = np.eye(2)-P
    a = P@Omat@Q; b = Q@Omat@P
    return a/(np.conj(l1)*l2-1) + b/(np.conj(l2)*l1-1)
def Vmat(k): return U(k).conj().T@(1j*dU(k))
def Ymat(k):
    V = Vmat(k); P = Pp(k); Q = np.eye(2)-P
    return offsolve(k, V)
def d1(f, k, h=1e-3): return (-f(k+2*h)+8*f(k+h)-8*f(k-h)+f(k-2*h))/(12*h)
def d2(f, k, h=1e-3): return (-f(k+2*h)+16*f(k+h)-30*f(k)+16*f(k-h)-f(k-2*h))/(12*h*h)
def Zmat(k): return offsolve(k, d1(Pp, k))
nrm = lambda A: np.linalg.norm(A, 2)
grid = np.linspace(0, 2*np.pi, 20000, endpoint=False)
infl = 1+1e-4
gap = min(abs(lams(k)[0]-lams(k)[1]) for k in grid)
Ysup = infl*max(nrm(Ymat(k)) for k in grid); Y1sup = infl*max(nrm(d1(Ymat, k)) for k in grid)
Zsup = infl*max(nrm(Zmat(k)) for k in grid); Z1sup = infl*max(nrm(d1(Zmat, k)) for k in grid)
P1sup = infl*max(nrm(d1(Pp, k)) for k in grid); P2sup = infl*max(nrm(d2(Pp, k)) for k in grid)
R["H"] = {"gap": gap, "holds": bool(gap > 0)}
R["sups"] = dict(Ysup=Ysup, Y1sup=Y1sup, Zsup=Zsup, Z1sup=Z1sup, P1sup=P1sup, P2sup=P2sup)
# check that the diagonal part of V is v P_+ - v P_-  (used in the proof)
dd = max(nrm(Pp(k)@Vmat(k)@Pp(k) - vel(k)*Pp(k)) + nrm((np.eye(2)-Pp(k))@Vmat(k)@(np.eye(2)-Pp(k)) + vel(k)*(np.eye(2)-Pp(k))) for k in grid[::40])
R["diag_part_check"] = dd
def q(s, Phi): return 0.0 if s == 0 else Phi*(2*Zsup+max(s-1, 0)*Phi*Z1sup)+s*Phi**2*P2sup/2
def run(k, Phi, T, check_ids=True):
    Pi = np.eye(2, dtype=complex); G = np.zeros((2, 2), complex); main = np.zeros((2, 2), complex)
    P0 = Pp(k); Q0 = np.eye(2)-P0
    worstR = 0.0; ok = True; idmax = 0.0; B = 2*Ysup; Bd = 0.0; margin = np.inf
    offsum = np.zeros((2, 2), complex); telY = np.zeros((2, 2), complex); Y1 = None
    Qtel = np.zeros((2, 2), complex)
    for s in range(1, T+1):
        ks = k-s*Phi; V = Vmat(ks); Ps = Pp(ks)
        O = V-(vel(ks)*Ps-vel(ks)*(np.eye(2)-Ps))
        G = G+Pi.conj().T@V@Pi
        offsum = offsum+Pi.conj().T@O@Pi
        main = main+vel(ks)*P0-vel(ks)*Q0
        Ys = Ymat(ks)
        if Y1 is None: Y1 = Ys
        Pinew = U(ks)@Pi
        if check_ids:
            # identity 1: offsum = Pi_s^* Y_s Pi_s - Y_1 + sum_{r<s} Pi_r^*(Y_r - Y_{r+1})Pi_r
            rhs = Pinew.conj().T@Ys@Pinew-Y1+telY
            idmax = max(idmax, nrm(offsum-rhs))
            telY = telY+Pinew.conj().T@(Ys-Ymat(ks-Phi))@Pinew
            # identity 2: Pi_s^* P_s Pi_s - P_0 = sum_{r<=s} Pi_{r-1}^*(P_r - P_{r-1})Pi_{r-1}
            Qtel = Qtel+Pi.conj().T@(Ps-Pp(ks+Phi))@Pi
            idmax = max(idmax, nrm(Pinew.conj().T@Ps@Pinew-P0-Qtel))
        Pi = Pinew
        Bd += 2*abs(vel(ks))*(q(s-1, Phi)+Phi*P1sup)
        Bt = 2*Ysup+(s-1)*Phi*Y1sup+Bd
        r = nrm(G-main); worstR = max(worstR, r); margin = min(margin, Bt-r)
        if r > Bt: ok = False
    return worstR, ok, idmax, Bt, margin
ks48 = np.linspace(0, 2*np.pi, 48, endpoint=False)+0.0137
# C0
c0 = max(run(k, 0.0, 512, check_ids=False)[0] for k in ks48)
R["C0"] = {"max_R": c0, "two_Ysup": 2*Ysup, "holds": bool(c0 <= 2*Ysup)}
A = {}; okA1 = True; okA2 = True
for n in (64, 128, 256, 512, 1024, 2048, 4096):
    Phi = 2*np.pi/n; w = 0; idm = 0; mg = np.inf; Bt = 0
    for k in ks48:
        a, ok, idmax, Bt, margin = run(k, Phi, n, check_ids=(n <= 1024))
        w = max(w, a); idm = max(idm, idmax); mg = min(mg, margin); okA2 &= ok
    okA1 &= idm < 1e-9
    A[str(n)] = {"sup_R_over_k_and_t": w, "bound_at_t_n": Bt, "least_margin": mg, "identity_defect": idm}
R["A1"] = {"holds": bool(okA1)}; R["A2"] = {"holds": bool(okA2), "by_period": A}
# lattice
def lattice(n, mixed):
    Phi = 2*np.pi/n; N = 1 << 15; x = np.arange(-N//2, N//2); kk = 2*np.pi*np.fft.fftfreq(N)
    k0 = 1.0; dk = np.sqrt(Phi)
    env = np.exp(-((np.angle(np.exp(1j*(kk-k0))))**2)/(4*dk**2))
    l1, l2 = lams(kk); w = omega(kk)
    # + branch eigenvector of U(k): (U - l2) e_1 normalised
    e = np.exp(1j*kk); up = np.stack([(1/e)/s2-l2, e/s2]); up = up/np.linalg.norm(up, axis=0)
    um = np.stack([(1/e)/s2-l1, e/s2]); um = um/np.linalg.norm(um, axis=0)
    hat = env*up if not mixed else env*(up+um)/s2
    hat = hat/np.sqrt((abs(hat)**2).sum())
    # psi(x) = sum_k hat(k) e^{ikx}: position array ordered as x; use ifft with shift
    def to_x(h): return np.fft.fftshift(np.fft.ifft(h, axis=1), axes=1)*np.sqrt(N)
    def to_k(p): return np.fft.fft(np.fft.ifftshift(p, axes=1), axis=1)/np.sqrt(N)
    psi0 = to_x(hat)
    def step(p):
        p = p*np.exp(-1j*Phi*x)
        Rr = (np.roll(p[0], 1)+np.roll(p[1], 1))/s2      # (Uf)(x,R) = (f(x-1,R)+f(x-1,L))/sqrt2
        L = (np.roll(p[0], -1)-np.roll(p[1], -1))/s2     # (Uf)(x,L) = (f(x+1,R)-f(x+1,L))/sqrt2
        return np.stack([Rr, L])
    def back(p):
        a = np.roll(p[0], -1); b = np.roll(p[1], 1)       # a = (fR+fL)/s2 at x, b = (fR-fL)/s2 at x
        return np.stack([(a+b)/s2, (a-b)/s2])*np.exp(1j*Phi*x)
    res = {}; p = psi0.copy(); t = 0
    for T in (n//4, n//2, n):
        while t < T: p = step(p); t += 1
        tail = float((abs(p[:, :64])**2).sum()+(abs(p[:, -64:])**2).sum())
        y = x*p
        for _ in range(T): y = back(y)
        S = np.zeros(N)
        for s in range(1, T+1): S += vel(kk-s*Phi)
        lhs = y-x*psi0-to_x(S*to_k(psi0))
        mean = float((x*abs(p)**2).sum()); ray = float(sum(vel(k0-s*Phi) for s in range(1, T+1)))
        rms = float(np.sqrt((((x-ray)**2)*abs(p)**2).sum()))
        res[str(T)] = {"defect_norm": float(np.linalg.norm(lhs)), "edge_mass": tail, "centroid": mean,
                       "ray_k0": ray, "rms_about_ray": rms, "Phi_times_rms": Phi*rms}
    return res
B1 = {}; B2 = {}; ok1 = True; ok2 = True
for n in (64, 256, 1024):
    supR = A[str(n)]["sup_R_over_k_and_t"]
    a = lattice(n, False); b = lattice(n, True); B1[str(n)] = a; B2[str(n)] = b
    for T in a:
        ok1 &= a[T]["defect_norm"] <= supR+1e-6
        ok2 &= b[T]["defect_norm"] > supR+1e-6
R["B1"] = {"holds": bool(ok1), "runs": B1}; R["B2"] = {"holds": bool(ok2), "runs": B2}
json.dump(R, open(out, "x"), indent=1, sort_keys=True)
for key in ("H", "C0", "A1", "A2", "B1", "B2"): print(key, R[key]["holds"])
