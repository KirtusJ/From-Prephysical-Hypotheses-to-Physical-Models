"""U15. Host reconstruction and arithmetic certificates. Python standard library."""
import hashlib
import json
import re
from fractions import Fraction as F
from math import sqrt, pi, ceil
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U15_Transport"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()

# Rigorous time windows. Natural logs use dyadic reduction and a
# geometric bound after 22 terms of the atanh series.
def log_bounds(r):
    def log_unit(x):
        a=(x-1)/(x+1)
        need(0<=a<=F(1,3),"log range")
        y=sum(2*a**(2*i+1)/(2*i+1) for i in range(22))
        return y,y+2*a**45/(45*(1-a*a))
    k=0
    while r>2:
        r/=2
        k+=1
    p,q=log_unit(F(2))
    s,t=log_unit(r)
    return k*p+s,k*q+t


PLO,PHI=F("3.141592653589"),F("3.141592653590")


def period(m):
    a,b=log_bounds((F("243.5")/m)**2/103)
    return a/(16*PHI**2),b/(16*PLO**2)


def check_scales():
    def atan(x,n):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    p,q=F(1,5),F(1,239)
    need(PLO<16*atan(p,14)-4*atan(q,15)<16*atan(p,15)-4*atan(q,14)<PHI,"pi")
    need(6332573977*16*PHI**2<Q<6332573978*16*PLO**2,"loop constant")
    need(Klo<4*PLO*R<4*PHI*R<Khi,"cut")
    for m,n in ((F(".8"),4307),(F("2.2"),3026),(F(1),4024)):
        a,b=period(m)
        need(n<N*a<N*b<n+1,"time enclosure")
    need(period(F("2.2")*2/F(".7"))[1]*N<1700,"delayed time")
    # A3 upper initial gauge bounds, all durations in each bin.
    for t,a in zip((3200,3400,4308),G2CAP):
        den=103/(16*PHI**2)-F(3*t,N)
        need(den>0 and 1/den<F(a,10**6),"A3 ceiling")
    # Examples: mass ratios including sqrt(30)*V all bounded by 2/g.
    need((F("2.2")*2/F(".65"))**2*103<F("243.5")**2,"A3 masses")
    for g in (F(".7"),F("1.235"),F("1.30"),F("1.33")):
        need(g*g/(1+3*g*g*F(3026,N))<16*PLO**2/103,"A3 gauge")
    need(F("1.235")**2<16*PLO**2/103,"uniform species control")
    # Signed 64-bit headroom on all guest integer multiplications.
    need(max(3*4481*(2*R)**2,150*25*R*25*R)<2**63,"integer headroom")


def power(r,p,q):
    # Bound positive r^(p/q) in [0,1] by integer comparisons.
    x,y=0,10**11
    scale=y
    z=r**p*scale**q
    while x+1<y:
        j=(x+y)//2
        if j**q<=z:
            x=j
        else:
            y=j
    return F(x,scale),F(y,scale)


def scalar(a,t,C,b):
    z=1/(1+3*a*t)
    p=C/3
    e,_=power(z,p.numerator,p.denominator)
    p-=1
    _,w=power(z,p.numerator,p.denominator)
    pole=b*(1-w)/(a*(C-3))
    return pole+e/(4*PHI),pole


def exclusions():
    a=F(".75")**2
    c,b=F("19.6"),F("10.6")
    cut,pole=scalar(a,F(".03026"),c,b)
    need(cut*F("1.74")**2>1 and pole*F("1.92")**2>1,"H thresholds")
    need(4*scalar(a,F(".02725"),c,b)[1]>1,"pole time")
    need(8*PHI**2*F(".02725")<log_bounds(F("8.6"))[0],"pole ratio")
    adj,_=scalar(F(".49"),F(".04307"),F(30),F("12.6"))
    need(adj*F("1.5")**2>1,"adjoint threshold")
    print("Scalar comparison caps (rounded)",*[round(1/sqrt(u),7)
                                               for u in (cut,pole,adj)])


# Rows in anomalous dimensions in order Sigma, H, Hbar, T, F, N.
# Entries 0..4 are five times the positive coefficients.
# Last entry is the magnitude of five times the gauge coefficient.
LEG=((21,5,0,0,0,50),(0,24,15,0,5,24),(0,24,0,20,0,24),
     (0,0,15,10,0,36),(0,0,0,20,5,24),(0,0,0,0,25,0))
VERT=((0,0,0),(0,1,2),(3,3,1),(3,4,2),(4,5,1))
C5=tuple(tuple(sum(LEG[i][j] for i in v) for j in range(6)) for v in VERT)
Z5=tuple(tuple(r[:5])+(-r[5],) for r in C5)+((0,0,0,0,0,-15),)


def polynomials():
    # Monomials x[j]*x[k] with j <= k. Return 25 times each coefficient.
    for v in VERT:
        d=[[0]*6 for _ in range(6)]
        for i in v:
            e=LEG[i]
            for j in range(5):
                for k in range(5):
                    d[j][k]-=e[j]*(C5[j][k]-e[k])
                d[j][5]+=e[j]*(C5[j][5]-2*e[5])
            d[5][5]+=e[5]*(e[5]-15)
        yield tuple((j,k,d[j][k]+(d[k][j] if k>j else 0))
                    for j in range(6) for k in range(j,6))
    yield tuple((j,k,(-1050,-490,-300,-350,-50,3970)[j] if k==5 else 0)
                for j in range(6) for k in range(j,6))


QUAD=tuple(polynomials())
TERMS=tuple(tuple((j,k,p) for j,k,p in row if p) for row in QUAD)
Q=10**12


def coeff(a,b,high,kl,ku):
    # Interval vertices a,b in 10^-12. Positive couplings.
    out=[]
    for lrow,qrow in zip(Z5,TERMS):
        lin=sum(p*(b[j] if high==(p>0) else a[j]) for j,p in enumerate(lrow))
        quad=sum(p*(b[j]*b[k] if high==(p>0) else a[j]*a[k])
                 for j,k,p in qrow)
        num=5*Q*Q*lin+quad*(ku if high==(quad>0) else kl)
        out.append(-(-num//(25*Q*Q)) if high else num//(25*Q*Q))
    return out


def transport2(s,h,steps,n=100000):
    # Aligned rank one, g=.7. Integer bounds on all six squared couplings.
    kl,ku=6332573977,6332573978
    a=b=[j*j*Q//1000000 for j in (s,h,500,100,250,700)]
    D=n*Q
    def inc(y,p):return y-(-y*p//(D-p))
    lo=coeff(a,b,False,kl,ku)
    hi=coeff(a,b,True,kl,ku)
    maxima=b
    for i in range(steps):
        l=[min(p-Q,0) for p in lo]
        u=[max(p+Q,0) for p in hi]
        A=[x+x*p//D for x,p in zip(a,l)]
        B=[inc(y,p) for y,p in zip(b,u)]
        lo=coeff(A,B,False,kl,ku)
        hi=coeff(A,B,True,kl,ku)
        if min(A)<=0 or not all(-D<p<r<=z<q<D for p,q,r,z in zip(l,u,lo,hi)):
            raise RuntimeError("slab")
        a=[x+x*p//D for x,p in zip(a,lo)]
        b=[inc(y,p) for y,p in zip(b,hi)]
        maxima=[max(x,y) for x,y in zip(maxima,b)]
        if max(a[:5])>=125664*Q//10000:
            return i+1,a,b,maxima
    return steps,a,b,maxima


def contractions():
    # Independent representation counts, squared coupling conventions.
    C=(21,5,24,24,15,15,10,20,20,25,5,5,25,12,18)
    dims=(24,24,5,5,5,10,10,5,5,1,5,5,24,5,10)
    for i,(c,d) in enumerate(zip(C,dims)):
        trace=20+2+6+12+20 if d==24 else d
        yield 0,i,d,c,1440*trace*c
    for i,row in enumerate(C5):
        yield 1,i,*row
    yield 2,-360
    for p in range(21):
        i,j,_=QUAD[0][p]
        yield 4,i,j,*(r[p][2] for r in QUAD)


def phase_test():
    """Component contraction of the matter-only quartic on noncommuting data.
    Small Gaussian integers, exact in binary64. Only first Higgs components
    are needed, with all internal matter indices kept in the inner pair.
    """
    U=((1,1j,1+1j),(1j,2-1j,1),(1+1j,1,2j))
    D=((2j,0,1),(1-1j,1j,0),(0,2,-1))
    Z=((1,1j,2),(2,1+1j,1j),(1j,1,1))
    # Matter indices: ten 0..29, five-bar 30..44, singlets 45..47.
    # Higgs 48..52 and 53..57. Contract the symmetric cubic in a sparse basis.
    rows=[{} for _ in range(58)]
    def add(i,j,k,v):
        for a,b,c in ((i,j,k),(j,k,i),(k,i,j)):
            need((b,c) not in rows[a],"duplicate")
            rows[a][b,c]=rows[a][c,b]=v
    pairs=[(i,j) for i in range(5) for j in range(i+1,5)]
    for i in range(3):
        for j in range(3):
            for r,(a,b) in enumerate(pairs):
                add(10*i+r,30+5*j+b,53+a,D[i][j])
                add(10*i+r,30+5*j+a,53+b,-D[i][j])
                for q in range(r):
                    c,d=pairs[q]
                    if len({a,b,c,d})!=4:
                        continue
                    e=10-a-b-c-d
                    perm=(a,b,c,d,e)
                    sign=(-1)**sum(x>y for p,x in enumerate(perm) for y in perm[p+1:])
                    add(10*i+r,10*j+q,48+e,sign*U[i][j])
            for a in range(5):
                add(45+i,30+5*j+a,48+a,Z[i][j])
    def dagger(X):
        return tuple(tuple(w.conjugate() for w in v) for v in zip(*X))
    def mul(X,Y):
        return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*Y)) for r in X)
    def tr(X,Y):
        return sum(mul(X,Y)[j][j] for j in range(3))
    P,B,C,W=mul(U,dagger(U)),mul(D,dagger(D)),mul(dagger(D),D),mul(dagger(Z),Z)
    need(mul(P,B)!=mul(B,P) and mul(C,W)!=mul(W,C),"alignment")
    expected=18*tr(P,P)+24*tr(B,B)+6*tr(W,W)+24*tr(P,B)+8*tr(C,W)
    def inner(n,r):
        return sum(v*rows[r].get(k,0).conjugate() for k,v in rows[n].items())/2
    tensor=sum(w.conjugate()*inner(n,r)*u for i in (48,53)
               for (m,n),w in rows[i].items() for (l,r),u in rows[i].items() if l==m)
    need(expected.imag==0 and tensor==expected,"matter contraction")
    print("Mixed-flavor quartic contraction",int(expected.real))


def universal():
    """Two-loop comparison constants and integral for unrestricted orientations."""
    k,A,a,T=F("12.57"),F(".5625"),F(".35"),F(".03026")
    need(k>4*PHI and 157<16*PLO**2<16*PHI**2<158,"rounding")
    need(F("158.8")*A<3*157 and F("145.6")*k<12*157,"gauge drift")
    need(1/(1/F(".65")**2+15*T)>a,"gauge minimum")
    need(1/(1/F(".65")**2+15*F(".04308"))>F(".33")
         and F(".97")*F(".33")>F("1.04")*F(".307")
         and F(".04308")*F("1.04")<F(".04481"),"two-loop comparison")
    need(10*A/157<F(".04") and 7*A/157<F(".03"),"wavefunction")
    need(F("1.04")>2*F("5.8")*k/158 and
         F("4.8")*k*(F("1.04")-F("5.8")*k/158)<35,"mixed maximum")
    need(35-F(".97")*a*F("9.6")<32,"matter linear term")
    need(F("4.2")*k<53 and a*(10-(530+70*A)/157)>F("2.2"),"adjoint damping")
    # Quadratic upper bound after maximizing over y.
    q=F(158)/F("38.4")
    c=q-F("2.2")-F(14,3)
    b=1-2*q/79-F(".54")
    r=-F(1,79)+q/79**2
    need(r<0 and 4*c*r>b*b,"adjoint tangent")
    def upper(initial,linear,quad):
        t=linear*T
        term=total=F(1)
        for i in range(1,21):
            term*=t/i
            total+=term
        e=total+term*t/21/(1-t/22)
        den=1-quad*initial*(e-1)/linear
        need(den>0,"regular comparison")
        return initial*e/den
    rmax=upper(F("1.3825"),32,F("10.4"))
    pmax=upper(F("9.45"),14,F("1.62"))
    need(rmax<14 and pmax<35,"finite boxes")
    need(14*6+F("5.8")*k<157,"flavor sign")
    need((350+F("95.6")*k+2*F("87.28")*A)/157<F("19.6"),"gauge monotonicity")
    need(F("95.6")*A/158>F(".34") and
         F("87.28")*A*A/158-F("19.6")*A>F("-10.86") and
         F("65.28")/157<F(".416"),"y lower rates")
    need(F("1.95")**2>F("3.8"),"initial")
    def f(j):
        y=F(j,100)
        return (F("10.94")*y-F("10.86")-F(".416")*y*y
                +35*min(0,1-(70+F("11.6")*y-10*A)/157))
    total=tail=0
    for j in range(380,1257):
        m=min(f(j),f(j+1))
        need(m>0,"crossing rate")
        q=ceil(10**9/(j*m))
        total+=q
        if j>=400:
            tail+=q
    need(total<30_000_000 and tail<28_000_000,"crossing")
    print("Universal two-loop R,p caps, time bounds",float(rmax),float(pmax),total,tail)
    return 5,total,tail


def two_loop():
    # Aligned rank-one spot tests only.
    for s,h,n,k,limit in ((1500,1100,4308,0,2790),
                          (100,1750,3027,1,2960),
                          (100,2000,3026,1,None),
                          (700,1100,4308,1,1310)):
        steps,a,b,peak=transport2(s,h,n)
        if limit is None:
            need(steps<=2570 and a[k]>=125664*Q//10000,"two-loop hit")
        else:
            need(steps==n and max(peak)*10**6<Q*limit**2,"two-loop pass")
        print("Two-loop control",s,h,steps,"upper peaks",
              *[round(sqrt(x/Q),6) for x in peak])
    # Independent pointwise ratio for the zero-matter slice.
    for s,h in ((.7,1.1),(.1,2.),(.1,sqrt(4*pi))):
        X=(s*s,h*h,0.,0.,0.,.49)
        a,b=X[5],X[1]
        p,q=4.2*X[0],4.8*b
        sh=p*(-2*(p+b)+10*a)+b*(-2*q-.4*a)+70*a*a
        hh=q*(-q-p-b+10*a)+8.64*a*a
        f=sum(y*z for y,z in zip(Z5[1],X))/5
        g=sum(v*X[i]*X[j] for i,j,v in TERMS[1])/25
        need(abs(g-(sh+2*hh))<1e-9,"two-loop reduction")
        print("Local two-loop / one-loop beta_H, no matter",s,h,g/f/(16*pi*pi))


R=5000000
N=100000
DN=R*N
B=5*DN
Klo=62831800   # 4*3.14159
Khi=62832000   # 4*3.1416
FAMILIES=((0,0,0),(600,150,1000))
G2CAP=(1798000,1818000,1912000)


def rates(x,a):
    s,h,u,d,n=x
    return (63*s+15*h-150*a,21*s+53*h+15*u+20*d+5*n-98*a,
            24*h+45*u+20*d+5*n-96*a,24*h+15*u+50*d+5*n-84*a,
            24*h+15*u+20*d+35*n-48*a)


def bound(s,h,g2,fam,steps,upper,large=False):
    # All initial amplitudes in thousandths, squared gauge in millionths.
    A=g2*5
    x=tuple(5*a*a for a in (s,h,*FAMILIES[fam]))
    peak=x
    cut=24*R if large else (Klo if upper else Khi)
    for i in range(steps):
        if upper:
            m=3*(i+1)*A
            g=A-(m*A+DN+m-1)//(DN+m)
            n=max(rates(x,0))
            tube=tuple(y-(-y*n//(B-n)) for y in x)
            p=rates(tube,g)
            x=tuple(y-(-y*z//(B-z)) for y,z in zip(x,p))
        else:
            m=3*i*A
            g=A-m*A//(DN+m)
            tube=tuple(y+(-y*k*g)//B for y,k in zip(x,(150,98,96,84,48)))
            x=tuple(y+y*z//B for y,z in zip(x,rates(tube,g)))
        peak=tuple(max(y,r) for y,r in zip(peak,x))
        if max(x)>=cut:
            return i+1,0,*peak
    return steps,1,*peak


BRACKETS=(
    (100, ((1525,1530),(1475,1480),(1715,1720),(1675,1680))),
    (700, ((1490,1495),(1440,1445),(1685,1690),(1645,1650))),
    (1000,((1440,1445),(1395,1400),(1645,1650),(1605,1610))),
    (1200,((1385,1395),(1340,1350),(1605,1610),(1565,1575))),
    (1400,((1170,1180),(1145,1155),(1545,1550),(1510,1515))),
    (1500,((0,100),(0,100),(1500,1505),(1465,1470))))


def cases():
    for s,limits in BRACKETS:
        for j,(lo,hi) in enumerate(limits):
            k=4307 if j<2 else 3026
            if lo:
                yield (s,lo,490000,j%2,k+1,True)
            yield (s,hi,490000,j%2,k,False)
    # Wedge h+s/5>=2.26, three running windows.
    for i in range(10):
        s=1300+i*20
        h=2260-(s+20)//5
        for k,a in zip((3026,3200,3400),G2CAP):
            yield (s,h,a,0,k,False)
    yield (1250,1250,422500,1,4308,True)
    yield (700,1100,490000,1,4308,True)
    yield (100,2000,1690000,1,3027,True)
    yield (100,2000,1525225,0,3027,True)
    yield (1500,2000,1768900,0,3027,True,True)
    yield (1500,1100,490000,0,4024,False)
    yield (100,2000,490000,0,1700,True)
    yield (1200,1200,307000,1,4481,True)


def reference():
    check_scales()
    exclusions()
    yield from contractions()
    for j in range(6):
        c=tuple(int(k==j) for k in range(6))
        need(rates(c[:5],c[5])==tuple(row[j] for row in Z5[:5]),"rate matrix")
    need(tuple(3*y-x for x,y in zip(Z5[0],Z5[1]))==
         (0,144,45,60,15,-144),"adjoint cancellation")
    top=[0,0,0]
    for i,p in enumerate(cases()):
        row=bound(*p)
        need(row[1]==p[5],("classification",p,row))
        need(max(row[2:])<25*R,"headroom")
        if 46<=i<76:
            j=(i-46)%3
            top[j]=max(top[j],row[0])
        if i>=76:
            print("One-loop case",i,p,row[0],"peaks",
                  *[round(sqrt(u/R),6) for u in row[2:]])
        if i==77:
            x=row[2:]+(49*R//100,)
            abs_leg=max(sum(a*b for a,b in zip(leg,x)) for leg in LEG)
            need(abs_leg<5*R*16*PLO**2/10,"absolute wavefunction bound")
            print("Absolute wavefunction bound",abs_leg/(5*R*16*pi*pi))
        yield 3,i,*row
    print("Wedge, latest certified hit steps by time bin",*top)
    need(tuple(top)==(3014,3055,3269),"wedge steps")
    need(i==83 and max(row[2:])<9*R,"two-loop upper box")
    yield universal()
    phase_test()
    two_loop()


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U15 ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == rows, "component mismatch")


def mutations(meta, data, rows):
    changes = [("U15 fail 0", "U15 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    out=list(reference())
    need(len(out)==127,"row count")
    rows=["U15 "+" ".join(map(str,r)) for r in out]+["U15 fail 0"]
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print(f"PASS U15 | {len(out)} numeric records | {n} mutations rejected")


if __name__=="__main__":
    main()
