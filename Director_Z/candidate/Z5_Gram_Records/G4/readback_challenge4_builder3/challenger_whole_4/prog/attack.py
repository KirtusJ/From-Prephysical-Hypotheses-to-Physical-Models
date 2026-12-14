"""Challenger program for Z5 'Gram Records'. Predicates fixed before the first run.
P01 control: K_01 for v_j=w^j equals -1/2 exactly (sympy, simplified difference == 0).
P02 F9: sqrt(30+12 sqrt6) lies in [7.7067415, 7.7067425) (exact, by squaring rationals).
P03 F9: sqrt(30+12 sqrt6) > 1540327335869/200000000000 (exact).
P04 F9: 1540327335869/200000000000 == Fraction('7.701636679345').
P05 F10: min over s in {+-1}^n of sum_{i<j} s_i s_j is -(n-1)/2 (n odd), -n/2 (n even), n=2..9 exhaustive (expectation min = vertex min since linear).
P06 F10/E6: n-th-root unit arms give sum K = -n/2 exactly, n=2..9 (sympy).
P07 F6: no sampled+locally-descended configuration has sum K < -n/2 - 1e-9 (n=3..6, dims 1..3, unequal norms). Tolerance basis: double rounding of O(n^2) terms of size <=1. Report minimum found.
P08 F6 iff: (a) distinct-norm classes each summing to zero give -n/2 exactly; (b) norms (1,1,2,2,...) with unit vectors summing to 0 overall but NOT per class give sum K > -n/2 (exact sympy).
P09 F2: no 3x3 matrix with entries in {0}u mu_4, two non-zeros per row and column, A*A=2I (exhaustive); no 2x2 degree-2 matrix over mu_3 (exhaustive).
P10 F3: on class carriers (N=2,3,4) with class instruments (register degree 2, M in {4,6,8,12}), every instance with sigma != rho (Frobenius > 1e-9) shows a launch-vertex read difference > 1e-9 at some t in 0..N(N-1) after the intervention. Report qualifying counts.
P11 E8 count: sum_{n=3..5} 8^n * surj(n,3) == 5065728; and I3 == 0 exhaustively for n=3 (exact Gaussian integers, 2 register vertices, mu_4 gains).
P12 ANSWERS tally by program: 23 entries, 2 ADDED, 6 FOLLOWS (3 with scope text), 15 SILENT.
P13 F7: H diag(1,e^{i pi/4}): minimal polynomial of zeta+1/zeta+... gives non-integral coefficient (exact); and no t<=2000 with ||U^t - e^{i th} I|| < 1e-6 (numerical side check).
P14 D4: two Hadamard ticks, positive histories -> (1,1/4), total 5/4; one-site Hadamard register, S=end 0: 1/2 vs unrestricted 1.
P15 Closure iff: A=H (2x2), all pairs (C0,C1) of 2x2 matrices with entries in {0}u mu_4: (A(x)I)G in class (entries 0/mu4, X*X=D I, D>0) iff each C_x class (C*C = c I, c>0) with equal degree. Exhaustive.
P16 Closure counterexample: B=C0=C1=H, A=I gives (A(x)B)G = I(x)2I, not class.
"""
import itertools, math, cmath, random, sys, os
from fractions import Fraction
import numpy as np, sympy as sp
OUT='/tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_4/runs/'+sys.argv[1]
f=open(OUT,'x')
def rep(name,ok,info=''):
    line=f"{name} {'PASS' if ok else 'FAIL'} {info}"; print(line); f.write(line+'\n'); f.flush()
w=sp.exp(2*sp.pi*sp.I/3)
K=2*sp.re(sp.conjugate(1)*w)/(1+sp.Abs(w)**2)
rep('P01',sp.simplify(K+sp.Rational(1,2))==0,str(sp.nsimplify(K)))
x=sp.sqrt(30+12*sp.sqrt(6)); lo=sp.Rational('7.7067415'); hi=sp.Rational('7.7067425')
rep('P02',bool(lo**2<30+12*sp.sqrt(6)) and bool(30+12*sp.sqrt(6)<hi**2),str(sp.N(x,15)))
b=sp.Rational(1540327335869,200000000000)
rep('P03',bool(sp.simplify(x-b)>0),str(sp.N(x-b,10)))
rep('P04',Fraction(1540327335869,200000000000)==Fraction('7.701636679345'))
ok=True;info=[]
for n in range(2,10):
    m=min(sum(s[i]*s[j] for i in range(n) for j in range(i+1,n)) for s in itertools.product([1,-1],repeat=n))
    exp=Fraction(-(n-1),2) if n%2 else Fraction(-n,2); ok&= (m==exp); info.append(f"{n}:{m}")
rep('P05',ok,' '.join(info))
ok=True
for n in range(2,10):
    z=[sp.exp(2*sp.pi*sp.I*j/n) for j in range(n)]
    s=sum(2*sp.re(sp.expand(sp.conjugate(z[i])*z[j]))/2 for i in range(n) for j in range(i+1,n))
    ok&= sp.nsimplify(sp.N(s,50))==sp.Rational(-n,2) and abs(sp.N(s+sp.Rational(n,2),60))<1e-50
rep('P06',ok)
def sumK(V):
    n=len(V);s=0.0
    for i in range(n):
        for j in range(i+1,n):
            d=np.vdot(V[i],V[i]).real+np.vdot(V[j],V[j]).real
            s+=2*np.vdot(V[i],V[j]).real/d
    return s
rng=np.random.default_rng(12345);worst={}
for n in range(3,7):
    for dim in (1,2,3):
        best=1e9
        for trial in range(150):
            V=rng.normal(size=(n,dim))+1j*rng.normal(size=(n,dim)); V*=np.exp(rng.normal(size=(n,1)))
            cur=sumK(V);step=0.3
            for it in range(300):
                W=V+step*(rng.normal(size=V.shape)+1j*rng.normal(size=V.shape))*np.abs(V).mean()
                c=sumK(W)
                if c<cur: V,cur=W,c
                else: step*=0.98
            best=min(best,cur)
        worst[(n,dim)]=best-(-n/2)
rep('P07',all(v>-1e-9 for v in worst.values()),'min(sumK+n/2)='+str(min(worst.values())))
def sumKexact(V):
    n=len(V);return sp.nsimplify(sum(2*sp.re(sp.expand(sp.conjugate(V[i])*V[j]))/(sp.Abs(V[i])**2+sp.Abs(V[j])**2) for i in range(n) for j in range(i+1,n)))
Va=[1,-1,2*w,2*w**2,2]  # class norm1 sum 0, class norm2: 2(w+w^2+1)=0
a=sp.simplify(sumKexact(Va)+sp.Rational(5,2))
u=[1,w,w**2,1,w,w**2]; Vb=[u[0],u[1],2*u[2]]  # overall unit sum 0 but classes {1,1},{2} not
bb=sp.simplify(sumKexact(Vb)+sp.Rational(3,2))
rep('P08',a==0 and bool(sp.N(bb)>1e-12),f"a={a} b={sp.N(bb)}")
mu4=[1,1j,-1,-1j];cnt=0
for rows in itertools.product(itertools.combinations(range(3),2),repeat=3):
    sup=[(r,c) for r,cs in enumerate(rows) for c in cs]
    if any(sum(1 for (r,c) in sup if c==cc)!=2 for cc in range(3)): continue
    for ph in itertools.product(mu4,repeat=6):
        A=np.zeros((3,3),complex)
        for (r,c),p in zip(sup,ph): A[r,c]=p
        if np.allclose(A.conj().T@A,2*np.eye(3)): cnt+=1
mu3=[cmath.exp(2j*math.pi*k/3) for k in range(3)];cnt3=0
for ph in itertools.product(mu3,repeat=4):
    A=np.array(ph).reshape(2,2)
    if np.allclose(A.conj().T@A,2*np.eye(2)): cnt3+=1
rep('P09',cnt==0 and cnt3==0,f"N3M4={cnt} N2M3={cnt3}")
# P10
def perm(N,p):
    P=np.zeros((N,N));
    for i,j in enumerate(p): P[j,i]=1
    return P
def classsteps(N,M):
    roots=[cmath.exp(2j*math.pi*k/M) for k in range(M)]
    if N==2 and M%2==0: base=np.array([[1,1],[1,-1]],complex)
    elif N==3 and M%3==0: base=np.array([[mu3[(i*j)%3] for j in range(3)] for i in range(3)])
    elif N==4 and M%2==0: H=np.array([[1,1],[1,-1]],complex); base=np.kron(H,H)
    elif N==4 and M%4==0: base=np.array([[1j**(i*j) for j in range(4)] for i in range(4)])
    else: return []
    out=[]
    for _ in range(25):
        D1=np.diag([random.choice(roots) for _ in range(N)]);D2=np.diag([random.choice(roots) for _ in range(N)])
        out.append(perm(N,random.sample(range(N),N))@D1@base@D2)
    return out
random.seed(7);qual=0;tot=0;fails=[]
for N in (2,3,4):
  for M in (4,6,8,12):
    for A in classsteps(N,M):
      d=int(round(abs(np.vdot(A[:,0],A[:,0]))));U=A/math.sqrt(d)
      roots=[cmath.exp(2j*math.pi*k/M) for k in range(M)]
      for _ in range(6):
        v=random.randrange(N);k=random.randrange(0,5)
        psi=np.linalg.matrix_power(U,k)[:,v];rho=np.outer(psi,psi.conj())
        # register vectors C_x|0>, C_x degree-2 on 2 register vertices: columns (a,b) unimodular
        R=[np.array([random.choice(roots),random.choice(roots)])/math.sqrt(2) for _ in range(N)]
        G=np.array([[np.vdot(R[y],R[x]) for y in range(N)] for x in range(N)])
        sig=rho*G;tot+=1
        if np.linalg.norm(sig-rho)<1e-9: continue
        qual+=1;seen=False;Ut=np.eye(N)
        for t in range(N*(N-1)+1):
            if abs((Ut@(sig-rho)@Ut.conj().T)[v,v])>1e-9: seen=True;break
            Ut=U@Ut
        if not seen: fails.append((N,M,k,v))
rep('P10',not fails,f"qualifying {qual} of {tot}; unseen {len(fails)}")
def surj(n,k): return sum((-1)**i*math.comb(k,i)*(k-i)**n for i in range(k+1))
c=sum(8**n*surj(n,3) for n in range(3,6))
g4=[1,1j,-1,-1j];bad=0;cases=0
def mu(S,lab):
    vec=[0,0]
    for h in S: a,r=lab[h]; vec[r]+=a
    return abs(vec[0])**2+abs(vec[1])**2
for lab in itertools.product([(a,r) for a in g4 for r in (0,1)],repeat=3):
    for asg in itertools.product(range(3),repeat=3):
        if len(set(asg))<3: continue
        cases+=1;Aset=[h for h in range(3) if asg[h]==0];Bs=[h for h in range(3) if asg[h]==1];Cs=[h for h in range(3) if asg[h]==2]
        I3=mu(Aset+Bs+Cs,lab)-mu(Aset+Bs,lab)-mu(Aset+Cs,lab)-mu(Bs+Cs,lab)+mu(Aset,lab)+mu(Bs,lab)+mu(Cs,lab)
        if abs(I3)>1e-12: bad+=1
rep('P11',c==5065728 and bad==0,f"count={c} n3cases={cases} I3nonzero={bad}")
txt=open('/tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_4/text/ANSWERS.md').read()
marks=[];scoped=0
for line in txt.splitlines():
    if line.startswith('|') and not line.startswith('|---') and not line.startswith('| Question') and not line.startswith('| Problem'):
        cells=[c.strip() for c in line.strip('|').split('|')]
        m=cells[1]; marks.append(m.split(',')[0].strip())
        if m.startswith('FOLLOWS') and ',' in m: scoped+=1
from collections import Counter
C=Counter(marks)
rep('P12',len(marks)==23 and C['ADDED']==2 and C['FOLLOWS']==6 and C['SILENT']==15 and scoped==3,f"{len(marks)} {dict(C)} scoped={scoped}")
y=sp.symbols('y'); om=sp.exp(sp.I*sp.pi/4)
trU=(1-om)/sp.sqrt(2); detU=-om
val=sp.nsimplify(sp.simplify(sp.expand(trU**2/detU)-2))  # = zeta+1/zeta
mp=sp.minimal_polynomial(val,y)
Uh=np.array([[1,np.exp(1j*np.pi/4)],[1,-np.exp(1j*np.pi/4)]])/math.sqrt(2);Ut=np.eye(2);near=[]
for t in range(1,2001):
    Ut=Uh@Ut; ph=Ut[0,0]/abs(Ut[0,0]) if abs(Ut[0,0])>1e-12 else 1
    if np.linalg.norm(Ut-ph*np.eye(2))<1e-6: near.append(t)
rep('P13',sp.Poly(mp,y).LC()!=1 and not near,f"zeta+1/zeta={val} minpoly={mp} near={near[:3]}")
H=np.array([[1,1],[1,-1]])/math.sqrt(2);ws=[0,0]
for m1 in (0,1):
    for yv in (0,1):
        a=H[yv,m1]*H[m1,0]
        if a>0: ws[yv]+=a
W=[Fraction(round(x*x*4),4) for x in ws]
rep('P14',W==[1,Fraction(1,4)] and sum(W)==Fraction(5,4) and abs(abs(H[0,0])**2-0.5)<1e-15,str(W))
opts=[0]+mu4;Hm=np.array([[1,1],[1,-1]],complex);agree=0;dis=[]
def isclass(X):
    if not all(abs(e)<1e-9 or abs(abs(e)-1)<1e-9 for e in X.flat): return False
    P=X.conj().T@X; D=P[0,0].real
    return D>0.5 and np.allclose(P,D*np.eye(len(X)))
Cs=[np.array(e,complex).reshape(2,2) for e in itertools.product(opts,repeat=4)]
cls=[(isclass(Cm), int(round((Cm.conj().T@Cm)[0,0].real))) for Cm in Cs]
for i in range(len(Cs)):
    for j in range(len(Cs)):
        G=np.zeros((4,4),complex);G[0:2,0:2]=Cs[i];G[2:4,2:4]=Cs[j]
        X=np.kron(Hm,np.eye(2))@G
        lhs=isclass(X); rhs=cls[i][0] and cls[j][0] and cls[i][1]==cls[j][1]
        if lhs==rhs: agree+=1
        else: dis.append((i,j))
rep('P15',not dis,f"pairs {len(Cs)**2} agree {agree} disagree {len(dis)}")
G=np.kron(np.eye(2),Hm);X=np.kron(np.eye(2),Hm)@G
rep('P16',np.allclose(X,2*np.eye(4)) and not isclass(X))
f.close()
