"""Check of the relayed Gemini Nano review, section 2 (first-order expansion near p = 2), from its own words.
Equation as relayed: |1 + u^2 e^{i theta}|^p = (1 + u^p)^2 - 2^p u^p, with delta = 2u^2(1 + cos theta) >= 0, so
|1 + u^2 e^{i theta}|^2 = (1 - u^2)^2 + delta. Claim: at p = 2 + eps, delta = eps D(u) + O(eps^2) with
D(u) = 2u^2(u^2 - 1) ln u - 4u^2 ln 2 - (1 - u^2)^2 ln|1 - u^2|.
Predicates, fixed before the first run:
 D1 symbolic: with L(p, delta) = ((1-u^2)^2 + delta)^(p/2) and R(p) = (1 + u^p)^2 - 2^p u^p, at delta = 0, p = 2 the
    equation holds identically in u, and the implicit derivative d delta/dp at (p, delta) = (2, 0) equals D(u)
    (sympy simplification of the difference to 0, for u in (0,1) and u > 1 separately via assumptions).
 D2 the zeros of D on u > 0, u != 1 are u = 0.3356717277 and u = 2.9791010604 to the printed 10 decimals (mpmath at
    50 digits, findroot from the stated values; compared by an exact half-unit window on the decimal string), and
    the sign is + outside [0.3357, 2.9791] and - inside (checked at u = 0.2, 0.5, 1.5, 2.5, 3.5 and near u = 1).
 D3 D(0.318204370570) = +0.01389981 and D(1.426370904913) = -4.18229678 to the printed 8 decimals (half-unit window).
 Not checked: G_4, G_5 and the slopes +0.11916657, +0.26889576 (N_p(4), N_p(5) are not defined in the relay).
"""
import sys, json
import sympy as sp
import mpmath as mp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
p, d = sp.symbols('p delta', real=True)
def d1(uassum):
    u = sp.Symbol('u', **uassum)
    L = ((1 - u**2)**2 + d)**(p/2); Rr = (1 + u**p)**2 - 2**p * u**p
    F = L - Rr
    at = sp.simplify(F.subs({p: 2, d: 0}))
    dd = -sp.diff(F, p) / sp.diff(F, d)
    val = dd.subs({p: 2, d: 0})
    D = 2*u**2*(u**2 - 1)*sp.log(u) - 4*u**2*sp.log(2) - (1 - u**2)**2*sp.log(sp.Abs(1 - u**2))
    diff = sp.simplify(sp.expand_log(sp.simplify(val - D), force=True))
    return at == 0, diff == 0, str(diff)
r1 = d1(dict(positive=True))
R['D1_detail'] = r1
# u in (0,1) and u > 1 are both covered by u positive with Abs kept; if simplify fails, check numerically-free by
# substituting rational sample points exactly is not possible (logs); record the symbolic outcome as is.
R['D1'] = bool(r1[0] and r1[1])
mp.mp.dps = 50
def Dm(u): return 2*u**2*(u**2-1)*mp.log(u) - 4*u**2*mp.log(2) - (1-u**2)**2*mp.log(abs(1-u**2))
def win(x, s):
    q = mp.mpf(s); h = mp.mpf(10) ** (-(len(s.split('.')[1]))) / 2
    return abs(x - q) <= h
z1 = mp.findroot(Dm, mp.mpf('0.3356717277')); z2 = mp.findroot(Dm, mp.mpf('2.9791010604'))
signs = {str(x): int(mp.sign(Dm(mp.mpf(x)))) for x in ('0.2', '0.5', '0.99', '1.01', '1.5', '2.5', '3.5')}
R['D2_roots'] = [mp.nstr(z1, 15), mp.nstr(z2, 15)]; R['D2_signs'] = signs
R['D2'] = bool(win(z1, '0.3356717277') and win(z2, '2.9791010604') and signs == {'0.2': 1, '0.5': -1, '0.99': -1, '1.01': -1, '1.5': -1, '2.5': -1, '3.5': 1})
a = Dm(mp.mpf('0.318204370570')); b = Dm(mp.mpf('1.426370904913'))
R['D3_values'] = [mp.nstr(a, 15), mp.nstr(b, 15)]
R['D3'] = bool(win(a, '0.01389981') and win(b, '-4.18229678'))
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
