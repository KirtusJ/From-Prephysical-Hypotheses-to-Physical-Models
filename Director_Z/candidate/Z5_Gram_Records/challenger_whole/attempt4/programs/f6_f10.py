"""Challenger attempt4: F6 and F10 of Z5 "Gram Records" (FORM.md lines 26-27). Exact: ints and Fractions only.

PREDICATES (fixed before the first run):
 K_DEF   for every pair with not both arms zero: (W+ - W-)/(W+ + W-) == 2Re<vi,vj>/(|vi|^2+|vj|^2), W+- = |vi +- vj|^2.
 F6_BND  Sum_{i<j} K_ij >= -n/2 on every instance in which every pair is defined (at most one zero arm).
 F6_EQ   on instances with all arms non-zero: Sum K == -n/2  <=>  within every class of equal norm the vectors sum to 0.
         (=> and <= counted separately as F6_EQa, F6_EQb.)
 F6_ZERO instances with exactly one zero arm: equality never holds (informational; text excludes zero arms from the iff).
 Range: arms in Z[i]^m; (n,m,alphabet) in: (1..4, 1, {0,1,-1,i,-i,2,1+i}); (2..3, 2, same); (4, 2, {0,1,-1,i}). Exhaustive.
 F10_PM  min over s in {+-1}^n of Sum_{i<j} s_i s_j == -(n-1)/2 (n odd), -n/2 (n even), n = 2..14 exhaustive.
 F10_ROOT n-th-root scalar arms give Sum K == -n/2 exactly, n = 2..10 (one past the text's 9)  [via cyclotomic-free identity:
          Sum_{i<j} Re(w^(i-j)) = (|Sum w^j|^2 - n)/2 with Sum w^j = 0; checked with sympy exact].
 F10_ii  text (ii): "strength ratios <= rho: Sum K >= -c(n-1)/2 - (1-c) floor(n^2/4), c = 2 rho/(1+rho^2)".  The sentence has no
         "odd n".  Predicate as worded: for every n = 2..8, rho in {1,2,3}, strengths x_i in {1,rho}, signs s in {+-1}^n,
         K_ij = 2 x_i x_j s_i s_j/(x_i^2+x_j^2):  Sum K >= bound.   Reported separately for odd and even n.
 F10_iv  x = (1,-2,4) gives -96/85.
 F10_M2  text (i): "M = 6 is least" and "the arms are class vectors only when the class's M is a multiple of n".
         Test: arms v_i = e_i - e_(i+1 mod n) (entries 0,+-1): Sum K == -n/2 for n = 3..9 (F6 formula).  And for n = 3 an explicit
         construction with +-1 gains only: walker 4 vertices, register 4 vertices; tick 1 (HxH) on the walker (degree 4);
         tick 2 the instrument G = sum_x |x><x| (x) C_x, C_x degree-2 +-1 class steps with C_x e_0 = v_x (x = 0,1,2), C_3 = C_0;
         tick 3 a degree-2 +-1 analyzer on the pair (i,j) (and on the other pair).  Each step is checked against D1 with M = 2.
         W+ = Gram weight at walker vertex i (sum port), W- at j (difference port), summed over the register.
         Predicate: Sum_{i<j in {0,1,2}} K_ij == -3/2 < -1.  (Three different steps in sequence, not one homogeneous step:
         the same caveat the text gives for its own (i).)
Usage: python3 f6_f10.py <result-file>
"""
import sys, itertools
from fractions import Fraction as Fr
out=open(sys.argv[1],'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def n2(v): return sum(x*x+y*y for x,y in v)
def reip(u,v): return sum(a[0]*b[0]+a[1]*b[1] for a,b in zip(u,v))
def addv(u,v,s=1): return tuple((a[0]+s*b[0],a[1]+s*b[1]) for a,b in zip(u,v))
ALPH=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(1,1)]
tot=dict(inst=0,defined=0,kdef_fail=0,bnd_fail=0,nonzero=0,eq=0,eqa_fail=0,eqb_fail=0,cond=0,onezero=0,onezero_eq=0)
examples=[]
def run(n,m,alph):
    vecs=list(itertools.product(alph,repeat=m)); zero=tuple((0,0) for _ in range(m))
    nn={v:n2(v) for v in vecs}
    for arms in itertools.product(vecs,repeat=n):
        tot['inst']+=1
        nz=sum(1 for v in arms if v==zero)
        if nz>1: continue
        tot['defined']+=1
        S=Fr(0)
        for i in range(n):
            for j in range(i+1,n):
                K=Fr(2*reip(arms[i],arms[j]),nn[arms[i]]+nn[arms[j]])
                wp=n2(addv(arms[i],arms[j])); wm=n2(addv(arms[i],arms[j],-1))
                if Fr(wp-wm,wp+wm)!=K: tot['kdef_fail']+=1
                S+=K
        if S< Fr(-n,2): tot['bnd_fail']+=1; examples.append(('BND',arms,S))
        eq=(S==Fr(-n,2))
        if nz==1:
            tot['onezero']+=1; tot['onezero_eq']+=eq; continue
        tot['nonzero']+=1
        cls={}
        for v in arms: cls.setdefault(nn[v],[]).append(v)
        cond=True
        for vs in cls.values():
            s=zero
            for v in vs: s=addv(s,v)
            if s!=zero: cond=False
        tot['eq']+=eq; tot['cond']+=cond
        if eq and not cond: tot['eqa_fail']+=1; examples.append(('EQa',arms,S))
        if cond and not eq: tot['eqb_fail']+=1; examples.append(('EQb',arms,S))
for n in (1,2,3,4): run(n,1,ALPH)
for n in (2,3): run(n,2,ALPH)
run(4,2,ALPH[:4])
P('F6',tot); P('F6 examples of failure (first 5)',examples[:5])
# F10_PM
for n in range(2,15):
    mn=min((sum(s)**2-n) for s in itertools.product((1,-1),repeat=n))  # 2*Sum
    mn2=min(sum(s[i]*s[j] for i in range(n) for j in range(i+1,n)) for s in itertools.product((1,-1),repeat=n)) if n<=10 else None
    exp=Fr(-(n-1),2) if n%2 else Fr(-n,2)
    P('F10_PM n',n,'min',Fr(mn,2),'direct',mn2,'text',exp,'OK' if Fr(mn,2)==exp and (mn2 is None or mn2==exp) else 'FAIL')
import sympy as sp
for n in range(2,11):
    w=sp.exp(2*sp.pi*sp.I/n)
    tot_=sp.simplify(sp.minimal_polynomial(sum(w**j for j in range(n)),sp.Symbol('x')))
    P('F10_ROOT n',n,'min poly of Sum w^j:',tot_,'=> Sum K = (0 - n)/2 = ',Fr(-n,2),'OK' if tot_==sp.Symbol('x') else 'FAIL')
# F10_ii
for n in range(2,9):
    for rho in (1,2,3):
        c=Fr(2*rho,1+rho*rho); bound=-c*Fr(n-1,2)-(1-c)*((n*n)//4)
        worst=None; nviol=0; ninst=0
        for xs in itertools.product((1,rho),repeat=n) if rho>1 else [tuple([1]*n)]:
            for s in itertools.product((1,-1),repeat=n-1):
                s=(1,)+s; ninst+=1
                S=sum(Fr(2*xs[i]*xs[j]*s[i]*s[j],xs[i]**2+xs[j]**2) for i in range(n) for j in range(i+1,n))
                if worst is None or S<worst: worst=S
                if S<bound: nviol+=1
        P('F10_ii n',n,'odd' if n%2 else 'even','rho',rho,'c',c,'bound',bound,'min found',worst,'instances',ninst,'violations',nviol,'HOLDS' if nviol==0 else 'FAILS AS WORDED')
x=(1,-2,4); P('F10_iv',sum(Fr(2*x[i]*x[j],x[i]**2+x[j]**2) for i in range(3) for j in range(i+1,3)))
# F10_M2 vector level
for n in range(3,10):
    arms=[tuple((1 if k==i else (-1 if k==(i+1)%n else 0)) for k in range(n)) for i in range(n)]
    S=sum(Fr(2*sum(a*b for a,b in zip(arms[i],arms[j])),2+2) for i in range(n) for j in range(i+1,n))
    P('F10_M2 vector arms e_i-e_(i+1), n',n,'Sum K',S,'OK' if S==Fr(-n,2) else 'FAIL')
# F10_M2 in-class construction, integers only
import numpy as np
def is_class_pm(A):
    A=np.array(A,dtype=object); n=A.shape[0]
    if any(e not in (0,1,-1) for e in A.flat): return None
    d=sum(1 for e in A[0] if e!=0)
    if any(sum(1 for e in A[i] if e!=0)!=d for i in range(n)) or any(sum(1 for e in A[:,i] if e!=0)!=d for i in range(n)): return None
    return d if (A.T.dot(A)==d*np.eye(n,dtype=object)).all() else None
H=np.array([[1,1],[1,-1]],dtype=object); I4=np.eye(4,dtype=object); I2=np.eye(2,dtype=object)
def blockC(a,b,c,d_):
    """degree-2 +-1 step on 4 register vertices whose column 0 is e_a - e_b; second block on (c,d_)."""
    C=np.zeros((4,4),dtype=object)
    C[a,0]=1; C[b,0]=-1; C[a,1]=1; C[b,1]=1; C[c,2]=1; C[d_,2]=1; C[c,3]=1; C[d_,3]=-1
    return C
Cs=[blockC(0,1,2,3),blockC(1,2,0,3),blockC(2,0,1,3),blockC(0,1,2,3)]
for C in Cs: assert is_class_pm(C)==2
P('instrument register columns C_x e_0:',[list(C[:,0]) for C in Cs])
T1=np.kron(np.kron(H,H),I4); G=np.zeros((16,16),dtype=object)
for x in range(4): G[4*x:4*x+4,4*x:4*x+4]=Cs[x]
P('D1 degrees with gains +-1: tick1',is_class_pm(T1),'instrument G',is_class_pm(G))
start=np.zeros(16,dtype=object); start[0]=1   # walker 0, register 0
st=G.dot(T1.dot(start))
SK=Fr(0)
for i,j in ((0,1),(0,2),(1,2)):
    k_,l_=[t for t in range(4) if t not in (i,j)]
    B=np.zeros((4,4),dtype=object)
    B[i,i]=1;B[i,j]=1;B[j,i]=1;B[j,j]=-1; B[k_,k_]=1;B[k_,l_]=1;B[l_,k_]=1;B[l_,l_]=-1
    T3=np.kron(B,I4); dB=is_class_pm(T3)
    fin=T3.dot(st)
    Wp=sum(int(fin[4*i+r])**2 for r in range(4)); Wm=sum(int(fin[4*j+r])**2 for r in range(4))
    K=Fr(Wp-Wm,Wp+Wm); SK+=K
    P('pair',(i,j),'analyzer degree',dB,'W+ (unnormalised, x 1/16)',Wp,'W-',Wm,'K',K)
P('F10_M2 in-class, M = 2, n = 3: Sum K =',SK,'; -3/2 reached:',SK==Fr(-3,2),'; below the +-1 minimum -1:',SK<-1)
out.close()
