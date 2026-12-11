"""Challenger program for Theorem C. Exact arithmetic only (sympy Gaussian integers / python ints).
Predicates fixed before first run:
P1 diagonal blocks: P_x rho' P_x == d_r P_x rho P_x for every instance.
P2 step-2 formula: (A rho A*)_uu == rho_uu+rho_vv+2Re(g*rho[v][u]) exactly (convention rho_vu), for all u,v,g tested.
P2b same with rho[u][v] in place of rho[v][u]: expected to FAIL on some instance (records convention).
P3 Theorem C conclusion: for every instance with rho' != d_r rho (hypothesis tested per instance),
   for the proof's (u,v) (first changed entry), some g in {1,i} gives (A rho' A*)_uu != d_r (A rho A*)_uu,
   for EVERY pairing tried of the remaining vertices (two pairings).
P4 every changed entry (u,v) has pos(u) != pos(v).
P5 A built from B and H satisfies A*A = 2I.
P6 no 3x3 matrix with entries in {0,+-1,+-i} has A*A=2I (exhaustive 5^9).
P7 no 5x5 such matrix (exhaustive backtracking over columns with exactly 2 nonzeros; columns of other weight cannot have norm 2).
"""
import sys, os, itertools, random
from sympy import I, expand, re, im, Matrix, conjugate, zeros, eye
OUT='result.txt'
fd=os.open(OUT, os.O_WRONLY|os.O_CREAT|os.O_EXCL)  # refuses to overwrite
out=os.fdopen(fd,'w')
def log(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
random.seed(20261211)
fails={k:0 for k in ['P1','P2','P2b','P3','P4','P5','P6','P7']}
ct=dict(inst=0, qual=0)
def ip(a,b): return expand(sum(conjugate(x)*y for x,y in zip(a,b)))  # <a|b>
def gauss(): return random.randint(-2,2)+I*random.randint(-2,2)
units=[1,-1,I,-I]
def reg_vectors(dr, dim):
    vs=[]
    for v in itertools.product([0,1,-1,I,-I,1+I,1-I],repeat=dim):
        if expand(sum(x*conjugate(x) for x in v))==dr: vs.append(list(v))
    return vs
def buildA(n,u,v,g,pairing):
    A=zeros(n,n); A[u,u]=1;A[u,v]=g;A[v,u]=1;A[v,v]=-g
    for (a,b) in pairing: A[a,a]=1;A[a,b]=1;A[b,a]=1;A[b,b]=-1
    return A
for (npos,ncoin) in [(2,2),(4,1),(2,1),(3,2)]:
    n=npos*ncoin
    pos=[k//ncoin for k in range(n)]
    for dr in [1,2]:
        RV=reg_vectors(dr,2)
        for trial in range(25):
            ct['inst']+=1
            M=Matrix(n,n,lambda i,j:gauss()); rho=(M*M.H).applyfunc(expand)
            Cs=[random.choice(RV) for _ in range(npos)]
            rp=Matrix(n,n,lambda a,b: expand(ip(Cs[pos[b]],Cs[pos[a]])*rho[a,b]))
            # P1
            for a in range(n):
                for b in range(n):
                    if pos[a]==pos[b] and expand(rp[a,b]-dr*rho[a,b])!=0: fails['P1']+=1
            D=(rp-dr*rho).applyfunc(expand)
            changed=[(a,b) for a in range(n) for b in range(n) if D[a,b]!=0]
            for (a,b) in changed:
                if pos[a]==pos[b]: fails['P4']+=1
            # P2 on all pairs
            if n%2==0:
              for u in range(n):
                for v in range(n):
                    if u==v: continue
                    rest=[k for k in range(n) if k not in (u,v)]
                    pairing=[(rest[2*k],rest[2*k+1]) for k in range(len(rest)//2)]
                    for g in [1,I]:
                        A=buildA(n,u,v,g,pairing)
                        if (A.H*A-2*eye(n)).applyfunc(expand)!=zeros(n,n): fails['P5']+=1
                        w=expand((A*rho*A.H)[u,u])
                        if expand(w-(rho[u,u]+rho[v,v]+2*re(expand(g*rho[v,u]))))!=0: fails['P2']+=1
                        if expand(w-(rho[u,u]+rho[v,v]+2*re(expand(g*rho[u,v]))))!=0: fails['P2b']+=1
            if not changed or n%2: continue
            ct['qual']+=1
            u,v=changed[0]
            rest=[k for k in range(n) if k not in (u,v)]
            pairings=[[(rest[2*k],rest[2*k+1]) for k in range(len(rest)//2)]]
            if len(rest)>=4: r2=rest[1:]+rest[:1]; pairings.append([(r2[2*k],r2[2*k+1]) for k in range(len(r2)//2)])
            for pr in pairings:
                ok=False
                for g in [1,I]:
                    A=buildA(n,u,v,g,pr)
                    if expand((A*rp*A.H)[u,u]-dr*(A*rho*A.H)[u,u])!=0: ok=True
                if not ok: fails['P3']+=1; log('P3 FAIL',n,dr,u,v)
log('instances',ct['inst'],'qualifying for P3 (even n, rho\'!=d_r rho)',ct['qual'])
# P6 exhaustive 3x3
vals=[0,1,-1,1j,-1j]
cnt=0
for e in itertools.product(range(5),repeat=9):
    A=[[vals[e[3*r+c]] for c in range(3)] for r in range(3)]
    good=True
    for j in range(3):
        for k in range(3):
            s=sum(complex(A[r][j]).conjugate()*A[r][k] for r in range(3))  # entries are exact Gaussian ints in complex form
            if s!=(2 if j==k else 0): good=False;break
        if not good:break
    if good: cnt+=1
if cnt: fails['P6']+=1
log('P6 3x3 solutions',cnt,'of',5**9)
# P7 5x5 backtracking, Gaussian ints as (re,im) int tuples
U=[(1,0),(-1,0),(0,1),(0,-1)]
def cj(z):return (z[0],-z[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
cols=[]
for s in itertools.combinations(range(5),2):
    for a in U:
        for b in U:
            c=[(0,0)]*5;c[s[0]]=a;c[s[1]]=b;cols.append(c)
def inner(c1,c2):
    t=[0,0]
    for x,y in zip(c1,c2):
        p=mul(cj(x),y);t[0]+=p[0];t[1]+=p[1]
    return tuple(t)
sol=0
def bt(chosen):
    global sol
    if len(chosen)==5: sol+=1; return
    for c in cols:
        if all(inner(c,d)==(0,0) for d in chosen): bt(chosen+[c])
bt([])
if sol: fails['P7']+=1
log('P7 5x5 solutions (columns weight 2)',sol)
log('fails',fails)
