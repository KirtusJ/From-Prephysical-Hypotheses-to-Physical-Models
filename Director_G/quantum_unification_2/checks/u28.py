"""Checks for Phase.md. Exact algebra, finite fields and real ball arithmetic."""
from pathlib import Path
import hashlib
from itertools import product, combinations
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload
from flint import ctx, arb as R, arb_poly as Poly
ctx.prec = 192

coeff = [5,2,4,7,4,1,2,2]
coeff = coeff + coeff[::-1]


def ambient():
    from u25 import V, H
    # Dots from the Cartan data, normal bundle and ambient Euler sequence.
    c = [list(col) for col in zip(*V, strict=True)]
    h = [list(col) for col in zip(*H, strict=True)]
    g = [u+v for u,v in zip(c,h,strict=True)]
    def dot(u,v):
        return sum(x*y for x,y in zip(u,v,strict=True))
    p = [-4-dot(g[i],g[j]) for i,j in combinations(range(4),2)]
    need(p == [-1,4,-3,-3,4,-1], 'ambient data')
    need(not any(3*x+3*y+z+w for x,y,z,w in V+H), 'slope')
    # Test the endpoints of the equation 3*Gxx=20-16*k, Gzz=28+16*k.
    candidates = [k for k in range(-1,2) if (20-16*k)%6 == 0]
    need(candidates == [-1], 'even diagonal')
    need(20-16*candidates[0] == 36 and 28+16*candidates[0] == 12, 'diagonal')
    # Kunneth and Koszul on the two curves. d=None beyond all grades.
    def koh(v):
        n,d = 1,0
        for a in v:
            n *= abs(a+1)
            d += (a<0)
        return (d,n) if n else None
    def grades(u):
        return [koh((-2-i*u,1-i*u,1-i*u)) for i in range(3)]
    need(grades(1)==[(1,4),(1,2),None] and grades(2)==[(1,4),None,(3,20)], 'degrees')


def curve():
    import sympy as s
    W,Z,X = s.symbols('W Z X')
    P,Q = [sum(coeff[8*i+4*j+2*k+h]*X**i*Z**k*W**h
               for i,k,h in product([0,1],repeat=3)) for j in [0,1]]
    M = s.Matrix([[P.subs(X,0),P.coeff(X)],[Q.subs(X,0),Q.coeff(X)]])
    flat = s.Matrix(4,4,lambda i,j:coeff[int(i)*4+int(j)])
    need(flat.rank()==3, 'projection relation')
    F = s.expand(M.det()/3)
    a,b,c = F.coeff(Z,2),F.coeff(Z),F.subs(Z,0)
    need((a,b,c)==(9*W**2+8*W+2,10*W**2+23*W+10,2*W**2+8*W+9), 'conic')
    r = s.expand(b*b-4*a*c)
    need(r==28*W**4+108*W**3+133*W**2+108*W+28, 'quartic')
    disc = int(s.discriminant(r,W))
    need(all((28*disc)%p for p in [11,13]), 'bad reduction')
    t = s.sqrt(7)
    x,z = t-3,(t-5)/2
    wx,wz = t-1,(63+31*t)/49
    def zero(expr):
        return s.expand(expr)==0
    for u,v,w in [(x,z,0),(x,s.Rational(-1,2),wx)]:
        need(all(zero(A.subs({X:u,Z:v,W:w})) for A in [P,Q]), 'X fiber')
    for u,w,V in [(z,0,2*t),(s.Rational(-1,2),wx,1+13*t),
                    (z,wz,-5253*t/343-s.Rational(279,7)),(-5-z,0,-2*t)]:
        need(zero(F.subs({Z:u,W:w})), 'curve point')
        need(zero((2*a*u+b).subs(W,w)-V), 'wrong sheet')
    p,q = (-27-s.sqrt(190))/14, (-27+s.sqrt(190))/14
    need(zero(r-28*(W**2-p*W+1)*(W**2-q*W+1)), 'real roots')


def reduction(p):
    points = set()
    # Solve in X by first eliminating its two coefficients.
    for z,w in product(range(p+1),repeat=2):
        t = [i*j for i in ((1,z) if z<p else (0,1)) for j in ((1,w) if w<p else (0,1))]
        u = [sum(a*b for a,b in zip(t,coeff[k:k+4],strict=True))%p for k in range(0,16,4)]
        a,c,b,e = u
        if (a*e-b*c)%p:
            continue
        need(any(u), 'singular pencil')
        if a==b==0:
            a,b = c,e
        x = (-a*pow(b,-1,p))%p if b else p
        points.add((x,z,w))
    rev = []
    for i in range(3):
        pairs = {}
        for pt in points:
            pairs.setdefault(pt[i],[]).append(pt)
        need(max(map(len,pairs.values()))<=2, 'fiber size')
        rev.append({y:L[0] if y==L[-1] else L[-1] for L in pairs.values() for y in L})
    n, o = len(points), min(points)
    def trans(t):
        return rev[0][rev[2][t]]
    for t in points:
        t2 = trans(trans(t))
        need(t2 == rev[1][rev[2][t]] and t2 != t, 'order or relation')
    need(n == {11:16,13:10}[p], 'Jacobian order')
    return [p,n,*o,*trans(o),*trans(trans(o))]



def integrals():
    # Average the polynomial expansion on each rescaled cell [-1,1].
    def integrate(poly, cells=20, degree=36):
        total = R(0)
        h = R(1)/(2*cells)
        for j in range(cells):
            v = poly(Poly([(2*j+1)*h, h]))
            v0 = v[0]
            need(v0 > 0, 'midpoint')
            g = Poly([R(0)] + [c/v0 for c in v.coeffs()[1:]])
            r = sum(abs(c) for c in g.coeffs())
            need(r < R(1)/8, 'uniform series bound')
            term = Poly([1])
            avg = Poly([1])
            for k in range(1, degree+1):
                term = term*g*(-R(2*k-1)/(2*k))
                avg += term
            a = sum(avg[m]/(m+1) for m in range(0, len(avg), 2))
            a += R(0, r**(degree+1)/(1-r))
            total += 2*h*a/v0.sqrt()
        return total

    q, p = [(-27+z*R(190).sqrt())/14 for z in [1, -1]]
    A = 2/(p-(p**2-4).sqrt())
    y = R(7).sqrt()
    x, z = 1/(y-1), 49/(63+31*y)
    U = Poly([0,1])
    W = A*(1-U**2)
    f0 = 28*(W-1/A)*(1-q*W+W**2)
    i0 = 2*(-A).sqrt()*integrate(f0)
    g = Poly([28,108,133,108,28])
    i1, ix, iz = (h*integrate(g(h*U)) for h in [R(1), x, z])
    T = 4*(i0+i1)
    P = (T/2-ix)/T
    Q = (iz-2*i1)/T
    top = 2*i0-4*i1-ix+3*iz
    eta = top/T
    need(eta.overlaps(P+3*Q) and (Q-2*P).contains(-1), 'real Abel consistency')
    return [-A,-1/A,-q,x,z], [i0,i1,ix,iz,T,top,eta]


def main():
    rows = payload('U28_Abel')
    count = len(formal('PhaseClass','U28'))
    # Pin the full outward-rounded computation. The analytic comparison
    # below has a separate code path and a much smaller error budget.
    need(hashlib.sha256('\n'.join(rows).encode()).hexdigest()==
         '7181b891d66b5487f0a155d8cb859a71ae24fe4404eea2b34c93321d9d289eb3',
         'phase evidence')
    data = [list(map(int,t.split())) for t in rows]
    ambient()
    curve()
    need(data[:2]==[reduction(p) for p in (11,13)], 'reductions')
    parameters, values = integrals()
    eta = values[-1]
    need(R('0.0295848583816227398628790926086890431') < eta
         < R('0.0295848583816227398628790926086890432'), 'integral precision')
    for row,label in zip(data[2:],[10**7]+[2**j for j in range(8,15)],strict=True):
        need(row[0]==label, 'subdivision')
        for x,lo,hi in zip(parameters if label==10**7 else values,row[1::2],row[2::2],strict=True):
            need(lo <= 10**7*x <= hi, 'enclosure')
    need(data[-1][-2:]==[295594,296107], 'final interval')
    print('eta',eta)
    print('PASS U28.',len(rows),'guest rows and',count,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
