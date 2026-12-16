"""Q22.C. Exact rational Compton amplitudes and finite-field guest readback. Python 3.10+."""
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q22C_Compton"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "2209b56417ec63bae247347f76f864737ed06ce27b0e2fd3aef2f0825288519f",
    "source": "1e8042593e41879d70b31a9b1545faf4eecb33139bbfc6c89988255a8f44b236",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


class Z:
    """Gaussian rationals. Components are integers or fractions only."""
    __slots__ = ("r","i")

    def __init__(self, r, i=0):
        self.r,self.i = r,i

    def __add__(self, y):
        if isinstance(y,Z):
            return Z(self.r+y.r,self.i+y.i)
        return Z(self.r+y,self.i)

    __radd__ = __add__

    def __neg__(self):
        return Z(-self.r,-self.i)

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return y+(-self)

    def __mul__(self,y):
        if isinstance(y,Z):
            return Z(self.r*y.r-self.i*y.i,self.r*y.i+self.i*y.r)
        return Z(self.r*y,self.i*y)

    __rmul__ = __mul__

    def real(self):
        need(self.i==0 and isinstance(self.r,(int,F)), "expected a rational")
        return F(self.r)


I = Z(0,1)
P = 1000003


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scale(r,x):
    return tuple(r*a for a in x)


def sub(x,y):
    return add(x,scale(-1,y))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def mink(x,y):
    return dot(x[1:],y[1:])-x[0]*y[0]


def cross(u,v):
    x,y,z=u
    a,b,c=v
    return y*c-z*b,z*a-x*c,x*b-y*a


# Four-vectors have raised indices. A two-form is (electric,magnetic)
# stored in one 6-tuple. In particular E_i=B_{0i}.
def pair(U,V):
    return dot(U[3:],V[3:])-dot(U[:3],V[:3])


def star(U):
    return U[3:]+scale(-1,U[:3])


def contract(q,U):
    e,b=U[:3],U[3:]
    return (dot(q[1:],e),*sub(scale(q[0],e),cross(q[1:],b)))


def wedge(p,a):
    return sub(scale(a[0],p[1:]),scale(p[0],a[1:]))+cross(p[1:],a[1:])


def current(k,p,a,U,keep):
    # Divide out -i*kappa. Use the on-shell source collapse at b=1.
    base=scale(2*mink(p,a),U)
    x=contract(a,U)
    if keep:
        return sub(base,wedge(add(k,p),x))
    return sub(sub(base,wedge(p,x)),wedge(a,contract(k,U)))


def exchange(k,p,a,U,l,h,d,V,keep):
    q=add(k,p)
    D=mink(q,q)+1
    need(D!=0, "outside real Compton kinematics")
    J=current(k,p,a,U,keep)
    R=current(l,h,d,V,keep)
    pole=-pair(J,R)
    extra=-mink(contract(q,J),contract(q,R))
    return (pole+extra)*F(1,D),pole*F(1,D)


def angle(w,j):
    if j==7:
        return F(1-w*w,1+w*w),F(2*w,1+w*w)
    return F((-5,-4,-3,0,3,4,5)[j],5), F((0,3,4,5,4,3,0)[j],5)


def test(w,j,mode):
    K,E=(w-F(1,w))/2,(w+F(1,w))/2
    c,t=angle(w,j)
    k,p=(K,0,0,K),(E,0,0,-K)
    l,h=(-K,-K*t,0,-K*c),(-E,K*t,0,K*c)
    a,d=(0,1,I,0),(0,c,-I,-t)
    u,v=(1,-I,0),(c,I,-t)
    if mode==1:
        a=k
    if mode==2:
        d=l
    if mode==3:
        a=add(a,k)
    U,V=scale(K,u)+scale(I*E,u),scale(K,v)+scale(-I*E,v)
    need(c*c+t*t==1 and E*E-K*K==1 and E+K==w, "inputs")
    S,badS=exchange(k,p,a,U,l,h,d,V,mode!=4)
    X,badX=exchange(l,p,d,U,k,h,a,V,mode!=4)
    sea=(-2*mink(a,d)*pair(U,V)+mink(contract(d,U),contract(a,V))
         +mink(contract(a,U),contract(d,V)))
    # The contact basis includes parity-odd products. F1 and F2 are
    # external field strengths. The four on-shell polarizations each
    # omit 1/sqrt(2), so divide by four at output.
    F1,F2=scale(I,wedge(k,a)),scale(I,wedge(l,d))
    def gram(A,B):
        return (pair(F1,A)*pair(F2,B)+pair(F2,A)*pair(F1,B))*F(1,4)
    H=K*K*(w*w+(1-c)**2/(4*w*w)) if mode not in (1,2) else F(0)
    need(gram(U,V).real()==H and gram(star(U),star(V)).real()==H, "Gram")
    need((gram(star(U),V)+gram(U,star(V))).real()==0, "odd contact")
    need(pair(F1,F2).real()==pair(F1,star(F2)).real()==0, "photon pairing")
    values=[x.real()/4 for x in (S,X,sea,badS,badX)]
    if mode==0:
        need(values[0]==-(E*w)**2*c, "algebraic exchange")
        need(values[3]*(1-w*w)==values[0], "numerator control")
        need(values[2]==-(E**2*(c*c-2*c+5)-K**2*(c*c+6*c-3))/4,"seagull")
    return (*values[:3],8*H,*values[3:])


def residues(values):
    for y in values:
        yield (y.numerator*pow(y.denominator,-1,P))%P
        yield 0


def expected():
    need(P%4==3 and all(P%n for n in range(2,1001)), "field")
    rows=[]
    archive={}
    missed=empty=omitted=0
    energies=(2,3,9,17,64,257)
    for w,j,mode in product(energies,range(8),range(5)):
        values=test(w,j,mode)
        archive[w,j,mode]=values
        direct,crossed,contact,gram,bs,bu=values
        if mode in (1,2):
            need(direct+crossed+contact==gram==0, "Ward")
            missed+=int(bs+bu+contact!=0)
            empty+=int(direct+crossed!=0)
        if mode==3:
            ordinary=archive[w,j,0]
            need(sum(values[:4])==sum(ordinary[:4]), "gauge shift")
        if mode==4:
            omitted+=int(sum(values[:3])!=sum(archive[w,j,0][:3]))
        rows.append("Q22C "+" ".join(map(str,(w,j,mode,*residues(values)))))
    print("Ward failures from a defective inverse / deleted seagull",missed,empty,"of 96")
    print("Changed physical amplitudes after cubic deletion",omitted,"of 48")
    need(missed and empty and omitted,"negative controls")
    # Divide by H to eliminate the exact one-dimensional contact.
    for w in energies:
        def contrast(mode,lam):
            def normalized(j):
                vals=archive[w,j,mode]
                return 8*(sum(vals[:3])/vals[3]+lam)
            return normalized(4)-normalized(2)
        delta=contrast(0,0)
        need(delta==contrast(0,10**6), "contact cancellation")
        print(f"W={w:3d}  two-angle difference {float(delta): .9f}   b=0 {float(contrast(4,0)): .9f}")
    need(abs(delta+F(6,5))<F(1,1000),"high energy control")
    need(abs(contrast(4,0))<F(1,1000),"deleted interaction control")
    # For direct, seagull and contact, c times each amplitude is a
    # cubic at most. Simpson's rule integrates it exactly. The crossed
    # exchange is rational in c, so it is excluded from this check.
    for w in energies:
        K,E=(w-F(1,w))/2,(w+F(1,w))/2
        def pi_times_first(index):
            return (archive[w,6,0][index]-archive[w,0,0][index])/96
        need(pi_times_first(0)==-(E*w)**2/48, "direct moment")
        need(pi_times_first(2)==(E*E+3*K*K)/96, "seagull moment")
        need(pi_times_first(3)==-(K/w)**2/12, "quartic moment")
    # Near threshold the polarized Thomson limit is independent of
    # the algebraic quartic. Here the example value of lambda is one.
    eps=F(1,10**8)
    for j in range(8):
        c,_=angle(1+eps,j)
        value=sum(test(1+eps,j,0)[:4])
        need(abs(value+(1+c)**2/2)<3*eps, "soft photon control")
    return rows+["Q22C fail 0"]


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
    need(s.count("starting Research (22440 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q22C ")]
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
    print("Passed Ward, gauge-shift, moment, quartic and auxiliary checks.")


if __name__=="__main__":
    main()
