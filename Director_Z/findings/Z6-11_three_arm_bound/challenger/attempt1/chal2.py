"""Rerun 2: n2 made integer-exact (run 1 used abs(z)**2, a float truncated by int(); kept in results.txt).
Predicates fixed before first run:
P1 control 2*1*2/(1+4) == 4/5 (exact).
P2 2*Int_0^oo a e^{-a^2 s} b e^{-b^2 s} ds == 2ab/(a^2+b^2) for symbolic a,b>0.
P3 det T (n=3) - prod((ai^2-aj^2)/(ai^2+aj^2))^2 simplifies to 0 (symbolic).
P4 For random Gaussian-integer vectors in C^d (d=1..3), n=2..6, every instance with all v_i != 0
   (hypothesis checked per instance, count reported) has sum_{i<j} K_ij >= -n/2 (exact rationals).
P5 equal norms + sum of units zero gives equality: n=3 cube roots of unity, n=4 {1,i,-1,-i} (exact sympy).
P6 'equality implies all norms equal' holds on exhaustive n=4, C^1, entries re,im in {-1..1}^... (expected to FAIL).
P7 equality <=> for each norm class the vectors in it sum to 0: exhaustive n=4, scalars in Z[i] with |re|,|im|<=1, plus {2,-2,2i,-2i}.
P8 n=3: no equality instance with unequal norms in the same exhaustive set (n=3 triples).
P9 sign faces: for each flip pattern v, 1 + v1 K_BC + v2 K_CA + v3 K_AB equals 1 + sumK of the set with one vector negated, and >= -1/2, over P4-style random n=3 instances.
"""
import random, itertools, sympy as sp
from fractions import Fraction as F
out=open('results2.txt','x'); 
def say(*a):
    s=' '.join(map(str,a)); print(s); out.write(s+'\n')
def ip(u,v): return sum((a*b.conjugate()).real for a,b in zip(u,v))  # Re<u,v>, ints
def n2(u): return sum(int(a.real)**2+int(a.imag)**2 for a in u)
def K(u,v): return F(2*int(ip(u,v)), int(n2(u)+n2(v)))
def S(vs): return sum(K(vs[i],vs[j]) for i in range(len(vs)) for j in range(i+1,len(vs)))
say('P1', 'PASS' if F(2*1*2,1+4)==F(4,5) else 'FAIL')
a,b,s=sp.symbols('a b s',positive=True)
I=sp.integrate(2*a*sp.exp(-a**2*s)*b*sp.exp(-b**2*s),(s,0,sp.oo))
say('P2','PASS' if sp.simplify(I-2*a*b/(a**2+b**2))==0 else 'FAIL', I)
A=sp.symbols('a1:4',positive=True)
t=lambda i,j: 2*A[i]*A[j]/(A[i]**2+A[j]**2)
T=sp.Matrix(3,3,lambda i,j: 1 if i==j else t(i,j))
rhs=sp.prod([((A[i]**2-A[j]**2)/(A[i]**2+A[j]**2))**2 for i,j in [(0,1),(0,2),(1,2)]])
say('P3','PASS' if sp.factor(sp.together(T.det()-rhs))==0 else 'FAIL')
random.seed(20261211)
q=0;bad=0;minr=None;tot=0
for _ in range(20000):
    n=random.randint(2,6);d=random.randint(1,3);tot+=1
    vs=[[complex(random.randint(-3,3),random.randint(-3,3)) for _ in range(d)] for _ in range(n)]
    vs=[[complex(int(z.real),int(z.imag)) for z in v] for v in vs]
    if any(n2(v)==0 for v in vs): continue
    q+=1; r=S(vs)+F(n,2)
    if r<0: bad+=1
    minr=r if minr is None else min(minr,r)
say('P4','PASS' if bad==0 else 'FAIL', f'qualified {q}/{tot}, violations {bad}, min(S+n/2)={minr}')
w=sp.exp(2*sp.pi*sp.I/3)
def Ks(u,v): return 2*sp.re(u*sp.conjugate(v))/(sp.Abs(u)**2+sp.Abs(v)**2)
def Ss(vs): return sum(Ks(vs[i],vs[j]) for i in range(len(vs)) for j in range(i+1,len(vs)))
e3=sp.simplify(Ss([1,w,w**2])+sp.Rational(3,2)); e4=sp.simplify(Ss([1,sp.I,-1,-sp.I])+2)
say('P5','PASS' if e3==0 and e4==0 else 'FAIL', e3, e4)
pts=[complex(x,y) for x in range(-1,2) for y in range(-1,2) if (x,y)!=(0,0)]+[2,-2,2j,-2j]
pts=[[complex(z)] for z in pts]
eqs=[];mism=[]
for vs in itertools.product(pts,repeat=4):
    eq = S(vs)==-2
    cls={}
    for v in vs: cls.setdefault(n2(v),[]).append(v[0])
    ch = all(sum(c)==0 for c in cls.values())
    if eq: eqs.append(vs)
    if eq!=ch: mism.append(vs)
uneq=[e for e in eqs if len({n2(v) for v in e})>1]
say('P6 unequal-norm equality cases n=4 (printed first):',len(uneq),'of',len(eqs),'equality cases; first:',[v[0] for v in uneq[0]] if uneq else None)
say('P6','PASS' if not uneq else 'FAIL')
say('P7','PASS' if not mism else 'FAIL', 'tuples',len(pts)**4,'mismatches',len(mism))
eq3=[vs for vs in itertools.product(pts,repeat=3) if S(vs)==F(-3,2)]
say('P8','PASS' if not [e for e in eq3 if len({n2(v) for v in e})>1] else 'FAIL','n=3 equality cases in set',len(eq3),'(cube roots not in Z[i]; vacuous search)')
bad=0;q=0
for _ in range(5000):
    d=random.randint(1,3)
    vs=[[complex(random.randint(-3,3),random.randint(-3,3)) for _ in range(d)] for _ in range(3)]
    if any(n2(v)==0 for v in vs): continue
    q+=1; Av,Bv,Cv=vs
    for sg,flip in [((1,-1,-1),0),((-1,1,-1),1),((-1,-1,1),2)]:
        face=1+sg[0]*K(Bv,Cv)+sg[1]*K(Cv,Av)+sg[2]*K(Av,Bv)
        ws=[list(v) for v in vs]; ws[flip]=[-z for z in ws[flip]]
        if face!=1+S(ws) or face<F(-1,2): bad+=1
say('P9','PASS' if bad==0 else 'FAIL',f'qualified {q}/5000, failures {bad}')
out.close()
