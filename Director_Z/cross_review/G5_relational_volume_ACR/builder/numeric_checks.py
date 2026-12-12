"""numeric_checks.py (builder, acrG5). numpy/scipy. Deterministic (no random draws; seed 20261113 set for form).
Command:  python3 numeric_checks.py         (no arguments)
Result file: numeric_results.json, mode 'x'.

Conventions: psi(x,t)=(2pi)^(-1/2) int g(k) exp(ikx - i t omega) dk, omega=sqrt(k^2+M), M = mu^2-|s|^2 fixed per fibre
(a fibre = fixed shear momentum; bounds of Theorem D hold fibrewise and integrate over s). x measured from origin 0.
Strict/non-strict: events are evaluated on a grid; "<" and "<=" differ by at most one grid cell (dx reported).

Theorem D bound (to be tested, not assumed):  B(delta,t) = ((6*sigma0/delta + 54*kappa/(pi*delta^2))/t)^2,
 sigma0=||d_k g||, kappa=||(d_k v) g||, v=k/omega, d_k v = M/omega^3.

PREDICATES (fixed before first run)
D1 inner fibre M=0.75, g = bump on |k|<0.4. Hypothesis tested first: v1=max|v| on support < 3/4.
   For each t in T=[25,50,100,200,400,800,1600]: P{|x|>=0.75 t} <= B(0.75-v1,t). Report how many t have B<1 (non-vacuous).
D2 flat-type fibre M=-1 (mu=0,|s|=1), g = bump on k in (2,3). Hypothesis: support inside cone k>1, v2=min|v|>3/4.
   For each t in T: P{|x|<=0.75 t} <= B(v2-0.75,t).
E1 mixture weight w=0.3 on the inner fibre state, 0.7 on the flat-type fibre state. Hypothesis: v1<1<v2.
   For each t in T: |P{|x|<t} - w| <= w*B(1-v1,t) + (1-w)*B(v2-1,t).
E2 MEASUREMENT ONLY (no predicate): inner fibre M=0.75 with Gaussian g ~ exp(-k^2/2) (v not bounded away from 1): P{|x|<t} at T.
D3 MEASUREMENT ONLY: quadrature values of a1=(1/2pi)int|xi||G|, a2=(1/2pi)int xi^2|G| for the C^2 spline cut-off
   (delta=1/4, plateau 1/2) against the proved bounds 6/delta=24 and 108/(pi delta^2)=550.04.  Check: a1<=24, a2<=550.04.
A4 position-angle witness, n=2, mu=2. Shear amplitude g(s)=a(r) - i b0(r) e^{i theta}, a=r^4(1-r^2)^4, b0=r^5(1-r^2)^4 on r<1
   (times any k-factor supported in k>1, a spectator). Jg(r')=g(sqrt(r'^2-4)). c(g)=E[cos(angle of y)] =
   int A B0 rho drho / int (A^2+B0^2) rho drho with A=H_0[a], B0=H_1[b0] (Hankel).
   Hypothesis/control tested first: Parseval relative error |int(A^2+B0^2)rho drho - int(a^2+b0^2) r dr|/norm =: e for both states.
   Predicate: |c(g)-c(Jg)| > 100*max(e).  (basis for 100: separation is measured in units of the quadrature control error.)
"""
import json, numpy as np
from scipy.special import jv
np.random.seed(20261113)
res = {}
N = 2**17; dk = 0.00025; k = (np.arange(N)-N//2)*dk; k0 = k[0]
L = 2*np.pi/dk; dx = L/N; x0 = -L/2; xg = x0+np.arange(N)*dx
res['grid'] = dict(N=N, dk=dk, L=L, dx=dx)
T = [25, 50, 100, 200, 400, 800, 1600]

def bump(k, c, h):
    u = (k-c)/h; g = np.zeros_like(k); dg = np.zeros_like(k)
    m = np.abs(u) < 1
    g[m] = np.exp(-1/(1-u[m]**2)); dg[m] = g[m]*(-2*u[m]/(1-u[m]**2)**2)/h
    nrm = np.sqrt(np.sum(g**2)*dk)
    return g/nrm, dg/nrm

def dens(g, M, t):
    om = np.sqrt(np.where(g != 0, k**2+M, 1.0))
    arr = g*np.exp(-1j*t*om)*np.exp(1j*np.arange(N)*dk*x0)
    psi = dk/np.sqrt(2*np.pi)*N*np.fft.ifft(arr)
    return np.abs(psi)**2*dx

def consts(g, dg, M):
    m = g != 0
    om = np.sqrt(k[m]**2+M); v = k[m]/om
    return dict(sigma0=float(np.sqrt(np.sum(dg**2)*dk)), kappa=float(np.sqrt(np.sum((M/om**3*g[m])**2)*dk)),
                vmin=float(np.min(np.abs(v))), vmax=float(np.max(np.abs(v))), kmin=float(k[m].min()), kmax=float(k[m].max()))
B = lambda c, d, t: ((6*c['sigma0']/d + 54*c['kappa']/(np.pi*d**2))/t)**2

gi, dgi = bump(k, 0.0, 0.4); ci = consts(gi, dgi, 0.75)
go, dgo = bump(k, 2.5, 0.5); co = consts(go, dgo, -1.0)
res['inner_consts'] = ci; res['flat_consts'] = co
res['D1_hypothesis'] = ci['vmax'] < 0.75
res['D2_hypothesis'] = (co['kmin'] > 1.0) and (co['vmin'] > 0.75)
res['E1_hypothesis'] = ci['vmax'] < 1 < co['vmin']
w = 0.3; rows = []
for t in T:
    pi_ = dens(gi, 0.75, t); po = dens(go, -1.0, t)
    row = dict(t=t, norm_in=float(pi_.sum()), norm_out=float(po.sum()),
               P_in_out075=float(pi_[np.abs(xg) >= 0.75*t].sum()), B_in_075=float(B(ci, 0.75-ci['vmax'], t)),
               P_flat_in075=float(po[np.abs(xg) <= 0.75*t].sum()), B_flat_075=float(B(co, co['vmin']-0.75, t)),
               P_mix_lt_t=float(w*pi_[np.abs(xg) < t].sum()+(1-w)*po[np.abs(xg) < t].sum()),
               B_mix=float(w*B(ci, 1-ci['vmax'], t)+(1-w)*B(co, co['vmin']-1, t)))
    row['D1'] = row['P_in_out075'] <= row['B_in_075']; row['D2'] = row['P_flat_in075'] <= row['B_flat_075']
    row['E1'] = abs(row['P_mix_lt_t']-w) <= row['B_mix']
    rows.append(row)
res['rows'] = rows
res['D1'] = res['D1_hypothesis'] and all(r['D1'] for r in rows)
res['D2'] = res['D2_hypothesis'] and all(r['D2'] for r in rows)
res['E1'] = res['E1_hypothesis'] and all(r['E1'] for r in rows)
res['D1_nonvacuous_count'] = sum(r['B_in_075'] < 1 for r in rows)
res['D2_nonvacuous_count'] = sum(r['B_flat_075'] < 1 for r in rows)
res['E1_nonvacuous_count'] = sum(r['B_mix'] < min(w, 1-w) for r in rows)
res['tstar_quarter'] = dict(inner=2*(6*ci['sigma0']/(0.75-ci['vmax'])+54*ci['kappa']/(np.pi*(0.75-ci['vmax'])**2)),
                            flat=2*(6*co['sigma0']/(co['vmin']-0.75)+54*co['kappa']/(np.pi*(co['vmin']-0.75)**2)))
gg = np.exp(-k**2/2); gg /= np.sqrt(np.sum(gg**2)*dk)
res['E2_gaussian_inner_P_lt_t'] = {str(t): float(dens(gg, 0.75, t)[np.abs(xg) < t].sum()) for t in T}
# D3
delta = 0.25; h = delta/3; alpha = 0.5+delta/2
xi = np.linspace(1e-9, 4000, 4000001); dxi = xi[1]-xi[0]
G = np.abs(2*np.sin(alpha*xi)/xi)*np.abs(np.sinc(h*xi/2/np.pi))**3
a1 = 2*np.sum(xi*G)*dxi/(2*np.pi); a2 = 2*np.sum(xi**2*G)*dxi/(2*np.pi)
res['D3'] = dict(a1=float(a1), a2=float(a2), a1_bound=6/delta, a2_bound=108/(np.pi*delta**2), ok=bool(a1 <= 6/delta and a2 <= 108/(np.pi*delta**2)),
                 note='xi cut at 4000; integrand of a2 decays as xi^-2, omitted tail of a2 <= (1/pi)*(2/h)^3*2/4000')
# A4
mu = 2.0
nodes, wts = np.polynomial.legendre.leggauss(800)
rho = np.arange(0, 120.0001, 0.004)
def simpson(f):
    n = len(f); assert n % 2 == 1
    return (f[0]+f[-1]+4*f[1:-1:2].sum()+2*f[2:-1:2].sum())*(rho[1]-rho[0])/3
def angle_stat(lo, hi, prof):
    r = 0.5*(hi-lo)*nodes+0.5*(hi+lo); wr = 0.5*(hi-lo)*wts
    a, b0 = prof(r)
    A = np.zeros_like(rho); B0 = np.zeros_like(rho)
    for i in range(0, len(rho), 2000):
        rr = np.outer(rho[i:i+2000], r)
        A[i:i+2000] = jv(0, rr)@(a*r*wr); B0[i:i+2000] = jv(1, rr)@(b0*r*wr)
    nm = float(np.sum((a**2+b0**2)*r*wr)); nq = float(simpson((A**2+B0**2)*rho))
    return dict(c=float(simpson(A*B0*rho)/nq), norm_momentum=nm, norm_position=nq, parseval_rel_err=abs(nq-nm)/nm)
flat = lambda r: (r**4*(1-r**2)**4, r**5*(1-r**2)**4)
def mapped(rp):
    r = np.sqrt(rp**2-mu**2); return flat(r)
sf = angle_stat(0.0, 1.0, flat); sj = angle_stat(mu, np.sqrt(1+mu**2), mapped)
e = max(sf['parseval_rel_err'], sj['parseval_rel_err'])
res['A4'] = dict(flat=sf, mapped=sj, diff=abs(sf['c']-sj['c']), control_err=e,
                 norms_equal_rel=abs(sf['norm_momentum']-sj['norm_momentum'])/sf['norm_momentum'],
                 predicate=bool(abs(sf['c']-sj['c']) > 100*e))
res['all_predicates'] = bool(res['D1'] and res['D2'] and res['E1'] and res['D3']['ok'] and res['A4']['predicate'])
with open('numeric_results.json', 'x') as fh:
    json.dump(res, fh, indent=1, sort_keys=True)
print(json.dumps(res, indent=1, sort_keys=True))
