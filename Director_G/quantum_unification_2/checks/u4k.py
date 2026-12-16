"""Corrected slope compatibility for fixed total Gram and fixed three visible marks.
Classical geometric, lattice and QFT assumptions and exact scope are specified in SplitSlopes.md.
All decisions are rational. The last step uses the finite E8 root system explicitly.
"""
import sys
import math
from fractions import Fraction as Fr
from itertools import product, combinations
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"checks"))
from u4j import (need, matrix, mats, principal, determinant, obstructions, minor_data, dot,
                 joint, prepare, all_grams, sorted_lines, euler, repair, e8_twice, roots,
                 column_options, formal, payload)

def exceptions():
    """Preserve every fixed product. Rank-one shifts need zero hidden index here."""
    inventory=Counter()
    for n,g in enumerate(all_grams()):
        t=prepare(g)
        for z,st in joint(g,[v for v in sorted_lines(g) if euler(v)==12]):
            if not st:continue
            for item in st:
                if not item[2]:continue
                norm,_,w,k,d=repair(t,z,[item])
                need(k==item[0] and not dot(t[7:],w) and sum(w)%2==0, "single root")
                inventory[norm]+=1
                if norm==10:
                    yield n,t,z,item
                else:
                    need(euler(w)==0,"homogeneous test")
    need(inventory=={2:4594,4:132,6:103,10:32},"angles")

def lift(U,h):
    u=tuple(-dot(h[:3],row) for row in U)
    return tuple(tuple(row)+(t,) for t,row in zip(u,U))+(u+(-dot(u,h[:3]),),)

def minor3(p,q,r,a,b,c):return p*(q*r-c*c)+a*(2*b*c-a*r)-q*b*b
def matrix3(p,q,r,a,b,c):return ((p,a,b),(a,q,c),(b,c,r))

def caps(B):return tuple(-2*sum(B[j][k] for j,k in combinations(range(4),2) if i not in (j,k))-12 for i in range(4))


def gramrows(t,z,k):
    h=t[7:]
    need(h[-1]==1,'h4')
    G=mats(t[:7])
    need(min(t[7:])>0 and sum(t[7:])>2*max(t[7:]),"ample")
    need(all(dot(row,h)==0 for row in G),"kernel")
    # S=det(K)*(D-Z K^-1 Zt), successive bordered minors.
    M=matrix(t[:7],z,k)
    d=determinant(principal(M,(3,4,5)))
    need(d>0,"K")
    S=[[determinant([[M[r][c] for c in (3,4,5,j)] for r in (3,4,5,i)]) for j in range(3)] for i in range(3)]
    P,Q,R=S[0][0],S[1][1],S[2][2]
    A,F,C=S[0][1],S[0][2],S[1][2]
    def off(p,q,r,s,c):
        b=math.isqrt(p*q);e=math.isqrt(r*s)
        return range(max(-b,-((e-c)//d)),min(b,(e+c)//d)+1)
    for p,q,r in product(*(range(0,b//d+1,2) for b in (P,Q,R))):
        i,j,l=P-p*d,Q-q*d,R-r*d
        for a,b,c in product(off(p,q,i,j,A),off(p,r,i,l,F),off(q,r,j,l,C)):
            if minor3(p,q,r,a,b,c)<0 or minor3(i,j,l,A-d*a,F-d*b,C-d*c)<0:continue
            U=matrix3(p,q,r,a,b,c)
            B=lift(U,h)

            D=tuple(tuple(G[i][j]-U[i][j] for j in range(3)) for i in range(3))
            f=minor_data(D,z,k)
            need(f,"psd")
            yield (p,q,r,a,b,c),B,D,determinant(D),len(f)-1,f[-1],() if len(f)<=6 else tuple(obstructions(f))
def resid(t,B):
    G=mats(t[:7])
    d=determinant(principal(G,(0,1,2)))
    c=caps(B)
    r=tuple(dot(u,c) for u in B)
    W=[[G[i][j] for j in range(3)]+[r[i]] for i in range(3)]+[list(r[:3])+[dot(c,r)]]
    return Fr(determinant(W),d)
def rnk(U):
    if minor3(U[0][0],U[1][1],U[2][2],U[0][1],U[0][2],U[1][2]):return 3
    if any(U[i][i]*U[j][j]!=U[i][j]**2 for i,j in combinations(range(3),2)):return 2
    return int(any(U[i][i] for i in range(3)))

def marked(B):
    return all(sum(row)%2==0 for row in B) and sum(map(sum,B))%8==0

def e8_roots():
    # Doubled coordinates.
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            yield tuple(a*(t==i)+b*(t==j) for t in range(8))
    for x in product((-1,1),repeat=8):
        if sum(x)%4==0:yield x

ALL=tuple(e8_roots())

def orbit(k):
    """Fix one root at a time by reflections that stabilize its predecessors."""
    fixed=[]
    for v in roots(k):
        target=tuple(2*j for j in v)
        need(target in ALL,"target")
        given={r for r in ALL if all(dot(r,p)==dot(target,p) for p in fixed)}
        orth=[r for r in ALL if all(dot(r,p)==0 for p in fixed)]
        todo=[target]
        known={target}
        while todo:
            r=todo.pop()
            for s in orth:
                a=dot(s,r)//4
                if not a:continue
                new=tuple(x-a*y for x,y in zip(r,s))
                if new not in known:
                    todo.append(new)
                    known.add(new)
        need(known==given,"orbit")
        fixed.append(target)
    return tuple(fixed)


def ordered_columns(A,z,k):
    """All possibilities. No half-sum restriction in this part."""
    a,b,c=[column_options(A[i][i],k,tuple(row[i] for row in z),False) for i in range(3)]
    for x in a:
        pool=[u for u in c if dot(x,u)==4*A[0][2]]
        for y in b:
            if dot(x,y)!=4*A[0][1]:continue
            for v in pool:
                if dot(y,v)==4*A[1][2]:yield x,y,v


def odd_line(n,t,z,k,g,A):
    """A degree of odd sum. Projecting leaves less than 1/2 of squared norm."""
    F=orbit(k)
    deg={(195,-2):(0,1,-6,6),(193,0):(0,1,-6,6),
         (193,-2):(2,-3,3,1),(193,2):(2,-3,1,7)}[n,g[4]]
    need(g[0]+g[1]+2*g[3]==0 and deg[0]+deg[1]!=0,"hidden exclusion")
    need(dot(t[7:],deg)==0 and sum(deg)%2!=0,"odd sum")
    M=[list(row)+[u] for row,u in zip(A,deg[:3])]+[list(deg[:3])+[2]]
    need(0<=2*determinant(M)<determinant(A),"strict separation")
    count=0
    for X in ordered_columns(A,z,k):
        need(all(e8_twice(x) for x in X),"placement")
        need(all(dot(x,y)==4*A[i][j] for i,x in enumerate(X) for j,y in enumerate(X)),"dots")
        need(all(dot(x,v)==4*z[j][i] for i,x in enumerate(X) for j,v in enumerate(F)), "root")
        # Only existence needs enumeration. Uniqueness follows from the determinant bound.
        need(any(dot(X[0],r)==4*deg[0] and dot(X[1],r)==4*deg[1] and
                 dot(X[2],r)==4*deg[2] for r in ALL),"odd line")
        count+=1
    need(count,"cover realization")
    return count

def sample(data):
    return "".join("  {"+",".join(map(str,(n,*t,*z[0],*z[1],*z[2],*k,d)))+"},\n"
                   for n,t,z,(k,d,ps) in data)

def summary(i,n,t,z,k,rows):
    d=determinant(principal(mats(t[:7]),(0,1,2)))
    vals=[]
    allzero=extra=cnt=0
    for g,b,A,da,r,dd,err in rows:
        if not any(g):continue
        E=resid(t,b)*d
        need(E.denominator==1 and E>=0,"nonnegative residual")
        cnt+=1
        if marked(b):
            allzero+=not E
            vals.append(int(E))
        else:
            extra+=not E
    return (i,n,cnt,len(vals),allzero,extra,min(vals),d,sum(vals))

def generate(data):
    guest=[];log=[];stats=Counter();tot=Counter()
    header=("case gram p q r d a b c h1 h2 h3 h4 zR1 zR2 zR3 zR4 zS1 zS2 zS3 zS4 "
            "zT1 zT2 zT3 zT4 rs rt st initial_det "
            "B11 B22 B33 B12 B13 B23 torus visible_rank hidden_rank "
            "joint_rank pivot bad2 num den odd_checks")
    log.append("\t".join(header.split()))
    for i,(n,t,z,(k,init,places)) in enumerate(data,1):
        need(places==(2,) and init==determinant(matrix(t[:7],z,k)),"initial obstruction")
        rows=list(gramrows(t,z,k))
        agg=summary(i,n,t,z,k,rows)
        guest.append(agg)
        ready=[];cover=[]
        for g,b,A,da,r,dd,err in rows:
            ok=marked(b)
            need(err in ((),(2,)), "test prime")
            E=resid(t,b)
            checks=0
            if not err:
                cover.append(E)
                if ok:
                    ready.append((E,rnk(b),rnk(A)))
                elif not E:
                    checks=odd_line(n,t,z,k,g,A)
                    tot['odd']+=checks
                    tot['rows']+=1
            stats[ok,bool(err),not any(g)]+=1
            fields=(i,n,*t,*z[0],*z[1],*z[2],*k,init,*g,int(ok),rnk(A),rnk(b),
                    r,dd,int(bool(err)),E.numerator,E.denominator,checks)
            need(len(fields)==len(header.split()),"header")
            log.append("\t".join(map(str,fields)))
        E,s,v=min(ready)
        need(E==Fr(agg[-3],agg[-2]),"real relaxation")
        if E==0:need(n in (122,145,157) and s==2 and v>0,"rank")
        tot["min",str(E)]+=1
        tot['cover']+=not min(cover)
        tot['hidden2']+=s==2 and E==0
        tot['joint2']+=s==2 and E==0 and v==2
    need(stats=={(True,False,False):112,(True,True,True):32,(False,False,False):54,
                (True,True,False):8},"exhaustion")
    need(tot=={'cover':18,'hidden2':13,'joint2':1,'odd':15840,'rows':9,
               ('min','0'):13,('min','1344/5'):7,('min','2304/11'):2,
               ('min','3192/17'):2,('min','864'):8},"counts")
    return guest,"\n".join(log)+"\n"

def run():
    need(len(ALL)==len(set(ALL))==240 and all(e8_twice(r) and dot(r,r)==8 for r in ALL),"roots")
    hard=list(exceptions())
    need(len(hard)==32,"remaining")
    guest,detail=generate(hard)
    c=(root/"guest/U4K_Slopes.c").read_text(encoding="utf8")
    need(sample(hard)==c.split("static const I cases[][28]={\n")[1].split("};")[0],"input")
    need(guest==[tuple(map(int,r.split())) for r in payload("U4K_Slopes")],"C comparison")
    need(detail==(root/"catalogue/SplitSlopes.tsv").read_text(encoding="utf8"),"catalogue")
    names=formal("SplitTest","U4K")
    need(names==("squares descent impossible_int impossible_rat dot_pos isometry align_one axes_dot align perpendicular no_axes first_half diagonalize no_visible positive no_room small_columns no_shift square_minimum full_rank_case fixed_ray").split(),"formal")
    print("PASS U4K. 4,829 single directions, 13 rank-two solutions, 19 failures, "
          "15,840 placements, 32 guest summaries, 21 Lean declarations.")

if __name__=="__main__":run()
