"""Charge and masslessness tests on the U4N visible orbits. See Hypercharge.md."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F
import hashlib
from math import prod
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "checks"))
from evidence import formal, need, payload
from u4k import ALL, dot, e8_twice, caps

D = ((1,0,0,-3),(0,-1,2,1),(0,0,-1,1),(1,-1,-3,3),(-1,0,3,0),(-1,2,-1,-2))
A = ((4,-3,-5,2),(-3,6,-1,-8),(-5,-1,24,-6),(2,-8,-6,24))
B = ((2,0,-3,-3),(0,0,0,0),(-3,0,6,3),(-3,0,3,6))
S = (0,0,-4,2,1,1)
Z = (0,0,0,0)
U = (16,-5,-80,37,16,16)
L = (-2,4,1,-2,-2,1)
M = (-5,-5,7,7,-5,1)
T = (1,1,-5,1,1,1)


def chi(d):
    val = prod(1+x for x in d)-prod(x-1 for x in d)
    need(val % 4 == 0, "index")
    return val//4


def deg(x, V):
    z = tuple(dot(x, y) for y in V)
    need(all(t%4 == 0 for t in z), "doubled coordinates")
    return tuple(t//4 for t in z)


def vec(a, V):
    return tuple(dot(a, v) for v in zip(*V))


def minus(r, s):
    return tuple(x-y for x, y in zip(r, s))


def gram(V):
    return tuple(deg(r, V) for r in V)


def clean(d):
    return {k:v for k,v in d.items() if v}


def catalogue():
    data = (root/"reviews/U4N/Placements.tsv").read_bytes()
    need(hashlib.sha256(data).hexdigest() ==
         "ab3965c3f76d3523781b87b9ca436039ddfac4c661145eb5741fb558f4f35800", "placements")
    for line in data.decode("ascii").splitlines()[1:]:
        r = line.split("\t")
        need(len(r) == 125 and r[2] == "1", "selection")
        v = tuple(map(int, r[13:]))
        rows = tuple(v[j:j+8] for j in range(0,len(v),8))
        need(all(e8_twice(x) for x in rows), "lattice")
        yield int(r[0]), int(r[1]), r[3], rows[:4], rows[4:8], rows[-3:]


def groups(V, simple, alg):
    d = {r:deg(r,V) for r in ALL}
    R = [r for r in ALL if d[r] == Z]
    ip = {r:{s:dot(r,s) for s in ALL} for r in R}
    g = []
    for a, b in permutations(R, 2):
        if ip[a][b] != -4:
            continue
        for c in R:
            if ip[c][a] == ip[c][b] == 0:
                g.append((a,b,c))
    nr = {"A1+A2":(8,24),"A1+A3":(14,96)}
    need(nr[alg] == (len(R),len(g)) and simple in g, "subgroups")
    def doublet(simp):
        a,b,c = (ip[x] for x in simp)
        return [r for r in ALL if (a[r],b[r],c[r]) == (4,0,4)]
    Q = doublet(simple)
    degs = sorted(d[r] for r in Q)
    opposite = sorted(minus(Z,z) for z in degs)
    for s in g:
        need(sorted(d[r] for r in doublet(s)) in (degs,opposite), "orientation")
    need(len(Q) == 6, "six weights")
    return len(g), [chi(v) for v in degs], Q


def normalize(V,H,simple,Q):
    order = (1,0,3,2) if not dot(H[0],H[0]) else (0,1,2,3)
    X = tuple(V[i] for i in order)
    K = tuple(H[i] for i in order)
    a,b,c = simple
    if sum(chi(deg(q,X)) for q in Q) < 0:
        Q = [q for q in ALL if deg(q,(b,a,c)) == (1,0,1)]
        a,b = b,a
    m = {deg(q,X):q for q in Q}
    need(set(m)==set(D) and gram(X)==A and gram(K)==B, "canonical columns")
    need(caps(B)==(-18,-6,-6,-6) and not any(vec(caps(B),K)), "universal")
    return X, K, (a,b,c), tuple(m[z] for z in D)


def pattern(X, simp, Q):
    # Pair against r_i - r_6 to compare projected weights in a root basis.
    need(gram(Q) == tuple(tuple(1+(i==j) for j in range(6)) for i in range(6)), "Gram")
    d = {r:deg(r,simp) for r in ALL}
    g = [minus(r,Q[-1]) for r in Q[:-1]]
    need(all(t in ALL for t in g), "differences")
    def weight(v):
        return deg(v,g),deg(v,X)
    def check(label, vv):
        need(Counter(weight(v) for v in vv) ==
             Counter(weight(r) for r in ALL if d[r]==label), label)
    check((1,0,1), Q)
    check((0,1,0), [tuple(map(sum,zip(*z))) for z in combinations(Q,2)])
    check((0,0,1), [tuple(map(sum,zip(*z))) for z in combinations(Q,3)])
    check((0,0,0), [minus(x,y) for x,y in permutations(Q,2)])
    want = {(1,0,1):6,(0,1,1):6,(1,0,0):15,(0,1,0):15,
            (0,0,1):20,(0,0,0):30,(1,1,0):1,(0,0,2):1}
    need(Counter(z for z in d.values() if min(z)>=0)==want, "dominant")
    spectator = vec(S,Q)
    need(not any(deg(spectator,X+simp)) and deg(spectator,Q)==S, "unmixed")
    s = Counter()
    for r in Q:
        s[dot(spectator,r)//4]+=chi(deg(r,X))
    need(clean(s)=={0:-1,1:4}, "negative component")


def charges(u, y, X, H, simp, Q):
    v = vec(u,Q)
    need(e8_twice(v) and e8_twice(y) and deg(v,Q)==u and not any(deg(v,simp)), "cocharacter")
    need(deg(v,X)==minus(Z,deg(y,H)), "Kahler")
    need(not dot(caps(B),deg(y,H)) and not dot(caps(B),deg(v,X)), "axion")
    ev, eh = Counter(), Counter()
    for r in ALL:
        lab = deg(r,simp)
        if min(lab) >= 0:
            ev[lab,dot(v,r)//4]+=chi(deg(r,X))
        eh[dot(y,r)//4]+=chi(deg(r,H))
    return clean(ev),clean(eh),F(dot(v,v)+dot(y,y),4*18)


def hidden(X,H,simp,Q):
    p = Counter(deg(r,H) for r in ALL)
    need(p[Z]==72 and Counter(p.values())=={72:1,27:6,1:6}, "hidden")
    for z,m in p.items():
        if m==27:
            need(1 in z and -1 in z, "ambient acyclicity")
    target = {((1,0,1),1):3,((0,1,1),-1):-3,((0,1,0),2):3,((1,0,0),-2):-3,
              ((0,1,0),-4):3,((1,0,0),4):-3,((0,0,1),-3):3,((0,0,1),3):-3,
              ((0,0,0),6):3,((0,0,0),-6):-3}
    one = (0,0,0)
    def congruence(u):
        lift = vec((2,4,3),simp)
        v = vec(u,Q)
        return all((dot(r,lift)+dot(r,v)) % 24 == 0 for r in ALL)
    need(congruence(T) and not congruence(L), "visible triality and parity")
    for u,mix,k in [(L,(0,0,-1,0),2),(T,(-6,0,-4,0),3)]:
        y = vec(mix,H)
        v,h,t = charges(u,y,X,H,simp,Q)
        need(t==k, "norm")
        need(h==({3:6,-3:-6} if k==2 else {}), "hidden sign")
        need(v==({**target,(one,3):-6,(one,-3):6} if k==2 else target), "multiplicity")
        singlets = [dot(y,r)//4 for r in ALL if p[deg(r,H)]==1]
        need(set(singlets)==({-3,0,3} if k==2 else {-6,0,6}), "hidden singlet charges")
        need(any(dot(y,r)%24!=0 for r in ALL), "nonstandard hidden weights")
    # A stronger congruence condition, without requiring commutation with E6.
    choices = [r for r in ALL if deg(r,H)==(0,0,-1,1)]
    need(len(choices)==27,"root lifts")
    for r in choices:
        need(sum(deg(g,H)==Z and dot(r,g)==0 for g in ALL)==40, "reduced centralizer")
        y = tuple(6*q for q in r)
        v,h,t = charges(T,y,X,H,simp,Q)
        need(all(dot(y,j)%24==0 for j in ALL), "integral hidden")
        need(t==F(17,3) and not h and v==target,"integer hidden lift")
    # The numerical quark optimum is rational. Verify a common integer rescaling.
    p,q,r,w=vec(U,D)
    v=vec(U,Q)
    y=vec((-(2*p+r),0,-(p+2*r//3),0),H)
    need(r%3==0 and e8_twice(v) and e8_twice(y),"rational optimum")
    need(deg(v,Q)==U and deg(v,X)==minus(Z,deg(y,H)), "rational kernel")
    need(F(dot(y,y),4*16**2)==F(279,128), "optimum completion")


def census():
    total, cases, n, packed = Counter(), Counter(), 0, []
    for i,(label,k,alg,V,H,simp) in enumerate(catalogue(),1):
        g,w,Q=groups(V,simp,alg)
        total[alg,abs(sum(w))]+=1
        n+=g
        if abs(sum(w))==3:
            cases[label]+=1
            X,K,ab,r=normalize(V,H,simp,Q)
            need(k==151 and alg=="A1+A2","survivor labels")
            pattern(X,ab,r)
            hidden(X,K,ab,r)
        packed.append("{"+",".join(str(x) for v in V+simp for x in v)+"}")
        yield 1,i,sum(w),sum(j*j for j in w),sum(j**3 for j in w)
    s=",\n".join(packed)
    need(s in (root/"guest/U4Y_Charge.c").read_text(encoding="ascii"), "program inputs")
    need(n==9312 and cases=={24:2,25:2,27:2,30:2},"survivors")
    need(total=={("A1+A2",0):44,("A1+A2",2):40,("A1+A2",3):8,
         ("A1+A2",4):4,("A1+A2",6):4,("A1+A2",7):8,
         ("A1+A3",0):32,("A1+A3",1):12,("A1+A3",6):26}, "counts")


def coefficients():
    for i in range(1,64):
        yield 2,i,chi(vec([i>>j&1 for j in range(6)],D))
    for i,j in permutations(range(6),2):
        yield 3,i+1,j+1,chi(minus(D[i],D[j]))
    for k, (u,s) in enumerate(zip((U,L,M,T,S),(16,1,1,1,1)),1):
        p,q,r,w=vec(u,D)
        need(sum(u)==q==3*p+r+w==0,"mass")
        trace=0
        for idx in combinations(range(6),3):
            z=vec([int(i in idx) for i in range(6)],D)
            trace+=chi(z)*sum(u[i] for i in idx)**3
        m=6*p*p+6*p*r+2*r*r
        y=F(3*dot(u,u)+m,54*s*s)
        need(y==(F(95,48),2,F(257,3),3,F(11,9))[k-1],"candidate level")
        need((trace==-162*s**3)==(k in (2,4)), "weak moment")
        yield 4,k,s,p,r,dot(u,u),m,trace


def main():
    expected = [" ".join(map(str,row)) for row in (*census(), *coefficients())]
    need(len(expected)==276 and payload("U4Y_Charge")==expected, "guest data")
    need(len(formal("ChargeBound","U4Y"))==16, "formulas")
    need(len(formal("GaugeLattice","U4Z"))==8, "lattice")
    print("PASS U4Y. 178 representatives, 9312 simple triples, 8 solutions to the net Q count.")
    print("Quark level 95/48. Including weak doublets 2. Separate singlet counts 3.")
    print("Matched 276 numerical rows and 24 selected declarations.")


if __name__=="__main__":
    main()
