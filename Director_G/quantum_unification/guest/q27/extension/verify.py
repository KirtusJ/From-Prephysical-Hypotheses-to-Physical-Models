import hashlib
import json
import re
from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q27A_Extension"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


V = ((-3,-1,2,2),(1,1,0,-2),(1,-1,-1,1),(1,1,-1,-1))
U = ((0,-2,1,1),(0,0,1,-1),(0,2,-2,0))
I = range(4)


def laurent():
    # Laurent weights (y2,y3,y4) from G,H,K and the two dual monomials.
    G = {0:1,2:1}
    H = {0:1,2:-1}
    alpha = {(i,0,-1):v for i,v in G.items()}
    beta = {(i,-1,1):G[i]+2*H[i] for i in G}
    beta[1,-2,1] = -3
    beta.update({(i,-2,0):-G[i]+2*H[i] for i in G})
    beta[1,-1,0] = 3
    residual = {}
    for (u,b),(v,a) in product(beta.items(),alpha.items()):
        key = tuple(i+j for i,j in zip(u,v))
        residual[key] = residual.get(key,0)+a*b
    rx = {k:v for k,v in residual.items() if k[-1]>=0}
    ry = {k:-v for k,v in residual.items() if k[-1]<0}
    need(len(residual)==10 and all(residual.values()),"uncorrected residual")
    need(all(t[-1]>=0 for t in rx) and all(t[-1]<=-1 for t in ry),"regular patches")
    return alpha,beta,rx,ry


def sample(pt):
    (x,y),(u,v),(s,t) = pt
    G,H,K = x*x+y*y,x*x-y*y,x*y
    e,f = Fraction(1,u*u*v),Fraction(1,u*v*v)
    g = G*(e*t-f*s)+2*H*(e*t+f*s)+3*K*(e*s-f*t)
    p = (G+2*H)*e-3*K*f
    q = (2*H-G)*f+3*K*e
    return Fraction(G,s*t),g,p*G/s,-q*G/t


def actions(data):
    for vals in product((1,2,3),repeat=6):
        pt = list(zip(vals[::2],vals[1::2]))
        a,b,l,r = sample(pt)
        need(l-r==a*b,"gluing")
        need(sample([(x,-y) for x,y in pt])==(-a,b,-l,-r),"raw sign")
        need(sample([(y,x) for x,y in pt])==(a,-b,r,l),"raw swap")
        for poly,(i,j),ref in zip(data,((1,0),(2,1),(2,0),(2,0)),(a,b,l,r)):
            total = Fraction()
            for powers,c in poly.items():
                v = Fraction(c)
                for h,((x,y),d) in enumerate(zip(pt,powers),1):
                    v *= Fraction(x)**(U[i][h]-U[j][h]-d) * Fraction(y)**d
                total += v
            need(total==ref,"homogeneous form")


def gluing():
    alpha,beta,l,r = data = laurent()
    actions(data)
    a,b,left,right = ([(i,j,*k,c) for k,c in poly.items()]
                      for poly,(i,j) in zip(data,((2,1),(3,2),(3,1),(3,1))))
    for t,entries in enumerate((a,b+left,b+right,b+left+a)):
        for entry in entries:
            yield [0,t,*entry]
    untwisted = len(a)+len(left)+len(right)
    yield [1,len(l)+len(r),0,untwisted,0,untwisted,0]


def multiplicities():
    # Sym^2 E times det E omits the trivial character in alpha.
    chi = [(1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1)]
    def mult(tr,ch):
        dot = sum(x*y for x,y in zip(tr,chi[ch]))
        need(dot%4==0,"multiplicity")
        return dot//4
    for i,j in product(I,repeat=2):
        k = i^j
        yield [2,i,j,k,mult((3,-1,-1,-1),i^j),mult((12,0,0,0),j^k)]


def chern(lines):
    # Sum-of-squares formula paired with upstairs hyperplanes.
    need(all(sum(row)==0 for row in lines) and all(sum(col)==0 for col in zip(*lines)),
         "symmetric slope or determinant")
    return [sum(sum(t*t for t in row)-2*row[i]**2 for row in lines) for i in I]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def stability(du):
    # All hidden slope sums and moments depend affinely on the imported
    # polarization shift. Check strict signs at 0 and weak signs at 4.
    for w in (0,4):
        mu = [dot(row,[du[0]-w,du[1],du[2]-w,du[3]]) for row in U]
        need(sum(max(k,0) for k in mu)<3*6,"divisor bound")
        for mask in range(1,7):
            selected = {i for i in range(3) if mask&(1<<i)}
            if all(i+1 in selected for i in selected if i<2):
                deg = sum(mu[i] for i in selected)
                need(deg<0 if not w else deg<=0, "proper subobject")
        need(mu[2]==0 if w else mu[2]<0,"boundary control")
        raw = [x+dot(line,du) for x,line in zip(mu,U)]
        z = (w-32,16+w,16-2*w)
        need(all(x+y==0 for x,y in zip(raw,z)), "perturbed hidden moments")


def integrated():
    terms = list(combinations_with_replacement(I,2))
    # kappa_i = S^2 - 2 sum r_j^2 + 4 r_i^2.
    for i in I:
        yield [3,i,*(2 if x!=y else 4*(x==i)-1 for x,y in terms)]
    cv,cu = chern(V),chern(U)
    need(all(x+y==24 for x,y in zip(cv,cu)),"Bianchi")
    du = [x-12 for x in cu]
    need(du==[4,-12,-8,0],"polarization")
    hidden = [2*dot(row,du) for row in U]
    x,y = hidden[0],-hidden[2]
    need(x>0 and y>0,"positive flows")
    need(sum(hidden)==0,"tree")
    for b,(lines,c) in enumerate(((V,cv),(U,cu))):
        yield [4,b,*c]
        for j,line in enumerate(lines):
            q = [4*line[i] if i==l else 0 for i,l in terms]
            s = dot(du,line)
            f = dot([n-12 for n in c],line)
            z = (-x,x-y,y)[j] if b else 0
            need(s+f+z==0,"D-term")
            yield [5,b,j+1,*q,0,s,f,z,s+f+z]
    stability(du)


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q27A ")]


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
    changes = [("Q27A fail 0", "Q27A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    stem = HERE / "logs" / APP
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    data = stem.with_suffix(".serial").read_bytes()
    references = [*gluing(),*multiplicities(),*integrated()]
    need(len(references)==67,"coverage")
    rows = ["Q27A "+" ".join(map(str,r)) for r in references]+["Q27A fail 0"]
    check(meta, data, rows)
    count = mutations(meta, data, rows)
    print(f"PASS Q27.A | equivariant Laurent gluing, 729 samples, 16 twists, all moments | {count} mutations rejected")


if __name__ == "__main__":
    main()
