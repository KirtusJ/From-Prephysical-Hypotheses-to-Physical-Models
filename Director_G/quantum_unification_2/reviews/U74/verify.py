"""U74. Analytic transfer and physical tree-vertex checks. Standard library."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb,pi,sqrt
from pathlib import Path
import json
import re

HERE=Path(__file__).resolve().parent
APP="U74_Vertex"


def need(test,label):
    if not test:
        raise RuntimeError(label)


def row(name,*items):
    need(all(F(i).denominator==1 for i in items),"integral row")
    return "U74 "+name+" "+" ".join(str(int(x)) for x in items)


def circular(a,b):
    # Plane-wave electric components, with norm sqrt(2), and magnetic n cross E.
    def cross(p,q):
        return tuple(p[(i+1)%3]*q[(i+2)%3]-p[(i+2)%3]*q[(i+1)%3] for i in range(3))
    def dot(u,v):
        return sum(x*y for x,y in zip(u,v))
    x,y=(1,1j*a,0),(1,-1j*b,0)
    p,q=cross((0,0,1),x),cross((0,0,-1),y)
    even=dot(p,q)-dot(x,y)
    dual=dot(x,q)+dot(y,p)
    need(even.imag==0 and dual.real==0 and abs(even)==abs(dual),"helicity")
    return int(even.real),int(dual.imag)


def replay():
    total=0
    for a,b in product((-1,1),repeat=2):
        p,q=circular(a,b)
        need((p==0)==(a!=b),"helicity selection")
        # M=2, unit polarizations. Sum for a scalar with complex coefficient 3+4i.
        total+=abs((3*p+4j*q)/2)**2
        yield row("helicity",a,b,p,q)
    need(total==200,"width tensor")
    # SU(N) completeness gives sum over two adjoints d_abc^2=(N^2-4)/N
    # at fixed first index, and d_811^2=1/3.
    selected=4
    yield row("color",selected,F(3*3-4,3)*3*selected**2,0)
    for n in range(1,8):
        # Taylor series in the centred chord coordinate t, lambda=(-1+t)/2.
        coeff=[F(comb(n,j)*(-1)**(n-j),2**n) for j in range(n+1)]
        def eval_jet(t):
            return (sum(c*t**j for j,c in enumerate(coeff)),
                    2*sum(j*coeff[j]*t**(j-1) for j in range(1,n+1)))
        l,dl=eval_jet(-5)
        h,dh=eval_jet(5)
        err=4*sum((1-j)*coeff[j]*5**j for j in range(3,n+1,2))
        need(2*(h-l)-5*(dl+dh)==err and ((n<3)==(err==0)),"chord")
        yield row("chord",n,h-l,dh,dl,err)
    def cubic(t):
        return 36*t-3*t*t-2*t**3,36-6*t-6*t*t
    a,b=cubic(2),cubic(-3)
    need((a,b)==((44,0),(-81,0)),"cubic counterexample")
    yield row("cubic",a[0]-b[0],b[1],a[1])
    for n,d in ((103,27),(114,25)):
        hi,lo=F(662,10**6),F(660,10**6)
        R2=F(1,n)-F(1,625)-5*hi**2
        slack=(R2-d*d*(5*hi)**2)*625*n*10**12
        need(slack>0,"chord disk")
        u=F(1,d)
        delta=-((-4*u**3*10**6)//(1-u**4))
        def lower(e):
            x=e-F(delta,10**6)/lo
            need(x>0,"informative")
            return 6000*x*x//11
        yield row("bound",n,d,slack,delta,lower(1),lower(F(12,5)))
    yield "U74 fail 0"


# Exact Gaussian rationals for the individual Schwarz kernels.
def add(z,w):
    return z[0]+w[0],z[1]+w[1]


def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]


def scale(s,z):
    return s*z[0],s*z[1]


def norm(z):
    return z[0]**2+z[1]**2


def inverse(z):
    return z[0]/norm(z),-z[1]/norm(z)


def disk_tests():
    one=(F(1),F(0))
    def kernel(lam,t):
        q=inverse(add(one,scale(-t,lam)))
        return add(scale(2,q),(-1,0)),scale(2,mul(lam,mul(q,q)))
    count=0
    for u in (F(1,27),F(1,25),F(1,4),F(2,3)):
        total=(0,0)
        mean=0
        for y in range(-4,5):
            for x in range(1,5):
                z=(F(x*x-y*y,x*x+y*y),F(2*x*y,x*x+y*y))
                need(norm(z)==1,"boundary atom")
                a,b=kernel(z,u)
                c,d=kernel(z,-u)
                f=(a[0]+c[0])/2
                error=scale(F(1,5),add(add(a,scale(-1,c)),scale(-u,add(b,d))))
                ceiling=F(8,5)*f*u**3/(1-u**4)
                need(f>0 and norm(error)==ceiling**2,"Schwarz extremum")
                mean+=f
                total=add(total,error)
                count+=1
        need(norm(total)<(F(8,5)*mean*u**3/(1-u**4))**2,"convex mixture")
    print("individual disk atoms",count)


def polynomial_tests():
    # Let u be Tr(Sigma^2) times the identity and b multiply Sigma^2.
    # The coefficient variables for degree two already absorb one tau.
    # A, B and O are the dimensionless radial and color vertices of the report.
    for a,b,u in [*product(range(-3,4),repeat=3),(F(10,11),-F(1,11),F(3,110))]:
        D=a-b
        A=2*a+8*b+60*u
        B=-3*a+18*b+60*u
        O=a+4*b
        weight=F(A*A+B*B,30)+F(O*O,6)
        need(A-B+O==6*D and weight>=F(6,11)*D*D,"quadratic bound")
    need(D==1 and weight==F(6,11),"sharp quadratic")
    # Uniform field-ball test of the cubic escape.
    t=F(662,10**6)
    radius=F(1,10)
    for scale_factor in (1,500):
        v=scale_factor*(18*t*t*radius+F(3,2)*t*radius**2+radius**3)
        need(v<F(506,1000) and 18*scale_factor*t*t<1,"cubic kinetic positivity")
    # Compensator and chiral normalization must both cancel in the
    # original-coordinate product. These are logarithmic responses.
    for C,z,dm,dl,dc,r in product(range(-1,2),repeat=6):
        A=3*z-dl
        B=-C+2*z-dm
        response=A-B-C-z+dc
        need(response==dm-dl+dc,"pullback")
        need(response==(dm-2*r)-(dl-3*r)+(dc-r),"changing the chiral frame")


def response_tests():
    # Exact monitor for parity-even/odd and arbitrary absorptive terms.
    # Coordinates are the two helicity amplitudes multiplied by sqrt(30),
    # sqrt(30), sqrt(6), respectively, so the tree equal-helicity
    # coefficients are 2,-3,1. Opposite helicities are absent.
    tree=(2,-3,1)
    den=(30,30,6)
    trials=0
    for a in (F(1),F(12,5)):
        for b in product(range(-1,2),repeat=4):
            base=[[(F(b[0]+i+h),F(b[1]-h*i)) if h==0 else
                   (F(b[2]-i),F(b[3]+h)) for h in range(2)] for i in range(3)]
            def weight(t):
                return sum(norm(add(base[i][h],(t*tree[i],0)))/(2*den[i])
                           for h in range(2) for i in range(3))
            need(weight(a)+weight(-a)-2*weight(0)==F(6,5)*a*a,"loop interference")
            trials+=1
    print("signed response cases",trials)
    # Exact bound on the U67 Taylor condition using v=1/25.
    v=F(1,25)
    need(3*v*v/(1-v**3)**2<F(7,100)**2,"small coefficient cap")
    # Construct both hidden slopes while retaining kinetic positivity on the
    # bigger norm ball. The reference unified kinetic term is > 2.4 there.
    r=F(1,10)
    a=F(5,2)
    need(1/(3*v*v)<15**2 and r*a*(1+15*r*r/2)<F(27,100),"uncapped slope")
    # Compare the norms of F/m and the prescribed heavy response
    # under a generic hidden-dependent holomorphic adjoint rescaling.
    for mv,y,s in product(range(-3,4),repeat=3):
        need(mv-y==mv-2*s-(y-3*s)-s,"coordinate response")


def benchmark():
    # Signed U66B A, a scale anchor only. The kinetic insertion changes the fit.
    P=2.435e18
    X,g,ell,h,m=5.172852351544955e15,.6427286831391091,1.08,.68,24.27484960910735e6
    tau=X/(5*g*P)
    M=ell*tau*P
    need(.000660<tau<.000662 and 2.4<g**-2<2.5,"anchor")
    print("tau, inverse, singlet, heavy auxiliary unit",tau,g**-2,M,m/(sqrt(30)*tau*M))
    for a in (1,g**-2):
        eta=a*tau
        c2,c3=g**-2-3*eta,g**-2+2*eta
        need(0<c2<c3<2.5,"kinetic signs")
        widths=(8*(2*a)**2*M**3/(30*c3*c3),3*(3*a)**2*M**3/(30*c2*c2),
                5*a*a*(5*M)**3/(6*c3*c3))
        widths=tuple(w/(128*pi*P**2) for w in widths)
        weight=128*pi*P**2*sum(R*R*w/d/s**3 for d,R,w,s in
                              zip((8,3,5),(c3,c2,c3),widths,(M,M,5*M)))
        need(abs(weight-F(3,5)*a*a)<1e-12,"linear widths")
        print("coefficient, D, w, tree partial widths, weight",a,eta,40*pi*pi*eta,widths,weight)
        for n in (103,114):
            u=5*tau/sqrt(1/n-.04**2-5*tau*tau)
            delta=8/5*((c2+c3)/2)*u**3/(1-u**4)
            print("n,u,B,lower",n,u,delta,6/11*(a-delta/tau)**2)
    print("triplet loop diagnostic",-1/(80*pi*pi),ell/h)
    print("cubic w, unit normalization",40*pi*pi*12.5*tau**3)


def payload(data):
    return [x for x in data.decode(errors="replace").splitlines() if x.startswith("U74 ")]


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
    tests = [("U74 fail 0", "U74 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    disk_tests()
    polynomial_tests()
    benchmark()
    response_tests()
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    trace=base.with_suffix(".serial").read_bytes()
    ref=list(replay())
    review(meta,trace,ref)
    n=mutations(meta,trace,ref)
    print(f"PASS U74 | {len(ref)-1} guest rows | {n} adverse edits rejected")
