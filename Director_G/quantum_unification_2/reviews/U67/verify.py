"""U67. Exact SU(2) spin-two invariant tests in a local N=1 SUGRA action."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, comb, pi, sqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = 'U67_Hidden'
OMEGA = F(1, 2435000000000)
ZERO = (0,)*5


def need(test, label):
    if not test:
        raise RuntimeError(label)


class Poly(dict):
    """Rational polynomials in five formal variables."""
    @staticmethod
    def cast(x):
        if isinstance(x, Poly):
            return x
        return Poly({ZERO: F(x)}) if x else Poly()

    def deposit(self, m, c):
        if c:
            self[m] = self.get(m, 0)+c
            if not self[m]:
                del self[m]

    def __add__(self, x):
        out = Poly(self)
        for m, c in Poly.cast(x).items():
            out.deposit(m, c)
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m,c in self.items()})

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return (-self)+x

    def __mul__(self, x):
        out = Poly()
        x = Poly.cast(x)
        for m, c in self.items():
            for n, d in x.items():
                out.deposit(tuple(i+j for i,j in zip(m,n)), c*d)
        return out

    __rmul__ = __mul__

    def __pow__(self, n):
        need(isinstance(n, int) and n >= 0, "power")
        return self**(n-1)*self if n else Poly.cast(1)

    def diff(self, i):
        out = Poly()
        for m, c in self.items():
            if m[i]:
                out[tuple(t-(k == i) for k,t in enumerate(m))] = c*m[i]
        return out

    def cc(self, indices):
        return Poly({tuple(m[i] for i in indices):c for m,c in self.items()})

    def jet(self, order):
        """Reduce fifth variable squared to three. Keep jets in the other four."""
        out = Poly()
        for m,c in self.items():
            if sum(m[:4]) <= order:
                out.deposit(m[:4]+(m[4] % 2,), c*3**(m[4]//2))
        return out

    def on_sphere(self):
        """Reduce a^2 to 1-b*bbar in the angular polynomial ring."""
        out = Poly()
        for (a,b,c,v,f),coeff in self.items():
            for k in range(a//2+1):
                out.deposit((a % 2,b+k,c+k,v,f), coeff*(-1)**k*comb(a//2,k))
        return out


def variables():
    return [Poly({tuple(int(i == j) for j in range(5)):F(1)}) for i in range(5)]


def obstruction():
    a,b,c,v,f = variables()
    def cc(p):
        return p.cc((0,2,1,3,4))
    q,j,g,h,k,d = a*b, a**3-b**3, a**3+b**3, a*b*b-a*a*c, a*c*c+a*a*b, a*a-b*c
    p = cc(q)
    need(not (d*g-2*q*h-j).on_sphere(), "Jacobian")
    need(not (p*h+d*k-q*cc(j)).on_sphere(), "conjugate relation")
    # Clear denominators in W_T, W_H, then the two stationarity equations.
    u = f*g+v*h
    w = -d*v-2*q*f
    r = -v*v*f*j-d*u-2*h*w
    x = 2*f*f*v*j+6*p*u-6*k*w
    triple = 2*(cc(j)*j*w-p*(g*x-3*h*r)+k*(3*d*r-2*q*x))
    R = p*g+2*q*k
    L = -(10+6*v*v)*q*cc(j)*j+12*(q*q*h*cc(j)-R*R)
    E = -2*d*cc(j)*j+6*d*q*h*cc(j)-4*f*f*R*j-12*R*q*cc(j)
    need(not (triple-f*L-v*E).on_sphere(), "angular cubic identity")
    M = q*p
    delta = -p*L-q*cc(L)-2*(10+30*M+6*v*v*j*cc(j))*M-(12+28*M)*(q**3+p**3)
    need(not delta.on_sphere(), "angular real projection")


def hidden_jet(v, d):
    r,x,s,y,z = variables()
    # x denotes the physical circular coordinate / sqrt(3). z^2=3.
    cc = lambda p: p.cc((2,3,0,1,4))
    a,b = v+r,z*x
    t,j = a*b,a**3+b**3-v**3
    E = (d+2+v*v)/(9*v**4)
    W = (1 + z*(1/v)*t - j*(1/(3*v)) + t*t*(1/v**2)
         - z*((1+v*v)/(3*v**4))*t*j + E*j*j*F(1,2)
         + (2/v + z*F(2,3))*t**3*(1/(6*v**3))).jet(3)
    Dr = (W.diff(0)+(v+s)*W).jet(2)
    Dx = (W.diff(1)+3*y*W).jet(2)
    need(Dr.get(ZERO,0) == 0 and Dx.get(ZERO) == 3, "breaking direction")
    K = v*(r+s)+r*s+3*x*y
    V = ((1+K+F(1,2)*K*K)*(Dr*cc(Dr)+F(1,3)*Dx*cc(Dx)-3*W*cc(W))).jet(2)
    R = 2/v+v
    target = ((1+d*d)*r*s+6*x*y-(3*R*R+d)*F(1,2)*(r*r+s*s)+6*R*(r*x+s*y))
    need(V == target, "Minkowski, stationarity and full diagonal Hessian")
    return E


def replay():
    count = total = 0
    gaps = []
    for a in range(1,7):
        for b in range(-a,a+1):
            for c in range(-a,a+1):
                if 0 < b*b+c*c <= a*a:
                    u = a*a+b*b+c*c
                    M = F(a*a*(b*b+c*c),u**2)
                    J = F(a**3*(b**3-3*b*c*c),u**3)
                    val = (10+30*M)*M+(12+28*M)*J
                    gaps.append((4*val-31*M)*u**6)
                    count += 1
                    total += val*u**6
    need(min(gaps) >= 0 and total.denominator == 1, "angular samples")
    yield f"U67 angles {count} {min(gaps)} {total}"
    for n in (11,20,25,50,100,250,500):
        v = F(1,n)
        R = 2/v+v
        def det(t,sign,shift=0):
            d = t*R
            return n*n*((1+d*d-sign*(3*R*R+d)-shift)*(2-shift)-12*R*R)
        E = hidden_jet(v,4*R)
        hidden_jet(v,2*R)
        p,m,h,bad = det(4,1),det(4,-1),det(4,1,1),det(2,1)
        need(min(p,m,h) > 0 > bad, "positive blocks or adverse mutation")
        yield f"U67 masses {n} {p} {m} {h} {bad}"
        vertex = 360*E
        status = int(OMEGA*vertex > 11*103)-int(OMEGA*vertex < 10*103)
        need(vertex.denominator == 1, "vertex")
        yield f"U67 sixth {n} {vertex} {status}"
    yield "U67 fail 0"


def majorant(v,N=103):
    # X^j coefficients of a norm majorant before the normal-frame exponential.
    root = sqrt(3.)
    d = 4*(2/v+v)
    A,B,C = root/v,1/(3*v),2/v**2
    D,E,G = root*(1+v*v)/(3*v**4),(d+2+v*v)/(9*v**4),(2/v+2/root)/v**3
    coeff = (1+B*v**3+E*v**6/2,0.,(A+D*v**3)/2,root*(B+E*v**3),
             C/8,D*root/2,3*E/2+G/48)
    return [float(OMEGA)*N**((3-k)/2)*sum(
        comb(k,j)*v**(k-j)*sum(coeff[i]*v**(i-j)*factorial(i)/factorial(i-j)
                            for i in range(j,7)) for j in range(k+1))
            for k in range(3,7)]


def sixth(v,N=103):
    d = 4*(2/v+v)
    E = (d+2+v*v)/(9*v**4)
    # Forward unit circular ray, W(s) = 1 - ((v+s)^3-v^3)/(3v) + E/2 ((v+s)^3-v^3)^2.
    coeff = (1,-v,-1+9*E*v**4/2,-1/(3*v)+9*E*v**3,15*E*v**2/2,3*E*v,E/2)
    res = factorial(6)*sum(c*v**(6-i)/factorial(6-i) for i,c in enumerate(coeff))
    return float(OMEGA)*N**(-1.5)*res


def barrier():
    """Full non-series potential divided by its positive exponential on one real path."""
    v = F(1,25)
    d = 4*(2/v+v)
    E = (d+2+v*v)/(9*v**4)
    x,_,_,_,z = variables()  # x is the unscaled physical displacement, z^2=3
    t,j = v*x,x**3
    A = z*(1/v)
    D = -z*((1+v*v)/(3*v**4))
    G = (2/v+z*F(2,3))*(1/v**3)
    W = (1+A*t-j*(1/(3*v))+t*t*(1/v**2)+D*t*j+E*j*j*F(1,2)
         +G*t**3*F(1,6)).jet(6)
    T = A+2*t*(1/v**2)+D*j+G*t*t*F(1,2)
    H = -1/(3*v)+D*t+E*j
    ds = x*T+3*v*v*H+v*W
    dx = v*T+3*x*x*H+x*W
    V = (ds*ds+dx*dx-3*W*W).jet(14)
    def interval(c, k):
        if k == 0:
            return c,c
        need(k == 1, "sqrt(3)")
        a,b = F(17320508,10**7), F(17320509,10**7)
        need(a*a < 3 < b*b, "sqrt bracket")
        return min(c*a,c*b),max(c*a,c*b)
    def bounds(q):
        low,high,ceiling = 0,0,0
        for (i,_,_,_,k),c in V.items():
            l,h = interval(c*q**i,k)
            low += l
            high += h
            ceiling += max(0,h)
        return low,high,ceiling/(1-q*q)
    near,far = bounds(F(1,100000)), bounds(F(1,50000))
    print("line",float(near[0]),float(far[1]),"path bound",float(far[2]))
    need(near[0] > F(7,10**11) and far[1] < -F(2,10**10)
         and far[2] < F(9,10**10),"lower adjacent point")


def real_branch(v=F(1,25), N=103):
    # On the real ray use invariants I=s^2+x^2, J=s^2*x-x^3/3.
    p,l,r,x,z = variables()
    a,b = p,l
    for _ in range(2):
        a,b = ((p-(a*a+b*b)*(1/(2*v))).jet(3),
               (l-a*b*(2/v)-(a*a*b-b**3*F(1,3))*(1/v**2)).jet(3))
    def prescribed(a,b):
        target = 1+z*b+F(3,2)*a*a+b*b+F(1,9)*z*b**3
        return (target*sum((-v*a)**i*F(1,factorial(i)) for i in range(4))).jet(3)
    W = prescribed(a,b)
    I = ((v+r)**2+x*x-v*v)*(1/(2*v))
    J = ((v+r)**2*x-x**3*F(1,3))*(1/v**2)
    recovered = Poly()
    major = Poly()
    for (i,j,s,t,k),coeff in W.items():
        need(s == t == 0, "invariant polynomial")
        recovered += coeff*I**i*J**j*z**k
        # Bound sqrt(3) by 7/4 and sqrt(6)/3 by 5/6.
        major += (abs(coeff)*F(7,4)**k*(p+p**2*(1/(2*v)))**i
                  *((3*v*v*p+3*v*p**2+p**3)*(F(5,6)/(v*v)))**j)
    need(recovered.jet(3) == prescribed(r,x), "inverse jet")
    need(max(i for (i,*_) in major) == 9, "degree")
    bounds = [float(OMEGA)*N**((3-k)/2)*sum(
              comb(k,j)*v**(k-j)*factorial(j)*major.get((j,0,0,0,0),0)
              for j in range(k+1)) for k in range(3,10)]
    print("protected quadratic ray bounds",bounds)
    need(max(bounds) < 1,"degree-nine derivative risk")


def gauge_checks():
    # Eigenvalues of the circular unit tensor are (u+i v)/sqrt(12)
    # with imaginary numerators recorded in units sqrt(3).
    circular = [(1,1), (1,-1), (-2,0)]
    need(sum(a*a+3*b*b for a,b in circular) == 12,"tensor norm")
    need(sum(a**3-9*a*b*b for a,b in circular) == -24,"cubic trace")
    gaps = []
    for i,j in [(0,1),(1,2),(2,0)]:
        a,b = circular[i]
        c,d = circular[j]
        gaps.append(F((a-c)**2+3*(b-d)**2,12))
    # A unit rotation creates the same entry on both sides of the diagonal.
    # The vector mass squared has a further factor two.
    need([2*x for x in gaps] == [2,2,2] and sum(gaps)*2 == 6, "spin-two Casimir")
    real = [1,-1,0]
    real_gaps = [F((real[i]-real[j])**2,2) for i,j in [(0,1),(1,2),(2,0)]]
    need([4*x for x in real_gaps] == [8,2,2], "real-ray masses")
    print("circular vector mass",2*.05*.04*2.435e18)


def spectra():
    gauge_checks()
    real_branch()
    barrier()
    v = .04
    R = 2/v+v
    d = 4*R
    for sign in (1,-1):
        a = 1+d*d-sign*(3*R*R+d)
        high = .5*(a+2+sqrt((a-2)**2+48*R*R))
        low = (2*a-12*R*R)/high
        print("mass/m",sqrt(low),sqrt(high))
        need(1 < low < 2 < high, "masses")
    for N in (103,114):
        cap = 1/sqrt(N)
        print("species, simultaneous V budget",N,2.435e18*cap,
              2.435e18*sqrt((cap**2-v**2)/30))
        print("amplitude",sixth(v,N),majorant(v,N))
        print("small v",sixth(.002,N))
        need(0 < sixth(v,N) < majorant(v,N)[-1] and max(majorant(v,N)) < .0001
             and sixth(.002,N) > 1,"tree diagnostic")
        low,high=.002,.01
        for _ in range(55):
            sample=(low+high)/2
            if sixth(sample,N) > 1:
                low=sample
            else:
                high=sample
        print("vertex unit crossing",low)
    print("gaugino per epsilon",8*pi*pi*sqrt(3)*v)



def payload(data):
    return [x for x in data.decode(errors="replace").splitlines() if x.startswith("U67 ")]


def digest(data):
    return sha256(data).hexdigest()


def review(meta, data, reference):
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "app")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    s = data.decode(errors="replace")
    need("UEFI v" in s and "display: Bochs, 1920x1080" in s, "boot")
    need(meta["kernel"]+" (measured; equal" in s, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", s), "elf")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    need(payload(data) == meta["payload"] == reference, "integer replay")


def mutations(meta, data, result):
    tests = [("U67 fail 0", "U67 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
             (meta["elf"], "0"*64)]
    for row in result[:-1]:
        for k in range(2, len(row.split())):
            vals = row.split()
            vals[k] = str(int(vals[k]) + 1)
            tests.append((row, " ".join(vals)))
    for old, new in tests:
        need(data.count(old.encode()) == 1, "ambiguous mutation")
        changed = data.replace(old.encode(), new.encode(), 1)
        altered = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            review(altered, changed, result)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(tests)

if __name__ == "__main__":
    obstruction()
    spectra()
    base = HERE/"logs"/APP
    meta = json.loads(base.with_suffix(".json").read_bytes())
    trace = base.with_suffix(".serial").read_bytes()
    ref = list(replay())
    review(meta,trace,ref)
    count = mutations(meta,trace,ref)
    print(f"PASS U67 | symbolic obstruction | 14 exact jets | {len(ref)-1} rows | {count} mutations rejected")
