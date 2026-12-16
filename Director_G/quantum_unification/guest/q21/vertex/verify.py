"""Q21.C. Check the tensor and vector vertices, Ward identities and pole. Python 3.10+."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q21C_Vertex"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "ddf3db2e662cd5c8ffbf42ca9c5a84891ec0091aff6f7e9f8f90ffcbf8b5c777",
    "source": "a67d77af2a88823208fec913dca43a21b6cdaedacfd5653e70cc68f1e3d9b466",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


# Gaussian integers here remain small. The extra real path controls
# use exact dyadic fractions. All products are bilinear.
def dot(x, y):
    return sum(a*b for a,b in zip(x[1:],y[1:])) - x[0]*y[0]


def opposite_sum(p, k):
    return tuple(-x-y for x,y in zip(p,k))


def external(e,h,j,l):
    k = (0,1,h*1j,0)
    p = (e,0,0,0)
    q = opposite_sum(p,k)
    v = [(e,1,0,0), (1j*e*h,0,1,0), (0,0,0,1), (1j*e*h,0,1,1j)][j-1]
    a = [(e,0,0,1), (-e,0,0,1), (0,0,0,1), k, (e,1,1j*h,1)][l]
    need((dot(q,q),dot(k,k),dot(q,v),dot(k,a)) == (-1,0,0,0), "kinematics")
    if l==0 and e==h:
        # Lowered f ordered 01,02,03,12,13,23 and ε0123=+1.
        f = tuple((-1 if r==0 else 1)*(k[r]*a[s]-k[s]*a[r])
                  for r in range(4) for s in range(r+1,4))
        star = (f[5],-f[4],f[3],-f[2],f[1],-f[0])
        need(star == tuple(1j*x for x in f), "photon helicity")
    return k,p,q,v,a


def predicted(e,h,i,j,l):
    k,p,q,v,a = external(e,h,j,l)
    u = tuple(int(n==i) for n in range(4))
    w,x,y = dot(p,a),dot(k,u),dot(k,v)
    base = -2*w*dot(u,v)
    spin = x*dot(a,v)-y*dot(a,u)
    higher = 2*w*x*y
    return base+spin, base+2*spin, base+spin, higher-spin, base+higher


def ints(values):
    for v in values:
        for x in (v.real,v.imag):
            need(int(x)==x, "nonintegral output")
            yield int(x)


def expected():
    rows = []
    # Neither the charge nor the spin or cubic-momentum term depends
    # on a simultaneous Lorentz transformation. Do not transform here.
    for e,h,b,i,j,l in product((-1,1),(-1,1),range(2),range(1,4),range(1,5),range(5)):
        values = predicted(e,h,i,j,l)
        rows.append("Q21C "+" ".join(map(str,(e,h,b,i,j,l,*ints(values)))))
    return rows+["Q21C fail 0"]


def pole_path():
    # (r,2/r) on the real physical line and at the charged pole.
    for r,s in [(1,2),(2,1),(4,.5),(-1+1j,-1-1j)]:
        E,Y = (r+s)*.5, (r-s)*.5
        need(r*s==2 and E*E-Y*Y==2, "path")
        k,kp = (1,1,0,0),(-1,1,0,0)
        q,qp = (E,-1,Y,0),(-E,-1,-Y,0)
        a,ap = (0,0,-1j,1),(0,0,1j,1)
        v,vp = (0,0,0,1),(0,-1j*Y,1j,0)
        for m,u,n in [(q,v,-1),(qp,vp,-1),(k,a,0),(kp,ap,0)]:
            need(dot(m,m)==n and dot(m,u)==0, "mass shell or polarization")
        need(all(sum(t)==0 for t in zip(k,kp,q,qp)), "momentum")
        if r.imag==0:
            need(E>1 and dot(q,k)<0 and dot(q,kp)>0, "real physical region")
            continue
        need((dot(q,k),dot(q,kp),dot(k,kp))==(0,-2,2) and Y!=0, "simple isolated pole")
        for sign,ph,ext,pol,light,j in ((1,k,q,v,a,3),(-1,kp,qp,vp,ap,1)):
            def boost(t):
                return (1j*t[2],t[1],1j*t[0],t[3])
            data = (ph,opposite_sum(ph,ext),ext,pol,light)
            need(tuple(map(boost,data)) == external(sign,sign,j,0), "continued pole")


def check_values(rows):
    data = {}
    for row in rows[:-1]:
        numbers = list(map(int,row.split()[1:]))
        e,h,b,i,j,l = numbers[:6]
        P,Y,H,C,B = (r+1j*t for r,t in zip(numbers[6::2],numbers[7::2]))
        need(P == H and H+C == B, "Pauli-term deletion")
        data[e,h,b,i,j,l] = P,Y,B
        if l==3:
            need((P,Y,B)==(0,0,0), "Ward")
        if l==4:
            need((P,Y,B)==data[e,h,b,i,j,0], "gauge shift")
        if b:
            need((P,Y,B)==data[e,h,0,i,j,l], "Lorentz")
    need(len(data)==480, "unique cases")
    for b in (0,1):
        need(data[1,1,b,3,3,0]==(2,2,2), "charge")
        need(data[1,1,b,1,3,2]==(1,2,0), "spin")
        need(data[1,1,b,1,4,0]==(0,0,-2j), "independent higher term")
        for l,j,want in [(0,1,(-2,-8,0)), (2,3,(2,8,0))]:
            legs = [(data[1,1,b,i,3,l], data[-1,-1,b,i,j,l]) for i in range(1,4)]
            sums = tuple(sum(L[t]*R[t] for L,R in legs) for t in range(3))
            need(sums==want, "charged-pole residue")
            if not b:
                print("Spin sum Proca, Yang-Mills, tensor", tuple(int(s.real) for s in sums))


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
    need(s.count("starting Research (9184 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q21C ")]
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
    check_values(rows)
    pole_path()
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} mutations.")
    print("Checked gauge, Lorentz, charge, deletion, helicity and pole-path controls.")


if __name__=="__main__":
    main()
