"""Exact re-evaluation of the M = 24 configuration found by network_class2.py (cls2_M24_run1). Director Z6, 11 Dec 2026.
Configuration (24th-root gains, w = exp(2 pi i/24)):
  V_A = [[1,1],[1,-1]]/sqrt2 (gains exponents (0,0,0,12)), V_C = [[1,w^3],[1,w^15]]/sqrt2 ((0,3,0,15)),
  sources (V_A (x) I) Phi+ on (A,B1) and (I (x) V_C) Phi+ on (B2,C) -- as built in network_class2: the second source
  applies V_C to C; Bob: Bell read; Alice settings x=1,2,3: S[3], S[0], S[9] = X, +Z, Y (S = [+Z,-Z,0, angle 2 pi k/24]).
  Charlie: for each z the observable in S maximizing its coefficient (indices recomputed here in floats, then
  everything is evaluated exactly).
Predicates (before the first run):
 E1  the exact T (sympy, radicals) agrees with the float 7.706742302257 to 1e-9.
 E2  exact T > 76605/10000 decided by sympy on the exact expression (sign of T - 76605/10000 via a certified
     interval: sympy's evalf with 50 digits AND the minimal polynomial's real root isolation agree).
 E3  control, forced: the same evaluation with V_A = V_C = I gives exactly 4 + 2 sqrt2 (difference simplifies to 0).
Also printed: the exact T in simplest radical form, and Charlie's six observables.
"""
import sys, sympy as sp, numpy as np, itertools
w=sp.exp(2*sp.pi*sp.I/24)
I2=sp.eye(2); X=sp.Matrix([[0,1],[1,0]]); Y=sp.Matrix([[0,-sp.I],[sp.I,0]]); Z=sp.Matrix([[1,0],[0,-1]])
def ket(*b):
    v=sp.Matrix([1])
    for x in b: v=sp.kronecker_product(v,sp.Matrix([1-x,x]))
    return v
r2=sp.sqrt(2)
phip=(ket(0,0)+ket(1,1))/r2
bell=[phip,(ket(0,0)-ket(1,1))/r2,(ket(1,0)+ket(0,1))/r2,(ket(1,0)-ket(0,1))/r2]
perm=(0,2,1,3); bs=[(0,0),(0,1),(1,0),(1,1)]
def Tb(b1,b2):
    C=sp.zeros(3,6); s=lambda e:(-1)**e
    C[0,0]+=s(b2);C[0,1]+=s(b2);C[1,0]+=s(b1);C[1,1]-=s(b1)
    C[0,2]+=s(b2);C[0,3]+=s(b2);C[2,2]-=s(b1+b2);C[2,3]+=s(b1+b2)
    C[1,4]+=s(b1);C[1,5]+=s(b1);C[2,4]-=s(b1+b2);C[2,5]+=s(b1+b2)
    return C
Wc=[Tb(*b) for b in bs]
def ec(e): return sp.nsimplify(sp.expand_complex(sp.expand(e)))
def Ks(VA,VC):
    Psi=sp.kronecker_product(sp.kronecker_product(VA,I2)*phip, sp.kronecker_product(I2,VC)*phip)
    out=[]
    for beta in bell:
        P=sp.kronecker_product(sp.kronecker_product(I2,beta*beta.H),I2); v=P*Psi
        rho=sp.zeros(4,4)
        for a in range(2):
          for d in range(2):
            for e in range(2):
              for f_ in range(2):
                rho[2*a+d,2*e+f_]=sum(v[8*a+4*b+2*c+d]*sp.conjugate(v[8*e+4*b+2*c+f_]) for b in range(2) for c in range(2))
        out.append(sp.Matrix(3,3,lambda i,j: ec((rho*sp.kronecker_product([X,Y,Z][i],[X,Y,Z][j])).trace())))
    return out
c=sp.cos(sp.pi/12*sp.Symbol('k'))
S=[sp.Matrix([0,0,1]),sp.Matrix([0,0,-1]),sp.zeros(3,1)]+[sp.Matrix([sp.cos(2*sp.pi*k/24),sp.sin(2*sp.pi*k/24),0]) for k in range(24)]
def T_exact(VA,VC,aidx):
    K=Ks(VA,VC); A=[S[i] for i in aidx]
    L=sp.zeros(6,3)
    for i in range(4):
        for x in range(3):
            for z in range(6):
                L[z,:]+=Wc[i][x,z]*(A[x].T*K[perm[i]])
    tot=0; ch=[]
    for z in range(6):
        vals=[float(sp.N((L[z,:]*s)[0],30)) for s in S]
        j=int(np.argmax(vals)); ch.append(j); tot+=(L[z,:]*S[j])[0]
    return sp.nsimplify(sp.radsimp(sp.simplify(sp.expand_complex(tot)))), ch
VA=sp.Matrix([[1,1],[1,-1]])/r2; VC=sp.Matrix([[1,w**3],[1,w**15]])/r2
T,ch=T_exact(VA,VC,(3,0,9))
d=T-sp.Rational(76605,10000)
e1=abs(float(sp.N(T,40))-7.706742302257)<1e-9
mp=sp.minimal_polynomial(T,sp.Symbol('t'))
roots=[r for r in sp.Poly(mp).intervals(eps=sp.Rational(1,10**15))]
iv=[(a,b) for (a,b),m in roots if a<=sp.Rational(77067,10000)<=b or (a<=float(sp.N(T,30))<=b)]
e2=sp.N(d,50)>0 and all(a>sp.Rational(76605,10000) for a,b in iv) and len(iv)==1
T0,_=T_exact(I2,I2,(3,0,9))
e3=sp.simplify(T0-(4+2*r2))==0
f=open(sys.argv[1],'x')
f.write(f"T exact = {T}\nT decimal = {sp.N(T,20)}\nminimal polynomial = {mp}\nisolating interval = {iv}\ncharlie indices = {ch}\ncontrol T0 = {T0}\n")
for n,o in (("E1",e1),("E2",e2),("E3",e3)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())

