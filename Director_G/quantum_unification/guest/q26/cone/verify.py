"""Q26.C. Arrow cones, rank witnesses and signed D equations. Python 3.10+."""
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q26C_Cone"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "2d58f0ef91d9531d35b1b0f70da91636568f719ff73143842cfee73ffc7a01e6",
    "source": "068eb6cfed8e1ef4bac458ec21dbed03d36ee62dda56fc1c8a44ea3a583bcd57",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


V = [[-2,0,1,1],[0,-1,0,1],[1,0,1,-2],[1,1,-2,0]]
U = [[-2,-2,2,2],[0,2,-1,-1],[1,-1,0,0],[1,1,-1,-1]]
K = V + U
F0 = (0, -8, 0, 8, 16, -16, 8, -8)
LEFT = ((-4, 3, 1, 0, 2, 3, -3, -2),
        (1, -2, 0, 1, 0, -1, 1, 0),
        (0, 0, 0, 0, 1, -3, -3, 5))
NAMES = "V12 V13 V31 V32 V43 U12 U13 U32 U34 U21 U14 U41".split()


def edge(name):
    offset = 4 if name[0]=="U" else 0
    return tuple(offset+int(i)-1 for i in name[1:])


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def rank_mod101(matrix):
    M = [list(row) for row in matrix]
    idx = 0
    for j in range(len(M[0])):
        s = next((r for r in range(idx,len(M)) if M[r][j]%101), None)
        if s is None:
            continue
        M[s], M[idx] = M[idx], M[s]
        v = pow(M[idx][j], -1, 101)
        for r in range(idx+1,len(M)):
            q = v*M[r][j]%101
            if q:
                M[r] = [(x-q*y)%101 for x,y in zip(M[r],M[idx],strict=True)]
        idx += 1
    return idx


def singlets():
    def basis(k):
        return list(product(*(range(abs(d+1)) for d in k)))

    def coefficient(t):
        if not all(0<=e<=2 for e in t) or sum(t)%2:
            return 0
        h = sum(e*3**i for i,e in enumerate(t))
        h = min(h,80-h)
        return 1+(h**3+2*h)%13

    dims = {}
    for label,rows in (("V",V),("U",U)):
        for a,b in product(range(4),repeat=2):
            if a==b:
                continue
            name = f"{label}{a+1}{b+1}"
            r = [x-y for x,y in zip(rows[a],rows[b],strict=True)]
            s = [x-2 for x in r]
            h = lambda k,d: len(basis(k)) if sum(x<0 for x in k)==d else 0
            need(not h(s,1), "no H1 source")
            mult = 0
            if h(s,2) and h(r,2):
                need(all((x<0)==(y<0) for x,y in zip(r,s)), "H2 signs")
                mat = [[coefficient([(i-j) if d>=0 else (j-i)
                                     for i,j,d in zip(target,source,r)])
                        for source in basis(s)] for target in basis(r)]
                mult = rank_mod101(mat)
                need(mult==min(len(mat),len(mat[0])), ("rank",name,mult))
            n = h(r,1)+h(s,2)-mult
            if n:
                need(n%4==0,"index")
                dims[name]=n//4
    need(dims==dict(zip(NAMES[:9],[1,2,2,4,3,3,2,4,1])), ("generic H1",dims))


def projected():
    C = [tuple(row[a]-row[b] for row in LEFT) for a,b in map(edge,NAMES)]
    T = tuple(-dot(row,F0) for row in LEFT)
    return C,T


def statuses():
    # Polar feasibility. Include the coordinate planes so each orthant
    # is pointed even if the enabled columns have rank below three.
    C,T = projected()
    planes = C+[(1,0,0),(0,1,0),(0,0,1)]
    flags = [3]*4096
    for z in {cross(a,b) for a,b in product(planes,repeat=2)}:
        s = dot(z,T)
        if not s:
            continue
        forbid = sum(1<<j for j,c in enumerate(C) if dot(c,z)<0)
        for mask in range(4096):
            if not mask & forbid:
                flags[mask] &= (1 if s>0 else 2)
    return flags


def expected():
    C,T = projected()
    rows = [f"Q26C P {i} {x} {y} {z}" for i,(x,y,z) in enumerate(C+[T])]
    flags = statuses()
    for start in range(0,4096,128):
        fields = [sum(flags[i+j]<<(2*j) for j in range(8))
                  for i in range(start,start+128,8)]
        rows.append(f"Q26C B {start} "+" ".join(map(str,fields)))
    rows.append("Q26C N "+" ".join(str(flags.count(i)) for i in range(4)))
    return rows+["Q26C fail 0"]


def witness(sign,values):
    need(all(k in NAMES and v>0 for k,v in values.items()),"input flows")
    force = [0]*8
    arcs = []
    for name,v in values.items():
        a,b = edge(name)
        arcs.append((a,b))
        force[a] += v
        force[b] -= v
    tree = tuple(-sign*x-y for x,y in zip(F0,force,strict=True))
    a,b,c = tree[:3]
    d = (F(c-a,3),-b,F(2*c+a,3),0)
    need(tuple(dot(row,d) for row in K)==tree,("D",values,d,tree))
    ranks,closed,ordinary = [],[],[]
    for offset in (0,4):
        where = set(range(offset,offset+4))
        local = [(a,b) for a,b in arcs if a in where]
        if not local:
            continue
        incidence = [[int(i==a)-int(i==b) for i in sorted(where)] for a,b in local]
        ranks.append(rank_mod101(incidence))
        need(ranks[-1]==3, ("disconnected",local))
        cuts = 0
        good = True
        for m in range(1,15):
            A = {i for i in where if (1<<(i-offset)) & m}
            if any(b in A and a not in A for a,b in local):
                continue
            cuts += 1
            need(sum(force[i] for i in A)>0,"corrected cut")
            good &= sum(tree[i] for i in A)<0
        closed.append(cuts)
        ordinary.append(good)
    return d,tree,closed,ordinary


def certificate():
    singlets()
    need(rank_mod101(LEFT)==3 and rank_mod101(K)==3,"ranks")
    need(all(sum(q[:4])==sum(q[4:])==0 for q in LEFT),"traceless")
    need(all(dot(q,r)==0 for r in zip(*K) for q in LEFT),"left")
    need(all(sum(row)==0 for row in K),"right")
    need(projected()[1]==(48,-48,0),"target")
    flags = statuses()
    for jump in (0,512,3072,3584):
        need(flags[31]==2,"visible")
        need(flags[480+jump]==2+(jump==3584),"hidden alone")
        need(flags[511+jump]==2+(jump!=0),"both")
    need([flags.count(k) for k in range(4)]==[261,43,2555,1237],"flags")
    samples = [
        (+1, dict(V12=1,V13=53,V43=1,U21=52,U13=54,U34=1)),
        (+1, dict(V12=1,V31=106,V43=1,U41=104,U32=1,U34=52)),
        (+1, dict(V12=1,V31=2,V43=3,U21=35,U13=17,U41=18)),
        (+1, dict(U21=32,U13=16,U41=16)),
        (-1, dict(V12=16,V31=16,V43=16)),
        (-1, dict(U12=16,U13=16,U32=16,U34=16)),
        (-1, dict(V12=4,V13=8,V43=16,U12=12,U13=12,U34=12)),
        (0, dict(V12=1,V13=5,V43=1,U21=4,U13=6,U34=1)),
        (0, dict(V12=1,V31=10,V43=1,U41=8,U32=1,U34=4)),
    ]
    for s,values in samples:
        d,tree,closed,ordinary = witness(s,values)
        if s>=0:
            need(all(ordinary), "tree closed cuts")
        if s==-1 and len(closed)==2:
            need(not all(ordinary), "distinguish slope conventions")
        print(s, ",".join(f"{k}={v}" for k,v in values.items()),
              "d",tuple(map(str,d)), "tree",tree,"cuts",closed,"ordinary",ordinary)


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
    need(s.count("starting Research (25856 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q26C ")]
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
    certificate()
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
    print("Verified generic ranks, all 4096 allowed sets with both FI signs, and 9 D witnesses.")


if __name__=="__main__":
    main()
