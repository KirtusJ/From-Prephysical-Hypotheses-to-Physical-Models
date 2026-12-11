"""Own challenger program for near_two.md. Predicates P1..P7 are fixed in notes.md before the first run.
Writes result file with mode 'x'. Usage: python3 -B chal.py <resultfile>"""
import sys
from mpmath import mp, mpf, log, chebyt, sqrt, diff, cos, sin, exp, mpc
mp.dps = 60

def bins(n, start):
    """terminal -> {deg_w: coefficient as (power of u)} ; unnormalized coin a=u,b=1,c=1,d=u*w"""
    state = {(0, start): {(0, 0): 1}}          # key (u-power, w-power) -> multiplicity
    for _ in range(n):
        new = {}
        for (site, rail), poly in state.items():
            for out, step in ((0, 1), (1, -1)):
                du, dw = (1, 0) if out == rail == 0 else (1, 1) if out == rail == 1 else (0, 0)
                tgt = new.setdefault((site + step, out), {})
                for (eu, ew), m in poly.items():
                    kk = (eu + du, ew + dw)
                    tgt[kk] = tgt.get(kk, 0) + m
        state = new
    return state

BINS = {(n, s): bins(n, s) for n in (3, 4, 5) for s in (0, 1)}

def cosine(p, u):
    s, k = u**p, u*u
    B = 1 + s*(s - (2**p - 2))
    if B <= 0:
        return None, B
    return (B**(2/p) - 1 - k*k)/(2*k), B

def N(p, u, n, start, x=None):
    if x is None:
        x, B = cosine(p, u)
        if x is None: return None
    s = u**p
    tot = 0
    for poly in BINS[(n, start)].values():
        g = 0
        items = list(poly.items())
        for (eu1, ew1), m1 in items:
            for (eu2, ew2), m2 in items:
                g += m1*m2*u**(eu1+eu2)*chebyt(abs(ew1-ew2), x)
        if g < 0: return None
        tot += g**(p/2) if g > 0 else 0
    return tot/(1+s)**n

def Ncomplex(p, u, n, start):
    x, B = cosine(p, u)
    if x is None or abs(x) > 1: return None
    w = mpc(x, sqrt(1-x*x)); sc = (1+u**p)**(-1/p)
    C = ((sc*u, sc), (sc, sc*u*w))   # C[out][in]
    st = {(0, start): mpc(1)}
    for _ in range(n):
        nw = {}
        for (site, rail), a in st.items():
            for out, step in ((0, 1), (1, -1)):
                nw[(site+step, out)] = nw.get((site+step, out), 0) + C[out][rail]*a
        st = nw
    return sum(abs(a)**p for a in st.values())

def physical(p, u):
    x, B = cosine(p, u)
    return x is not None and -1 <= x <= 1

OUTF = open(sys.argv[1], 'x')
def rec(*a):
    line = " ".join(str(z) for z in a); print(line); OUTF.write(line + "\n"); OUTF.flush()

# P1
bad = 0; cnt = 0
for p in (mpf('1.99'), mpf('2.01'), mpf('2.3'), mpf('1.6')):
    for u in (mpf('0.3'), mpf('0.5'), mpf('0.9'), mpf('1.2'), mpf('1.5'), mpf('2.5')):
        if not physical(p, u): continue
        for n in (4, 5):
            vals = [Ncomplex(p, u, n, s) for s in (0, 1)] + [N(p, u, n, s) for s in (0, 1)]
            cnt += 1
            if max(vals) - min(vals) > mpf(10)**-40: bad += 1
rec("P1 physical samples", cnt, "mismatches", bad, "PASS" if bad == 0 and cnt > 0 else "FAIL")

# P2/P3
import math
grid = [mpf(10)**(mpf(-6) + 12*mpf(i)/4000) for i in range(4001)]
for e in ('1e-2', '-1e-2', '1e-3', '-1e-3', '1e-4', '-1e-4'):
    p = 2 + mpf(e)
    vals = []
    for u in grid:
        vals.append(N(p, u, 4, 0) - 1 if physical(p, u) else None)
    nphys = sum(v is not None for v in vals)
    roots = []
    for i in range(len(grid)-1):
        a, b = vals[i], vals[i+1]
        if a is None or b is None: continue
        if a == 0 or a*b < 0:
            lo, hi = grid[i], grid[i+1]
            r = mp.findroot(lambda uu: N(p, uu, 4, 0) - 1, (lo, hi), solver='anderson')
            roots.append(r)
    rec("P2 eps", e, "physical grid points", nphys, "of", len(grid), "sign-change roots", [mp.nstr(r, 10) for r in roots])
    target = mpf('0.3182043705704') if mpf(e) > 0 else mpf('1.4263709049135')
    ok2 = len(roots) == 1 and abs(roots[0] - target) < mpf('0.01')
    rec("P2", "PASS" if ok2 else "FAIL")
    if roots:
        r = roots[0]
        ex = [N(p, r, 5, s) - 1 for s in (0, 1)]
        ex4 = [N(p, r, 4, s) - 1 for s in (0, 1)]
        slope = mpf('0.119166569207') if mpf(e) > 0 else mpf('0.268895764462')
        x, B = cosine(p, r)
        ok3 = all(z > 0 for z in ex) and abs(ex[0]/abs(mpf(e)) - slope) < 0.05*slope
        rec("P3 eps", e, "root", mp.nstr(r, 14), "cos", mp.nstr(x, 12), "delta=2(t+k)", mp.nstr(2*(x*r*r + r*r), 6),
            "N4-1 both", [mp.nstr(z, 5) for z in ex4], "N5-1 both", [mp.nstr(z, 10) for z in ex],
            "scaled", mp.nstr(ex[0]/abs(mpf(e)), 10), "PASS" if ok3 else "FAIL")

# P4: G4 sign changes on [1/32,32]
def G4(u):
    h = mpf(10)**-20
    a, b = N(2+h, u, 4, 0), N(2-h, u, 4, 0)
    if a is not None and b is not None: return (a-b)/(2*h)
    if a is not None: return (a-1)/h
    return (1-b)/h
mp.dps = 80
g = [mpf(32)**(mpf(-1) + 2*mpf(i)/3000) for i in range(3001)]
gv = [G4(u) for u in g]
sc = [(g[i], g[i+1]) for i in range(len(g)-1) if gv[i]*gv[i+1] <= 0]
rec("P4 G4 sign changes on [1/32,32] (3001 log points):", [(mp.nstr(a, 8), mp.nstr(b, 8)) for a, b in sc],
    "PASS" if len(sc) == 2 else "FAIL")
rec("P4 min |G4| on grid", mp.nstr(min(abs(z) for z in gv), 6), "G4(1)", mp.nstr(G4(mpf(1)), 10),
    "G4(1/32)", mp.nstr(G4(mpf(1)/32), 6), "G4(32)", mp.nstr(G4(mpf(32)), 6))
# near vanishing bin u = 1/sqrt(1/2)= sqrt2 (reciprocal v=1/sqrt2) and near bracket
for u in (sqrt(2), 1/mpf('0.70107'), 1/mpf('0.70111')):
    rec("P4 detail u", mp.nstr(u, 10), "G4", mp.nstr(G4(u), 10))

# P5 README identity and P6/P7 tails
def hrem(beta, a, x):
    if x == a: return beta*(beta-1)*a**(beta-2)/2
    return (x**beta - a**beta - beta*a**(beta-1)*(x-a))/(x-a)**2
def Rfun(p, v):
    m = p/2; al = 1/m; s = v**p; q = v**(4-p); D = 2**p-2; C0 = 3**p-3; K = m*4**(m-1)
    B = 1 + s*(s-D); hB = hrem(al, 1, B)
    H = al*(s-D) + s*hB*(s-D)**2; X = 2*H + 2*q; Y = 2*H - q
    h1 = hrem(m, 1, 1+s*X); h2 = hrem(m, 4, 4+s*Y)
    return C0 + 2*m*hB*(s-D)**2 + h1*X**2 + 2*K*Y + 2*s*(h2*Y**2-1)
mp.dps = 120
worst = 0; n5 = 0
for p in (mpf('2.1'), mpf('1.9'), mpf('2.001'), mpf('1.999')):
    for v in (mpf('0.03'), mpf('0.01'), mpf('0.2'), mpf('1e-5')):
        x, B = cosine(p, v)
        F = (N(p, v, 4, 0, x) - 1)*(1+v**p)**4
        lhs = F/v**4; rhs = p + v**(2*(p-2))*Rfun(p, v)
        worst = max(worst, abs(lhs-rhs)/max(1, abs(lhs))); n5 += 1
rec("P5 README identity samples", n5, "worst rel diff", mp.nstr(worst, 5), "PASS" if worst < mpf(10)**-30 else "FAIL")

mp.dps = 400
fails6 = 0; tot6 = 0; maxR = 0; physcount = 0
for j in range(2, 9):
    for sgn in (1, -1):
        eps = sgn*mpf(10)**-j; p = 2 + eps
        for i in range(2, 41):
            v = mpf(10)**-i
            s = v**p
            # direct: u=v ; reciprocal: u=1/v ; continuation in cos allowed (physicality reported)
            xd, B = cosine(p, v)
            Fd = (N(p, v, 4, 0, xd) - 1)*(1+s)**4 / v**4
            Fr = (N(p, 1/v, 4, 0, cosine(p, 1/v)[0]) - 1)*(1+s)**4 / s**2   # (1+u^p)^-4 -> v^{4p}(1+s)^-4
            # reciprocal F_rec = (N-1)(1+v^p)^4 ; scaled by s^2
            tot6 += 2
            physcount += physical(p, v) + physical(p, 1/v)
            if not (Fd*eps > 0): fails6 += 1; rec("P6 direct sign issue", eps, v, mp.nstr(Fd, 8))
            if not (Fr*eps > 0): fails6 += 1; rec("P6 recip sign issue", eps, v, mp.nstr(Fr, 8))
            R = Rfun(p, v)
            maxR = max(maxR, abs(R+2)/abs(eps))
rec("P6 tail points", tot6, "physical among them", physcount, "sign failures", fails6, "PASS" if fails6 == 0 else "FAIL")
rec("P7 max |R+2|/|eps| on grid", mp.nstr(maxR, 8), "PASS" if maxR < 50 else "FAIL")

OUTF.close()
