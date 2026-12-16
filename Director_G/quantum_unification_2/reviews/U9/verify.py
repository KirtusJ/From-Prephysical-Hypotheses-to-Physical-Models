"""U9. Tree supergravity vacuum arithmetic. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U9_Vacuum"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "1290bdbdbfde5aea2f63efa5e48fc6eafbab9d9421ddf7db0c1754e3024370a8",
    "source": "60452e4752fab850faa8e6763b6994073cd120a3c572e9a44cd450c92aeb7d3c",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * x * determinant(tuple(row[:j]+row[j+1:] for row in a[1:]))
               for j, x in enumerate(a[0]) if x)


def resultant_disc(a, b, c, d):
    if not a:
        return resultant_disc(d,c,b,a) if d else (b*c)**2
    # Sylvester resultant of the cubic and its derivative.
    rows = ((a,b,c,d,0), (0,a,b,c,d),
            (3*a,2*b,c,0,0), (0,3*a,2*b,c,0), (0,0,3*a,2*b,c))
    q,r = divmod(-determinant(rows), a)
    need(r == 0, "discriminant division")
    return q


def cubic():
    disc = (resultant_disc(*ab) for ab in product(range(-2,3),repeat=4))
    ds = list(disc)
    need(resultant_disc(1,0,0,1) == -27 and resultant_disc(1,0,0,0) == 0, "basepoint")
    # Exact vanishing of the Lie derivatives under the two infinitesimal
    # shears and the Cartan generator. This upgrades the finite controls.
    monomials = {(0,2,2,0):1, (1,0,3,0):-4, (0,3,0,1):-4,
                 (2,0,0,2):-27, (1,1,1,1):18}
    for shifts in (((1,0,3),(2,1,2),(3,2,1)), ((0,1,1),(1,2,2),(2,3,3)),
                   ((0,0,3),(1,1,1),(2,2,-1),(3,3,-3))):
        deriv = {}
        for powers,k in monomials.items():
            for i,j,weight in shifts:
                if powers[i]:
                    a = list(powers)
                    a[i] -= 1
                    a[j] += 1
                    key = tuple(a)
                    deriv[key] = deriv.get(key,0)+k*powers[i]*weight
        need(not any(deriv.values()), "SL2")
    return 2*5**5, sum(bool(d) for d in ds), sum(d*d for d in ds)


def mul(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(4))


def add(*terms):
    return tuple(sum(t) for t in zip(*terms))


def scale(c,a):
    return tuple(c*x for x in a)


def diff(a):
    return (a[1],2*a[2],3*a[3],0)


def radial(t):
    # Cubic jets over Q. v=sqrt(3)/24, x=sqrt(3)*y, P=sqrt(3)*p.
    # On a real or imaginary axis take ybar=sign*y before multiplication
    # but only AFTER differentiation. Use the original rational K and W.
    one=(F(1),0,0,0)
    y=(0,1,0,0)
    z=add(one,scale(24,y))
    z2=mul(z,z)
    q=add(mul(z2,z2),scale(-1,one))
    q2=mul(q,q)
    p=scale(F(1,24),add(scale(F(1,4),q),scale(-F(3,32),q2),scale(F(7,128),mul(q,q2))))
    p2=mul(p,p)
    w=add(one,scale(3,p),scale(3,p2),scale(t,mul(p,p2)))

    def conj(a,sign):
        return tuple(c*sign**i for i,c in enumerate(a))

    def axis(sign):
        k_derivative=add(scale(sign,y),scale(F(1,24),add(one,scale(-1,diff(p)))))
        d=add(scale(F(1,3),diff(w)),mul(k_derivative,w))
        h=add(mul(d,conj(d,sign)),scale(-1,mul(w,conj(w,sign))))
        need(h[:2] == (0,0), "flat and stationary")
        return h[2]

    real,imag=axis(1),axis(-1)
    holo=(real+imag)/4
    mixed=(real-imag)/2
    need(mixed==2 and -imag>0 and (real>0)==(t==1), "radial Hessian")
    return tuple(128*a/F(24)**max(0,i-1) for i,a in enumerate(p)), (t,0,0,0,holo,mixed,holo)


def visible(a,b):
    # Eigenvalues from diagonal and holomorphic mass entries.
    bulk=16*((a+F(b,4))**2+1)
    split=16*(-a+F(b,2))
    need(bulk>=abs(split), "visible stability")
    need((bulk==abs(split))==(a==0 and b==-4), "Goldstone")
    return a,b,bulk+split,bulk-split


def expected():
    def line(key,fields):
        need(all(int(v)==v for v in fields), key)
        return "U9 "+key+" "+" ".join(str(int(v)) for v in fields)
    root,good=radial(1)
    _,bad=radial(-1)
    result=[line("cubic",cubic()),line("root",root),line("hidden",good),line("hidden",bad)]
    for a,b in ((-1,-4),(5,-4),(-5,-4),(0,-4),(0,0),(0,3),(5,3),(5,0),(-5,0)):
        result.append(line("visible",visible(10**6*a,b)))
    return result+["U9 fail 0"]


def controls():
    M, V, m = 2435*10**15, 3*10**15, 10**6
    wg_scale=F(5*V**3,M**2)
    need(22768574307<wg_scale<22768574308 and
         F(43920,10**9)<m/wg_scale<F(43921,10**9), "adjoint W")
    # m_lambda generators from the normalized trace, with hypercharge
    # weights proportional to Y^2, then SU(2), SU(3).
    eig=(2,2,2,-3,-3)
    need(sum(eig)==0 and sum(x*x for x in eig)==30 and
         sum(x**3 for x in eig)==-30, "adjoint")
    coeff=(F(sum(x**3 for x in eig),30),eig[-1],eig[0])
    need(coeff==(-1,-3,2), "gauge kinetic")
    # At w'_g=0 a possible hidden D uplift still obeys |1+gamma|<=2
    # at Minkowski. At C=0 compare the exact algebraic G_z / z ratio.
    ratio=-F(V,m)
    need(abs(ratio)>2 and 30*F(V,M)**2<1/F(103),"heavy radial")
    for R in (ratio,-ratio):
        u=F(3,2-R)
        need(u+R*u-3*(u-1)==0 and F(3,abs(R)+2)<=abs(u)<=F(3,abs(R)-2), "stationary ratio")
        need(len({c*u for c in coeff})==3,"universal cancellation")
    # Gauge slice. Omit common phase of Jy. Entries in ordinary monomial
    # basis, norm weight 1/binom(3,i), using 2J on sqrt(2)*e.
    e=(1,0,0,1)
    X,Y,Z=(0,3,3,0),(0,3,-3,0),(3,0,0,-3)
    def dot(a,b):
        return sum(F(s*t,n) for s,t,n in zip(a,b,(1,3,3,1)))
    need(dot(e,e)==2 and all(dot(e,v)==0 for v in (X,Y,Z)), "D flatness")
    gram=[[dot(a,b)/8 for a in (X,Y,Z)] for b in (X,Y,Z)]
    need(gram==[[F(3,4),0,0],[0,F(3,4),0],[0,0,F(9,4)]],"Higgs rank")
    need(sum(F(j,2)**2 for j in (-3,-1,1,3))==5, "hidden SU2 index")
    need(10-15+5==10-5*3**3+5**3==3-3==0,"parity charges")
    # Optional adjoint Holomorphic K jet, in units of V.
    p,d=2,-3
    def slope(t):
        s=F(t-p,d-p)
        return -p+(p-d)*(3*s*s-2*s**3), -6*s*(1-s)
    need(slope(p)==(-p,0) and slope(d)==(-d,0) and
         F(slope(p)[0]-slope(d)[0],p-d)==-1,"K jets")
    need(visible(0,3)[2:]==(49,1),"doublets")
    print("Adjoint scale %.7g GeV. Relative PeV residual %.7g." %
          (wg_scale,m/wg_scale))


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (9192 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U9 ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def mutations(rows):
    yield rows[:-1]
    yield rows+[rows[0]]
    yield rows[::-1]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                yield rows[:i]+[" ".join(fields)]+rows[i+1:]


def main():
    controls()
    want = expected()
    rows = read_guest()
    compare(rows,want)
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} mutations.")
    print("PASS U9. Conditional supergravity vacuum and stability checks.")


if __name__=="__main__":
    main()
