"""Three distinct ordered index-three degrees at a fixed Gram marking, angles free.

Uses U4F for the individual list. Rank six uses the Hasse invariant with
the convention i<j, on squared lengths (not half squared lengths).
"""
import sys
import math
from math import comb
from pathlib import Path
from itertools import combinations, permutations, product
from functools import lru_cache
from collections import Counter

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/"checks"))
from u4f import (mats, determinant, principal, sorted_lines, all_grams,
                 prepare, euler, dot, v, need, formal, payload, e8_twice)


def square(a, p):
    need(a != 0, "square class of zero")
    parity = 0
    while a % p == 0:
        a //= p
        parity ^= 1
    return not parity and (a%8 == 1 if p==2 else pow(a,(p-1)//2,p)==1)


@lru_cache(None)
def places(D):
    """Only p=2 and odd p with p^2 dividing D could obstruct."""
    need(D > 0, "rank")
    candidates = [2] if square(-D,2) else []
    n = D
    while n%2 == 0:
        n //= 2
    p = 3
    while p*p <= n:
        if n % p == 0:
            if square(-D,p):
                candidates.append(p)
            while n % p == 0:
                n //= p
        p += 2
    return candidates


@lru_cache(None)
def parts(a,p):
    need(a > 0, "nonpositive pivot")
    t = 0
    while a%p == 0:
        a //= p
        t ^= 1
    if p == 2:
        return (a-1)//2%2, (a*a-1)//8%2, t
    return int(pow(a,(p-1)//2,p)==p-1), t


def exponent(x,y,p):
    if p == 2:
        j,k,t = x
        i,u,s = y
        return j*i ^ k*s ^ t*u
    j,t = x
    i,s = y
    return ((p-1)//2 % 2)*t*s ^ j*s ^ t*i


def obstructions(d):
    need(len(d)==7 and d[0]==1 and min(d)>0, "leading determinants")
    out = []
    for p in places(d[-1]):
        xs = [parts(a*b,p) for a,b in zip(d[1:],d)]
        if sum(exponent(x,y,p) for x,y in combinations(xs,2)) % 2 != int(p==2):
            out.append(p)
    return tuple(out)


def metrics(g,tri):
    G = principal(mats(g),(0,1,2))
    t = determinant(G)
    need(t>0 and t<=1024, "not a retained rank-three Gram")
    adj = v.adjugate((g[0],g[1],g[2],g[4],g[5],g[6]))
    d = (1,g[0],g[0]*g[1]-g[4]*g[4],t)
    u = [z[:3] for z in tri]
    rows = [tuple(dot(w,z) for w in adj) for z in u]
    proj = [[dot(w,z) for z in u] for w in rows]
    residual = [2*t-proj[r][r] for r in range(len(u))]
    need(min(residual)>=0, "bad projection")

    def possible(r,s):
        sep = proj[r][s]
        cond = residual[r]*residual[s]
        return tuple((i,i*t-sep) for i in (-1,0,1) if (i*t-sep)**2<=cond)

    return d, residual, {pair:possible(*pair) for pair in combinations(range(len(u)),2)}


def choices(d,p,q,f,edges):
    t = d[-1]
    for ((i,a),(j,b),(k,c)) in product(*edges):
        y = p*q-a*a
        det = y*f+2*a*b*c-p*c*c-q*b*b
        if det < 0:
            continue
        need(y%t==0 and det%(t*t)==0, "Schur divisibility")
        minors = (*d,p,y//t,det//(t*t))
        yield (i,j,k),minors[-1],obstructions(minors) if det else ()


def joint(g,tri):
    if len(tri)<3:
        return
    d,R,E = metrics(g,tri)
    for r,s,t in combinations(range(len(tri)),3):
        edges = [E[r,s],E[r,t],E[s,t]]
        z = (tri[r],tri[s],tri[t])
        if any(not e for e in edges):
            yield z, None
        else:
            yield z, list(choices(d,R[r],R[s],R[t],edges))


def signature(z):
    return tuple(sorted(tuple(sorted(t)) for t in z))


def stabilize(g,z):
    G = mats(g)
    return min(tuple(sorted(tuple(a[i] for i in order) for a in z))
               for order in permutations(range(4))
               if all(G[i][j]==G[order[i]][order[j]] for i,j in product(range(4),repeat=2)))


def classify(gs):
    rows = []
    bad, good, blocked, signatures = [], set(), set(), set()
    possible_markings = set()
    excluded_markings = set()
    arithmetic = Counter()
    places_seen = Counter()
    for n,t in enumerate(gs):
        g = t[:7]
        tri = [z for z in sorted_lines(g) if euler(z)==12]
        size = len(tri)
        need(size<=32, "guest storage")
        lost = real = jointly = empty = 0
        successes = singular = failures = 0
        trace = char = 0
        for j,(z,a) in enumerate(joint(g,tri),1):
            if a is None:
                lost += 1
                continue
            if not a:
                empty += 1
                continue
            possible = False
            for (rs,rt,st),D,bad_primes in a:
                tag = 1+(rs+1)*9+(rt+1)*3+(st+1)
                trace += (32*j+tag)*(D+1)
                need(D<=8192 and len(bad_primes)<=1, "checksum domain")
                if bad_primes:
                    failures += 1
                    char += (32*j+tag)*bad_primes[0]
                    places_seen.update(bad_primes)
                else:
                    possible = True
                    successes += 1
                    singular += int(D==0)
            sig = signature(z)
            signatures.add(sig)
            if possible:
                jointly += 1
                good.add(sig)
                possible_markings.add((n,sig))
            else:
                real += 1
                arithmetic.update([tuple(s[2][0] for s in a)])
                excluded_markings.add((n,sig))
                blocked.add((g,stabilize(g,z)))
                bad.append((n,t,z,a))
        need(lost+empty+real+jointly==comb(size,3), "partition")
        rows.append((n,size,lost,empty,real,jointly,failures,successes,singular,trace,char))
    s = tuple(map(sum,zip(*rows)))
    return rows,bad,(s,places_seen,arithmetic,len(blocked),len(signatures),len(good),signatures-good,len(excluded_markings), len(excluded_markings-possible_markings), {n for n,_ in excluded_markings-possible_markings})


def matrix(g,z,angles):
    i,j,k = angles
    W = ((2,i,j),(i,2,k),(j,k,2))
    M = [list(s)+[w[t] for w in z] for t,s in enumerate(principal(mats(g),(0,1,2)))]
    M.extend([list(w[:3])+list(b) for w,b in zip(z,W)])
    return M


def check_pair(g,z,i,j,r,s,cols):
    need(all(e8_twice(tuple(2*t for t in a)) for a in (*cols,r,s)),"E8")
    need(dot(r,r)==dot(s,s)==2, "root")
    need(tuple(tuple(dot(x,y) for y in cols) for x in cols)==mats(g),"fluxes")
    need(tuple(dot(x,r) for x in cols)==z[i] and tuple(dot(x,s) for x in cols)==z[j],
         "marked pair")


DEGREES = ((-2,-1,3,0),(-2,0,3,-1),(3,-2,0,-1))
GRAM = (12,12,12,12,-8,-8,4)
R = (1,1,0,0,0,0,0,0)
S = (1,0,1,0,0,0,0,0)
T = (0,0,1,1,0,0,0,0)
PAIRS = (
    ((0,-2,-2,0,0,0,0,2), (-1,0,1,0,0,0,1,-3), (2,1,1,0,0,1,-1,-2), (-1,1,0,0,0,-1,0,3)),
    ((0,-2,1,2,0,1,1,1), (-1,0,0,-2,1,-1,-1,-2), (0,3,0,0,1,0,-1,-1), (1,-1,-1,0,-2,0,1,2)),
    ((0,-2,1,2,0,1,1,1), (0,0,0,-2,0,0,-2,-2), (0,3,0,0,1,0,-1,-1), (0,-1,-1,0,-1,-1,2,2))
)


def exhibited():
    g,z = GRAM,DEGREES
    need(all(euler(w)==12 and sum(w)==0 for w in z), "index and relation")
    pair_table = []
    for u,((i,j),cols) in enumerate(zip(combinations(range(3),2),PAIRS)):
        check_pair(g,z,i,j,R,T if u else S,cols)
        minors = []
        for p in (-1,0,1):
            A = matrix(g,z,(p,p,p))
            minors.append(determinant(principal(A,(0,1,2,i+3,j+3))))
        pair_table.append(minors)
    need(pair_table==[[-1828,-228,348],[-192,192,-448],[-100,348,-228]], "angles forced")
    M = matrix(g,z,(1,0,0))
    ds = [determinant(principal(M,range(n))) for n in range(7)]
    need(ds==[1,12,80,512,320,348,207] and obstructions(ds)==(3,), "ternary")
    X = ((0,0,1,1,1,0), (1,-1,0,0,1,-1))
    coef = [tuple(dot(x,r) for r in M) for x in X]
    need(all(k%3==0 for t in coef for k in t),"radical")
    need([[dot(c,x) for x in X] for c in coef]==[[30,-9],[-9,30]], "quadratic over radical")
    src = (root/"lean/RootTriples.lean").read_text(encoding="utf8")
    target = src.split("def target :",1)[1].split("!![",1)[1].split("]",1)[0]
    need([[int(t) for t in row.split(",")] for row in target.split(";")]==
         [[4*t for t in row] for row in M], "Lean input")
    ambient_control = (12,12,12,12,-11,-9,8)
    zero = ((0,0,0,0),)*3
    cols = ((0,0,1,0,1,1,0,3),(0,0,0,1,-1,-1,0,-3),(0,0,-1,0,1,0,1,-3))
    cols += (tuple(-sum(s) for s in zip(*cols)),)
    check_pair(ambient_control,zero,0,1,R,(1,-1,0,0,0,0,0,0),cols)
    B = matrix(ambient_control,zero,(0,0,0))
    ds = [determinant(principal(B,range(n))) for n in range(7)]
    need(ds[-1]==960 and obstructions(ds)==(2,), "dyadic")
    need(7 not in {(i*i+j*j+k*k)%8 for i,j,k in product(range(8),repeat=3)}, "squares")
    print("Both examples, all pairs, angle constraints, radical, and independent local tests passed.")


def table(bad):
    yield "\t".join(("case","gram","p","q","r","d","a","b","c","h1","h2","h3","h4",
                    "r1","r2","r3","r4","s1","s2","s3","s4","t1","t2","t3","t4",
                    "rs","rt","st","det","prime"))
    for i,(n,g,z,a) in enumerate(bad,1):
        for k,d,places_ in a:
            yield "\t".join(map(str,(i,n,*g,*z[0],*z[1],*z[2],*k,d,*places_)))


def verify(groups,rows,bad,stats):
    s,p,a,h,l,m,sig,nf,no,which = stats
    need(s==(73153,2709,22510,1606,124,100455,4861,363005,14871,4713131259734,
            517435628), "totals")
    need(p=={2:2712,3:1773,5:122,7:132,11:68,13:54}, "local tests")
    need(a=={(2,):60,(3,):24,(7,):20,(5,):4,(2,2):16}, "all angles")
    need(len(bad)==124 and len({n for n,*_ in bad})==10 and h==47, "joint classes")
    need((l,m,sig,nf,no,which)==(604,604,set(),32,3,{149}), "erasing labels")
    need(groups[149]==(6,6,30,30,-3,-10,1,3,3,1,1), "marking")
    need(any(t[:7]==GRAM and z==DEGREES for n,t,z,_ in bad), "witness absent")
    source=(root/"guest/U4I_Three.c").read_text(encoding="utf8")
    block=source.split("static const I cases[][11] = {\n")[1].split("};")[0]
    need(block=="".join("  {"+",".join(map(str,t))+"},\n" for t in groups), "input table")
    need(rows==[tuple(map(int,w.split())) for w in payload("U4I_Three")], "guest mismatch")
    need("\n".join(table(bad))+"\n"==(root/"catalogue/Obstructions.tsv").read_text(encoding="utf8"),
         "bad case catalogue")
    need(formal("RootTriples","U4I")==(
        "swap_det last_four block_diff ternary_square residual_det ternary_obstruction "
        "nonzero_minor dual_completion no_radical_pair norm_eq ternary_sum independent "
        "integral_obstruction small_block block_value rad_pair cross_pair no_triple forced "
        "orthogonal_product").split(), "Lean records")
    print("PASS U4I. 124,695 triples. 124 arithmetic failures on 10 Grams. 383 guest rows. 20 Lean records.")


def main():
    exhibited()
    gs = [prepare(g) for g in all_grams()]
    verify(gs,*classify(gs))


if __name__ == "__main__":
    main()
