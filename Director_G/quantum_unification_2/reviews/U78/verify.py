"""U78. Standard-library component, supergravity and leading-log checks.

Exact rational and directed fixed-point arithmetic. No external input.
"""
from fractions import Fraction as F


def need(ok, name):
    if not ok:
        raise ArithmeticError(name)


class Z:
    """Gaussian rationals."""
    def __init__(self, a=0, b=0):
        self.r, self.i = (a.r, a.i) if isinstance(a, Z) else (F(a), F(b))

    def __neg__(self):
        return Z(-self.r, -self.i)

    def __add__(self, y):
        y = Z(y)
        return Z(self.r + y.r, self.i + y.i)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-Z(y))

    def __rsub__(self, y):
        return Z(y) + (-self)

    def __mul__(self, y):
        y = Z(y)
        return Z(self.r*y.r - self.i*y.i, self.r*y.i + self.i*y.r)

    __rmul__ = __mul__

    def __truediv__(self, y):
        return self * F(1, y)

    def cc(self):
        return Z(self.r, -self.i)

    def n2(self):
        return self.r**2 + self.i**2


def match():
    # In units h=ell=M=1. Trace metric, Hessian, mixed cubic, source and eliminated coefficient.
    T, P = (2, 2, 2, -3, -3), (0, 0, 0, 1, -1)
    tr = lambda a, b: sum(i**a*j**b for i, j in zip(T, P))
    need((tr(1,1), tr(2,1), tr(0,3), tr(1,2)) == (0, 0, 0, -6), "mixed traces")
    ds, dp = tr(2,0) + 2*tr(3,0), tr(0,2) + 2*tr(1,2)
    need((ds, dp, tr(2,0), tr(0,2)) == (-30, -10, 30, 2), "Hessian")
    sing, trip = -F(T[4]**2, 2*ds), -F(P[4]**2, 2*dp)
    C = sing + trip
    need((sing, trip, C) == (F(3,20), F(1,20), F(1,5)), "both exchanges")
    # Differentiate h^2/M algebraically. Independently collect the
    # neutral soft quartic from the shifted heavy F squares.
    for As, Ah, Bs in ((0,0,-1), (2,3,5), (-1,0,0), (0,1,0)):
        a = As - Bs
        ss = 30*a + 15*Bs - 30*As
        pp = 6*a + Bs - 6*As
        soft = F(ss + pp, 100) + F(4*Ah, 10)
        need(soft == C*(2*Ah-Bs), "component soft quartic")


def exact_tree(U, x, b, direction, t, expected):
    """U67 bracket at frozen hidden vacuum, P=1, rho=0, h=ell=1."""
    v, M, m = F(1,25), F(1,1000), F(1,2435*10**9)
    C, kap, lam = 1/(5*M), (1-U)/3, (2*x-b)/3
    w2 = t*m/(2*C)
    z = direction*w2
    s = p = -z/(10*M)
    # Direct evaluation in five diagonal entries (no truncated W).
    vals = [2*(M+s)]*3 + [-3*(M+s)+p, -3*(M+s)-p]
    delta = sum(M*y*y/2 + y*y*y/3 for y in vals) - 5*M**3 + z*(3*M+vals[4])
    W = m + delta
    adj = [M*y+y*y+(z if j == 4 else 0)+(y.cc()-y)*W for j,y in enumerate(vals)]
    avg = sum(adj)/5
    adj2 = sum((j-avg).n2() for j in adj)
    # Only the radial hidden row mixes with the light Higgs fields.
    D = W + direction*(3*M + vals[4] + x*W)
    K = kap + lam*direction
    L = 2*w2*K.r
    schur = 1 + L - 2*v*v*w2*K.n2()
    need(1+L > 0 and schur > 0 and direction.n2() == 1, "positive metric")
    radial = v*(delta + L*W - 2*w2*K.cc()*D)
    bracket = adj2 + 2*w2*D.n2() + radial.n2()/schur + 3*m*m/(1+L) - 3*W.n2()
    actual = bracket/(m*m*w2)
    approx = 2*U + 2*(b*direction).r + 2*(x+t*direction).n2() + t*(direction*direction).r
    need(approx == expected and abs(actual-expected) < F(1,10**6), "full SUGRA bracket")
    if x.i:
        lo, hi = U + x.n2() - F(17,50), U + x.n2() + F(17,50)
        need(b.n2() == F(17,50)**2 and lo >= F(64,100) and hi <= F(144,100), "mass box")
    else:
        need(U + x.n2() > abs(b.r), "local positivity")
    return float(actual)


def scale_identity():
    # Logarithmic Ward check for the one-loop Landau potential. Top and
    # gauge coefficients are independent after dividing by 3Y and by
    # (3G_2 + 3G_1/5), respectively.
    for r in (F(-1),F(-2,5),F(0),F(2,3),F(1)):
        for t in (F(0),F(1,7),F(3,4),F(1)):
            x,B,H,T = F(7,10),F(1,3),F(1,5),F(2)
            f = x*x-2*x*t*r+t*t
            u = H/2+x*x-t*t+B*r-t*(2*r*r-1)
            dt = H+2*x*x-2*B*r + 2*t*(2*r*r-1-4*x*r) + 6*t*t
            rate = 4*x*x-12*x*t*r+8*t*t-2*B*r+2*t*(2*r*r-1)
            stop = T-H/2
            need(2*T+rate-2*(stop+f) == dt, "top log")
            need(-rate-u+4*f == -dt/2, "gauge log")


def frozen_box():
    """U77 high-scale box, real z, t=1/2. Bound the exact full bracket."""
    m = F(1,2435*10**9)
    lo, hi = m/5000, 3*m/1000
    need(lo < 5*m*F(".0003")/(4*F("1.3")**2) and
         5*m*F(".001")/(4*F(".7")**2) < hi, "field range")
    s = m/(8*F(".7"))
    a = F(1,4) + 16*s**3/(m*lo)
    W = 1+a*hi
    d = F(".17")*W + F(1,2)
    L = F(".54")
    v = F(1,25)
    schur = 1-2*v*v*hi*F(".27")**2
    need(a < F(".251") and d < F(".671") and schur > F(".99"), "frozen metric")
    rad = v*v*hi*(a+L*W+L*d)**2/schur
    adj = F(576,5)*s**4/(m*m*lo)
    result = adj+2*d*d+rad - F(".36")/(1+L*hi) - F("1.5")
    need(result < -F(".95"), "frozen box negative")
    print("Frozen U77 input bracket upper bound:", float(result))
    # Compact tube. Scaled bounds on |s|/m, |p|/m, w^2/(m M),
    # |delta|/(M m^2) and the weighted adjoint residual in units m^2.
    eps = m/F(".0003")
    mp = m*F(".001")
    need(2/F(".7")+F(".05") < 3 and 20/F(".7")**2 < 41, "tube")
    need(4*41+F(15,400)+432*eps < 165 and 165*mp < F(".001"), "constant")
    neg = 3*L*41+6*165+3*165**2*mp
    err = (324+180*F("1.001"))/F("5.47") + (108+12*F("1.001"))/F("1.41")
    need(neg < 1060 and err < 180, "residual")
    need(F("5.47")/20-180*eps > F(".27") and F(".27")**2 > neg*eps, "shell")
    a8 = 4+(F(15,400)+432*eps)*F("1.3")**2/20
    d8 = 8-F("1.3")*F("3.17")/20-F("2.04")*F("1.001")
    need(a8 < F("4.004") and d8 > F("5.75"), "outer endpoint")
    need(2*d8**2 > 26 > 3*L+6*a8+3*a8*a8*41*mp, "outer energy")
    need(25 > 96*eps+3*16**2*m*m/400, "inner energy")


def tree():
    frozen_box()
    scale_identity()
    match()
    real = [F(1), Z("-0.75"), Z("-1.5"), Z(1), F(1,2)]
    a = exact_tree(*real, F(-3,8))
    real[1] = -real[1]
    c = exact_tree(*real, F(-3,8) + 8*F(3,4)*F(1,2))
    b = exact_tree(F(13,20), Z(0,"0.65"), Z(0,"-0.34"), Z(0,-1), F(9,10), F(-155,1000))
    print("U67 normalized brackets, real / reversed x / complex:", a, c, b)
    # Test the square completion in the real sign theorem.
    for n in range(50,101):
        X = F(n,100)
        H = (1-X)*(4*X-1) + (4*X-1)**2/8
        need(H == 2*X**2 + F(1,8) - 4*(X-F(1,2))**2, "phase threshold")
    need(8*F(9,1)/(3*(F(1,2435*10**9)*200*(4*F(3,4)+1)/2)) > 10**11, "action floor")


# Enclose all numbers on the grid 10^-14 Z. Float only seeds an integer
# search, with both endpoints then certified by exact powers.
L = 10**14


class I:
    __slots__ = ("l", "u")

    def __init__(self, lo, hi=None):
        self.l = lo
        self.u = lo if hi is None else hi
        need(self.l <= self.u, "ordered")

    def __add__(self, y):
        y = box(y)
        return I(self.l + y.l, self.u + y.u)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.u, -self.l)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) - self

    def __mul__(self, y):
        y = box(y)
        m = (self.l*y.l, self.l*y.u, self.u*y.l, self.u*y.u)
        return I(min(m)//L, -(-max(m)//L))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        need(y.l > 0, "positive divisor")
        return self * I(L*L//y.u, -(-L*L//y.l))

    def __rtruediv__(self, y):
        return box(y) / self

    def power(self, a, b):
        need(self.l > 0 and 0 < a <= b, "positive fractional power")

        def floor_root(n):
            bound = n**a * L**(b-a)
            v = int(L * (n/L)**(a/b))
            while v**b > bound:
                v -= 1
            while (v+1)**b <= bound:
                v += 1
            return v
        return I(floor_root(self.l), floor_root(self.u)+1)


def box(x):
    if isinstance(x,int):
        return I(x*L)
    if isinstance(x,I):
        return x
    z = F(x)*L
    return I(z//1, -(-z//1))


def exp_minus(z):
    # For 0 <= y <= 1/16 the even Taylor series through degree 12
    # exceeds exp(-y) by less than one grid step.
    y = z/512
    need(y.l >= 0 and 16*y.u <= L, "exp range")
    a = box(1)
    for j in range(12,0,-1):
        a = 1 - y*a/j
    a = a + I(-1,0)
    for _ in range(9):
        a = a*a
    return a


def rg(s, G):
    a, b, c = 1 + box("13.2")*G*s, 1 + 2*G*s, 1 - 6*G*s
    E = a.power(13,99)*b*b*b / (c*c.power(7,9))
    Z = a.power(1,22)*b*b.power(1,2)
    return E, Z, G/a, G/b


def slope_min(z, t):
    # Polynomial d0 - l*t + k*t^2 - (u + v*t)*r + f*t*r^2.
    # All coefficients after extracting their indicated sign are positive.
    d0, l, k, u, v, f = z
    need(min(l.l,k.l,u.l,v.l,f.l,t.l) > 0, "derivative signs")
    base = d0 - l*t + k*t*t
    linear = u + v*t
    quad = f*t
    if linear.l >= 2*quad.u:
        return (base - linear + quad).l
    return (base - linear*linear/(4*quad)).l


def log_box(x):
    # log(x) = 2 atanh((x-1)/(x+1)), including the geometric tail.
    u = (x-1)/(x+1)
    need(-L < u.l <= u.u < 0, "log range")
    s = box(0)
    term = u
    for n in range(1,30,2):
        s += term/n
        term = term*u*u
    return 2*s + I((2*term/(31*(1-u*u))).l, 0)


def finite(pi16, y, g1, g2, g3, H, hp, x, b, p, stop):
    # Q=w. Coefficients and derivatives in the top-only DR' potential.
    gy = g2 + box(".6")*g1
    d1 = box("13.2")*g1*g1/pi16
    d2 = 2*g2*g2/pi16
    dz = d2 + box(".6")*d1
    dy = 2*y*(6*y-13*g1/15-3*g2-16*g3/3)/pi16
    ly, lw, lz = map(log_box, (y,g2,gy))
    c1 = 3*y*(ly-1)/pi16
    c2 = (3*y*ly + 2*g2*(1-2*lw) + gy*(1-2*lz))/pi16
    c3 = (2*g2*(lw-1) + gy*(lz-1))/(2*pi16)
    j1 = 3*dy*ly/pi16
    j2 = (3*dy*(1+ly)-2*d2*(1+2*lw)-dz*(1+2*lz))/pi16
    j3 = (2*d2*lw + dz*lz)/(2*pi16)
    a = H+2*x*x
    vals = (a+c1*stop+c2*x*x+c3*a/2, 1-c3, 2+c2-c3,
            b*(2-c3), x*(4+2*c2), 2-2*c3)
    ap = hp+4*p*x*x
    der0 = ap+j1*stop+c1*3*hp/2+(j2+2*p*c2)*x*x+(j3*a+c3*ap)/2
    dots = (der0, -j3, j2-j3, p*vals[3]-b*j3, p*vals[4]+2*x*j2, -2*j3)
    der = tuple((1+n+n*p)*a+d/2 for a,d,n in zip(vals,dots,(0,1,2,0,1,1)))
    return vals, der


def chord(co,t):
    left, right = [slope_min(co,I(j)) for j in (t.l,t.u)]
    pad = co[2]*I(t.u-t.l)*I(t.u-t.l)/4
    return min(left,right)-pad.u


def endpoint(co,t):
    a, l, k, u, v, f = co
    return a-u+(f-l-v+k*t)*t


def pi_bound():
    # 16 pi^2 from Machin's arctangent identity.
    def atan(n):
        z = sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(16))
        return z, z + F(1,33*n**33)
    a,b = atan(5)
    c,d = atan(239)
    return I(box(16*(16*a-4*d)**2).l, box(16*(16*b-4*c)**2).u)


CONTROLS = {
    "C": ".3279693 .55460346 .39473853 .428434 .549121 1.029313 .60230 .37774",
    "F": ".28356364 1.03557817 .68016997 .209771 .315337 1.044434 .669985 .31967",
}


def check(label):
    def widened(a):
        return box(a) + I(-L//10**5, L//10**5)
    G = widened(".42737676418")
    Y, h2, ell2, U, D, T, X, B0 = map(widened, CONTROLS[label].split())
    C0 = h2*(G/ell2).power(1,2)/60  # C*10^14 GeV
    pi16 = pi_bound()
    step = L//20000
    previous = box(1)
    total = box(0)
    floor_v = floor_d = 10*L
    pins = {}
    low_energy = low_der = 10*L
    tests = {}
    for i in range(2400):
        s = I(i*step, (i+1)*step)
        # E is increasing. Range on an entire cell also bounds its mean.
        E, Rg, g1, g2 = rg(s, G)
        last = total.l
        end = total + E*I(step)
        need(E.l <= previous.u and E.u >= previous.l, "overlap of cells")
        total, previous = end, E
        if i < 700:
            continue
        M = 1 + 12*Y*I(last, end.u)
        R = Rg/M.power(1,4)
        y = Y*E/M
        H = U + D + (U+2*T)*(1/M-1)/2
        x, b = X*R, B0*R
        p = (3*y-box(".6")*g1-3*g2)/pi16
        hp = 6*y*(U+2*T)/(pi16*M)
        a = H + 2*x*x
        q = 600000*exp_minus(pi16*s)  # Q/(10^10 GeV)
        if i == 700:
            need(q.l > 2000*L, "upper coverage")
        t = 2*C0*R*R*q*q
        # For every Q/w between 1/2 and 2.
        if q.l >= L:
            need(2*x.l >= L and x.u <= L and 8*H.l >= L, "real theorem")
            need((2*b-(1-x)*(4*x-1)).l > 0, "phase maximum r=1")
            margin = H + x - box(".125") - 2*b
        else:
            margin = a - 2*b - (1+2*x*x)*4*t
        floor_v = min(floor_v, margin.l)
        # Q=w. Chord bound on the phase-minimized radial derivative.
        co = (a+hp/2+2*p*x*x, 2+p, 6+4*p, b*(2+p), x*(8+6*p), 4+2*p)
        floor_d = min(floor_d, chord(co,t))
        # Finite one-loop terms in the stated reduced potential, Q=w.
        g3 = G/(1-6*G*s)
        stop = (U+2*T)/M-H/2
        val, der = finite(pi16,y,g1,g2,g3,H,hp,x,b,p,stop)
        low_energy = min(low_energy, chord(val,t))
        low_der = min(low_der, chord(der,t))
        if label == "F" and 1520 <= i <= 1560:
            need((val[3]+(val[4]-2*val[5])*t).l > 0, "finite angular endpoint")
            if i in (1520,1539,1560):
                tests[i] = endpoint(der,t)
        # Q=w/2. The angular minimum stays at r=1 across these cells.
        if label == "F" and 1610 <= i <= 1645:
            t = 4*t
            need((b-2*t*(1-x)).l > 0, "angular endpoint")
            if i in (1610,1627,1645):
                pins[i] = endpoint(co,t)
    need(q.u < L//200, "lower coverage")
    print(label, "lower bounds on energy ratio and normalized derivative:",
          floor_v/L, floor_d/L)
    print(label, "finite energy floor, derivative floor:", low_energy/L, low_der/L)
    if label == "F":
        print("F finite signs:", [(j, a.l/L, a.u/L) for j,a in tests.items()])
        print("F derivative signs at Q=w/2:", [(j, a.l/L, a.u/L) for j,a in pins.items()])
        need(pins[1610].l > 0 and pins[1627].u < 0 and pins[1645].l > 0, "scale sensitivity")
        need(tests[1520].l > 0 and tests[1539].u < 0 and tests[1560].l > 0, "finite pair")
    cuts = (".29", ".25", ".31", ".22") if label == "C" else (".096", ".005", ".106", "-.020")
    for name, got, cut in zip(("V", "D", "V1", "D1"), (floor_v,floor_d,low_energy,low_der), cuts):
        need(got > box(cut).u, label + " floor " + name)


if __name__ == "__main__":
    tree()
    for name in CONTROLS:
        check(name)
