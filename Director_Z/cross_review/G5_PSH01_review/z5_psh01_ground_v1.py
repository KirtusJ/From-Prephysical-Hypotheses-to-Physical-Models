"""Independent recomputation of checkable numbers in PSH-01 (Director G5 review, PDF sha256 17d3f05e...).
Written from the PDF text alone; the review's own scripts were not available.
Predicates (fixed before the first run). Each says what model I ASSUMED where the PDF does not define it.
C0 control: J_0(0)=1 by my series; 2^-0.5 squared = 1/2.
C1 clocks: pairs (m,n), 2<=m,n<=24 (529 pairs). Assumed model: count with n|m is 60; count with gcd=1 is 312.
C2 Fano: GL(3,2) has 168 elements; action on 7 points and on 7 lines has equal cycle type for every element;
   no bijection of the 5040 intertwines the two actions (generators); some pair of elements has 0 common
   fixed points and exactly 1 common fixed line.
C3 registration: 4 registers in Z_3, pair differences along the edges of each of 64 edge masks of K4:
   number of distinct records is 1 for the empty mask, 27 for every connected mask, 9 for triangle+isolated.
C4 rook 4x4 vs Shrikhande: equal counts of induced 2- and 3-vertex subgraph types, equal spectra;
   4-cliques 8 vs 0.
C5 Bessel: J_3(2)^2 = 0.016626 (6 dp); J_33(2)^2 = 1.25e-74 (3 sf).
C6 CHSH: 16 deterministic assignments, scores within [-2,2], both ends attained.
C7 TV: L=(3/5,4/5), R=(4/5,3/5): total variation between joint site law of (LL+RR)/sqrt2 and the mixture
   is 288/625 exactly; with L=(1,0), R=(0,1) it is 0.
C8 dense rotation: (3+4i)/5 is not a root of unity of order <= 10^4 (exact integer arithmetic).
C9 classical limit (assumed model, see code): opposite-sign probability at t=1 for h=0.12,0.06,0.03
   equals 0.014392, 0.006424, 0.001366 to 6 dp. Convention: site x=0 counted as non-negative; alt reported.
"""
import sys, os, json, itertools, math
from fractions import Fraction
import numpy as np
out=sys.argv[1]
assert not os.path.exists(out)
R={"argv":sys.argv}
def besselJ(n,x,terms=80):
    s=0.0
    for k in range(terms):
        s+=(-1)**k*(x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n))
    return s
R["C0"]={"J0(0)":besselJ(0,0.0),"holds":besselJ(0,0.0)==1.0}
# C1
div=sum(1 for m in range(2,25) for n in range(2,25) if m%n==0)
cop=sum(1 for m in range(2,25) for n in range(2,25) if math.gcd(m,n)==1)
div2=sum(1 for m in range(2,25) for n in range(2,25) if n%m==0)
R["C1"]={"pairs":23*23,"n_divides_m":div,"m_divides_n":div2,"coprime":cop,"holds":div==60 and cop==312}
# C2
vecs=[v for v in itertools.product([0,1],repeat=3) if any(v)]
idx={v:i for i,v in enumerate(vecs)}
lines=[]
for a in vecs:  # lines as kernels of nonzero functionals
    lines.append(frozenset(v for v in vecs if sum(x*y for x,y in zip(a,v))%2==0))
lidx={l:i for i,l in enumerate(lines)}
mats=[]
for rows in itertools.product(itertools.product([0,1],repeat=3),repeat=3):
    M=np.array(rows)
    if round(np.linalg.det(M))%2==1: mats.append(M)
def pperm(M): return tuple(idx[tuple(int(x) for x in (M@np.array(v))%2)] for v in vecs)
def lperm(M):
    pp=pperm(M); return tuple(lidx[frozenset(vecs[pp[idx[v]]] for v in l)] for l in lines)
def ctype(p):
    seen=set();c=[]
    for i in range(len(p)):
        if i not in seen:
            n=0;j=i
            while j not in seen: seen.add(j);j=p[j];n+=1
            c.append(n)
    return tuple(sorted(c))
PP=[pperm(M) for M in mats]; LP=[lperm(M) for M in mats]
same=all(ctype(a)==ctype(b) for a,b in zip(PP,LP))
inter=0
for s in itertools.permutations(range(7)):
    if all(s[PP[g][i]]==LP[g][s[i]] for g in range(len(mats)) for i in range(7)): inter+=1
pair=None
for g in range(len(mats)):
    for h in range(len(mats)):
        cp=sum(1 for i in range(7) if PP[g][i]==i and PP[h][i]==i)
        cl=sum(1 for i in range(7) if LP[g][i]==i and LP[h][i]==i)
        if cp==0 and cl==1 and g!=0 and h!=0: pair=(g,h);break
    if pair: break
R["C2"]={"order":len(mats),"cycle_types_agree":same,"intertwiners":inter,"pair_found":pair is not None,
         "holds":len(mats)==168 and same and inter==0 and pair is not None}
# C3
edges=list(itertools.combinations(range(4),2)); rec={}
def comps(mask):
    p=list(range(4))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for b,(i,j) in enumerate(edges):
        if mask>>b&1: p[f(i)]=f(j)
    return len({f(x) for x in range(4)})
hist={}
ok3=True
for mask in range(64):
    recs={tuple((r[i]-r[j])%3 for b,(i,j) in enumerate(edges) if mask>>b&1) for r in itertools.product(range(3),repeat=4)}
    n=len(recs); c=comps(mask); hist[n]=hist.get(n,0)+1
    if n!=3**(4-c): ok3=False
tri=sum(1<<b for b,(i,j) in enumerate(edges) if 3 not in (i,j))
ntri=len({tuple((r[i]-r[j])%3 for b,(i,j) in enumerate(edges) if tri>>b&1) for r in itertools.product(range(3),repeat=4)})
R["C3"]={"histogram_records_to_masks":hist,"triangle_plus_isolated":ntri,"holds":ok3 and hist.get(1)==1 and ntri==9 and hist.get(27)==38}
# C4
V=[(i,j) for i in range(4) for j in range(4)]
def rook(u,v): return u!=v and (u[0]==v[0] or u[1]==v[1])
S={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
def shr(u,v): return ((u[0]-v[0])%4,(u[1]-v[1])%4) in S
def stats(adj):
    A=np.array([[1 if adj(u,v) else 0 for v in V] for u in V])
    assert (A==A.T).all()
    t2={};t3={}
    for a,b in itertools.combinations(range(16),2): t2[int(A[a,b])]=t2.get(int(A[a,b]),0)+1
    for a,b,c in itertools.combinations(range(16),3):
        k=int(A[a,b]+A[a,c]+A[b,c]); t3[k]=t3.get(k,0)+1
    k4=sum(1 for q in itertools.combinations(range(16),4) if all(A[x,y] for x,y in itertools.combinations(q,2)))
    return t2,t3,k4,[round(float(x),9) for x in sorted(np.linalg.eigvalsh(A))]
r=stats(rook); s=stats(shr)
R["C4"]={"rook":{"t2":r[0],"t3":r[1],"k4":r[2]},"shrikhande":{"t2":s[0],"t3":s[1],"k4":s[2]},"spectra_equal":r[3]==s[3],
         "holds":r[0]==s[0] and r[1]==s[1] and r[3]==s[3] and r[2]==8 and s[2]==0}
# C5
a=besselJ(3,2.0)**2; b=besselJ(33,2.0)**2
R["C5"]={"J3(2)^2":a,"J33(2)^2":b,"holds":round(a,6)==0.016626 and abs(b/1.25e-74-1)<0.005}
# C6
sc=[a0*b0+a0*b1+a1*b0-a1*b1 for a0,a1,b0,b1 in itertools.product([-1,1],repeat=4)]
R["C6"]={"n":len(sc),"min":min(sc),"max":max(sc),"holds":len(sc)==16 and min(sc)==-2 and max(sc)==2}
# C7
def tv(L,Rr):
    t=Fraction(0)
    for i in range(2):
        for j in range(2):
            coh=Fraction(1,2)*(L[i]*L[j]+Rr[i]*Rr[j])**2; mix=Fraction(1,2)*((L[i]*L[j])**2+(Rr[i]*Rr[j])**2)
            t+=abs(coh-mix)
    return t/2
t1=tv([Fraction(3,5),Fraction(4,5)],[Fraction(4,5),Fraction(3,5)]); t0=tv([Fraction(1),Fraction(0)],[Fraction(0),Fraction(1)])
R["C7"]={"tv_tilted":str(t1),"tv_zero":str(t0),"holds":t1==Fraction(288,625) and t0==0}
# C8 exact: (3+4i)^n == 5^n ?
x,y=1,0; root=False
for n in range(1,10001):
    x,y=3*x-4*y,4*x+3*y
    if y==0 and x==5**n: root=True
R["C8"]={"root_of_unity_up_to_1e4":root,"holds":not root}
# C9
def opp(h,zero_pos=True):
    a=h**1.5; M=int(math.floor(math.sqrt(h)/a+1e-12)); X=6.0; N=int(round(X/a)); n=np.arange(-N,N+1); x=n*a
    Hm=np.zeros((2*N+1,2*N+1)); lam2=h
    i=np.arange(2*N+1); Hm[i,i]=1/lam2+np.cos(x); Hm[i[:-1],i[:-1]+1]=-1/(2*lam2); Hm[i[:-1]+1,i[:-1]]=-1/(2*lam2)
    w,U=np.linalg.eigh(Hm)
    def packet(c):
        j0=int(round(c/a)); psi=np.zeros(2*N+1)
        for k in range(1,2*M+2): psi[j0-M-1+k+N]=math.sin(math.pi*k/(2*M+2))
        return psi/np.linalg.norm(psi)
    ev=lambda p: U@(np.exp(-1j*w*1.0/h)*(U.T@p))
    Lw=ev(packet(-1.0)); Rw=ev(packet(1.0))
    pos=(n>=0) if zero_pos else (n>0)
    def blk(u,v,m): return np.vdot(u[m],v[m])
    # P(opposite) = 2 * || P+ (x) P- psi ||^2 by exchange symmetry of the event; compute directly
    tot=0.0
    for m1,m2 in ((pos,~pos),(~pos,pos)):
        LL=blk(Lw,Lw,m1)*blk(Lw,Lw,m2); RR=blk(Rw,Rw,m1)*blk(Rw,Rw,m2); LR=blk(Lw,Rw,m1)*blk(Lw,Rw,m2)
        tot+=0.5*(LL.real+RR.real+2*LR.real)
        mixpart=0.5*(LL.real+RR.real)
        if m1 is pos: mix=mixpart
        else: mix+=mixpart
    edge=float(abs(Lw[0])**2+abs(Lw[-1])**2)
    return tot,mix,M,edge
c9={}
tgt={0.12:0.014392,0.06:0.006424,0.03:0.001366}; ok9=True
for h in (0.12,0.06,0.03):
    t,m,M,e=opp(h,True); t2,m2,_,_=opp(h,False)
    c9[str(h)]={"bell":t,"mixture":m,"bell_zero_negative":t2,"M":M,"edge_mass":e,"target":tgt[h]}
    if round(t,6)!=tgt[h]: ok9=False
R["C9"]={"runs":c9,"holds":ok9}
json.dump(R,open(out,"x"),indent=1,sort_keys=True,default=str)
for k in sorted(R):
    if isinstance(R[k],dict) and "holds" in R[k]: print(k,R[k]["holds"])
