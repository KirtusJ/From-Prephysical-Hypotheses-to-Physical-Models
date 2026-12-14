"""Challenger program, three-arm contrast. Predicates fixed before first run:
P1 F3=[w^{jk}] is a class step (entries modulus 1, d=3 per column, A*A=3I), exact.
P2 Square, port 1, masks e_i and e_i+e_j: C_AB=C_BC=C_CA=-1/2 exactly; face v=(1,1,1) value = -1/2 < 0.
P3 Every port k of F3: all three C equal Re w^{k(i-j)}; port 0 gives +1 each.
P4 Count rule, exhaustive over 3x3 class steps with gains in {1,i,-1,-i}: whenever arms i,j both reach port k,
   C_ij = 0; report how many (step,port,pair) qualify and how many have C undefined (P_i*P_j=0).
P5 Mask-free: 6 vertices A,B,C,D,E,F. Preparation step F3+F3 (class, d=3) applied to e_B gives (1,w,w^2,0,0,0)
   on A,B,C. Three comparison steps S_AB,S_BC,S_CA (d=2, H blocks pairing the two arms, the third arm with
   an empty vertex, the last two empties together) are class steps. Contrast K_ij=(W+ - W-)/(W+ + W-) at
   the pair's two ports equals -1/2 exactly for all three; sum -3/2.
P6 G6 rule for the P5 experiment (records r_i in {0,1,2}, signs s_i=+-1 per arm, independent of the step
   chosen; equal records add before squaring, different after): every deterministic assignment gives a
   triple satisfying all four faces 1+v.K>=0 (v1v2v3=1); faces are linear so mixtures do too.
P7 The P5 triple violates face (1,1,1).
P8 Control: class test rejects F3 with one entry replaced by 2 and with one entry zeroed.
"""
import itertools, sympy as sp, hashlib, os
out='results.txt'
assert not os.path.exists(out), 'refuse to overwrite'
L=[]
def rep(*a):
    s=' '.join(str(x) for x in a); print(s); L.append(s)
w=sp.exp(2*sp.pi*sp.I/3)
def simp(x): return sp.nsimplify(sp.simplify(sp.expand_complex(x)))
def isclass(A):
    n=A.shape[0]; ds=set()
    for c in range(n):
        nz=[A[r,c] for r in range(n) if simp(A[r,c])!=0]
        if any(simp(sp.Abs(x)-1)!=0 for x in nz): return False
        ds.add(len(nz))
    if len(ds)!=1: return False
    d=ds.pop(); M=(A.H*A-d*sp.eye(n)).applyfunc(simp)
    return M==sp.zeros(n,n)
F3=sp.Matrix(3,3,lambda j,k:w**(j*k))
rep('P1',isclass(F3))
def C(A,k,i,j,n):
    e=lambda idx: sp.Matrix([1 if t in idx else 0 for t in range(n)])
    P=lambda idx: simp(sp.Abs((A*e(idx))[k])**2)
    Pi,Pj,Pij=P([i]),P([j]),P([i,j])
    return simp((Pij-Pi-Pj)/(2*sp.sqrt(Pi*Pj)))
c=[C(F3,1,1,2,3),C(F3,1,2,0,3),C(F3,1,0,1,3)]
rep('P2 port1 (C_BC,C_CA,C_AB)=',c,'face111=',simp(1+sum(c)), all(x==sp.Rational(-1,2) for x in c) and simp(1+sum(c))<0)
ok=True
for k in range(3):
    cs=[C(F3,k,i,j,3) for i,j in [(1,2),(2,0),(0,1)]]
    exp=[simp(sp.re(sp.expand_complex(w**(k*(i-j))))) for i,j in [(1,2),(2,0),(0,1)]]
    rep(' port',k,cs); ok&= (cs==exp)
rep('P3',ok and all(C(F3,0,i,j,3)==1 for i,j in [(1,2),(2,0),(0,1)]))
# P4 exhaustive, Gaussian-integer exact
G=[0,1,1j,-1,-1j]; q=0; und=0; bad=0; nsteps=0
for ent in itertools.product(G,repeat=9):
    A=[ent[0:3],ent[3:6],ent[6:9]]
    cols=[[A[r][c] for r in range(3)] for c in range(3)]
    ds={sum(1 for x in col if x!=0) for col in cols}
    if len(ds)!=1 or 0 in ds: continue
    d=ds.pop()
    if any(sum(A[r][a].conjugate()*A[r][b] for r in range(3))!=(d if a==b else 0) for a in range(3) for b in range(3)): continue
    nsteps+=1
    for k in range(3):
        for i,j in [(0,1),(1,2),(2,0)]:
            Pi=int(A[k][i]!=0); Pj=int(A[k][j]!=0); Pij=Pi+Pj
            if Pi*Pj==0: und+=1; continue
            q+=1
            if Pij-Pi-Pj!=0: bad+=1
rep('P4 class steps n=3 gains 4th roots:',nsteps,'qualifying (step,port,pair):',q,'undefined:',und,'nonzero C:',bad, bad==0)
# P5
Z=sp.zeros(3,3)
Prep=sp.diag(F3,F3)
rep('P5 prep class:',isclass(Prep))
psi=Prep*sp.Matrix([0,1,0,0,0,0]); rep(' psi=',[simp(x) for x in psi])
H=sp.Matrix([[1,1],[1,-1]])
def pairstep(pairs):
    S=sp.zeros(6,6)
    for (a,b) in pairs:
        S[a,a]=1;S[a,b]=1;S[b,a]=1;S[b,b]=-1
    return S
steps={'AB':[(0,1),(2,3),(4,5)],'BC':[(1,2),(0,3),(4,5)],'CA':[(2,0),(1,3),(4,5)]}
K={}; ok5=True
for nm,pr in steps.items():
    S=pairstep(pr); ok5&=isclass(S)
    out_=S*psi; a,b=pr[0]
    Wp=simp(sp.Abs(out_[a])**2); Wm=simp(sp.Abs(out_[b])**2)
    K[nm]=simp((Wp-Wm)/(Wp+Wm)); rep(' step',nm,'class',isclass(S),'W+',Wp,'W-',Wm,'K',K[nm])
rep('P5',ok5 and all(v==sp.Rational(-1,2) for v in K.values()), 'sum',simp(sum(K.values())))
# P6 G6 rule
faces=[v for v in itertools.product([1,-1],repeat=3) if v[0]*v[1]*v[2]==1]
trip=set(); ok6=True
for r in itertools.product(range(3),repeat=3):
    for s in itertools.product([1,-1],repeat=3):
        Kg={}
        for nm,(i,j) in {'BC':(1,2),'CA':(2,0),'AB':(0,1)}.items():
            if r[i]==r[j]: Wp=(s[i]+s[j])**2; Wm=(s[i]-s[j])**2
            else: Wp=2; Wm=2   # different records: add after squaring, 1+1 each port
            Kg[nm]=sp.Rational(Wp-Wm,Wp+Wm)
        t=(Kg['BC'],Kg['CA'],Kg['AB']); trip.add(t)
        ok6&=all(1+v[0]*t[0]+v[1]*t[1]+v[2]*t[2]>=0 for v in faces)
rep('P6 G6 triples (BC,CA,AB):',sorted(trip)); rep('P6',ok6)
qt=(K['BC'],K['CA'],K['AB'])
rep('P7 face values for quantum triple:',[simp(1+sum(v[m]*qt[m] for m in range(3))) for v in faces], simp(1+sum(qt))<0)
B1=F3.copy(); B1[0,0]=2; B2=F3.copy(); B2[0,0]=0
rep('P8',(not isclass(B1)) and (not isclass(B2)))
open(out,'w').write('\n'.join(L)+'\n')
