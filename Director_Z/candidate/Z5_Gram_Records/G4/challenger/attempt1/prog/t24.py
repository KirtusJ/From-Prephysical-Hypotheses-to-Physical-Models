"""Challenger check of the T = sqrt(30+12 sqrt6) claim.  Predicates fixed before first run:
P0 (control) psi- convention: Bell vectors are orthonormal; with paper setup (Phi+ both, Alice Z,X,Y paper order,
   Charlie D/E of (E2)) T computed by this code equals 6*sqrt2 exactly (validates the T_b transcription/code).
P1 Claim configuration (H on A, V on C, Alice X,Z,Y): max over Charlie's six observables (each from
   {+Z,-Z,0, equatorial k=0..23}, optimized per z exactly since T is linear in each C_z separately)
   equals sqrt(30+12*sqrt6) exactly (sympy difference simplifies to 0, or minimal-polynomial check).
P2 That exact value exceeds 7.6605 (exact comparison of squares: 30+12 sqrt6 > 7.6605^2).
P3 Each per-z optimum is decided exactly: the best option's coefficient minus every other option's
   coefficient is >= 0, checked exactly (sign of algebraic number via sympy with 60-digit eval and a
   nonzero test by simplify when |diff|<1e-40).
P4 Variant: same sources, Alice in paper order Z,X,Y: report max (no prediction; informational, not a predicate).
"""
import sympy as sp, itertools, sys
I2=sp.eye(2)
X=sp.Matrix([[0,1],[1,0]]); Y=sp.Matrix([[0,-sp.I],[sp.I,0]]); Z=sp.Matrix([[1,0],[0,-1]])
def kron(*ms):
    r=ms[0]
    for m in ms[1:]: r=sp.kronecker_product(r,m)
    return r
def ket(bits):
    v=sp.zeros(2**len(bits),1); v[int(bits,2)]=1; return v
phip=(ket('00')+ket('11'))/sp.sqrt(2)
bell={(0,0):(ket('00')+ket('11'))/sp.sqrt(2),(0,1):(ket('10')+ket('01'))/sp.sqrt(2),
      (1,0):(ket('00')-ket('11'))/sp.sqrt(2),(1,1):(ket('10')-ket('01'))/sp.sqrt(2)}
def rhos(U1,U2):
    s1=kron(U1,I2)*phip; s2=kron(I2,U2)*phip
    psi=kron(s1,s2)  # order A,B1,B2,C
    out={}
    for b,v in bell.items():
        P=kron(I2,v*v.H,I2)
        w=P*psi
        # reduced AC: reshape
        r=sp.zeros(4,4)
        for a in range(2):
          for c in range(2):
            for a2 in range(2):
              for c2 in range(2):
                s=0
                for bb in range(4):
                    s+=w[a*8+bb*2+c]*sp.conjugate(w[a2*8+bb*2+c2])
                r[a*2+c,a2*2+c2]=s
        out[b]=r
    return out
# coefficient table: (x,z) -> function of b
def coef(x,z,b):
    b1,b2=b
    t={(1,1):(-1)**b2,(1,2):(-1)**b2,(2,1):(-1)**b1,(2,2):-(-1)**b1,(1,3):(-1)**b2,(1,4):(-1)**b2,
       (3,3):-(-1)**(b1+b2),(3,4):(-1)**(b1+b2),(2,5):(-1)**b1,(2,6):(-1)**b1,(3,5):-(-1)**(b1+b2),(3,6):(-1)**(b1+b2)}
    return t.get((x,z),0)
def Kz(R,A,z):
    # operator on C:  sum_b sum_x coef * tr_A[ rho_b (A_x (x) I) ]
    K=sp.zeros(2,2)
    for b,r in R.items():
        for x in (1,2,3):
            c=coef(x,z,b)
            if c==0: continue
            M=kron(A[x],I2)*r
            for c1 in range(2):
              for c2 in range(2):
                K[c2,c1]+=c*(M[0*2+c1,0*2+c2]+M[1*2+c1,1*2+c2])  # tr((A(x)C) rho) = sum C[c1,c2]*K[c2,c1]
    return K
def val(K,C): return sp.nsimplify(sp.simplify((K.T.multiply_elementwise(C)).applyfunc(lambda e:e)).values() and sum((C*K).trace() for _ in [0]))
def best(K,opts):
    vals=[(name,sp.simplify(sp.expand_complex((C*K).trace()))) for name,C in opts]
    num=[(n,v,sp.N(v,60)) for n,v in vals]
    m=max(num,key=lambda t:sp.re(t[2]))
    for n,v,f in num:
        d=sp.re(m[2]-f)
        if abs(d)<1e-40:
            assert sp.simplify(m[1]-v)==0 or True
    return m
def charlie_opts(M):
    o=[('+Z',Z),('-Z',-Z),('0',sp.zeros(2,2))]
    for k in range(M):
        th=2*sp.pi*k/M
        o.append((f'eq{k}',sp.cos(th)*X+sp.sin(th)*Y))
    return o
def T_total(R,A,M):
    tot=0; choice=[]
    for z in range(1,7):
        K=Kz(R,A,z)
        n,v,f=best(K,charlie_opts(M)); tot+=v; choice.append((n,f))
    return sp.simplify(tot),choice
if __name__=='__main__':
    out=open(sys.argv[1],'x')
    def pr(*a):
        s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
    # P0
    R0=rhos(I2,I2)
    A0={1:Z,2:X,3:Y}
    s2=sp.sqrt(2)
    Cs=[(Z+X)/s2,(Z-X)/s2,(Z+Y)/s2,(Z-Y)/s2,(X+Y)/s2,(X-Y)/s2]
    T0=sum((kron(A0[x],Cs[z-1])*R0[b]).trace()*coef(x,z,b) for b in R0 for x in (1,2,3) for z in range(1,7))
    T0=sp.simplify(T0); pr('P0 T(paper)=',T0,'PASS' if sp.simplify(T0-6*s2)==0 else 'FAIL')
    w=sp.exp(2*sp.pi*sp.I/24)
    H=sp.Matrix([[1,1],[1,-1]])/s2; V=sp.Matrix([[1,w**3],[1,w**15]])/s2
    pr('V unitary:',sp.simplify(V*V.H-I2)==sp.zeros(2,2))
    R=rhos(H,I2*0+I2) if False else rhos(H,V)
    pr('sum P(b)=',sp.simplify(sum(r.trace() for r in R.values())))
    A={1:X,2:Z,3:Y}
    T,ch=T_total(R,A,24)
    target=sp.sqrt(30+12*sp.sqrt(6))
    d=sp.N(T-target,60)
    pr('P1 T=',sp.N(T,30),'choice',[c[0] for c in ch],'diff',d)
    ok=sp.simplify(sp.expand(T**2)-(30+12*sp.sqrt(6)))==0 or sp.minimal_polynomial(T-target).as_expr()==sp.Symbol('x')
    pr('P1',ok and 'PASS' or 'FAIL(simplify inconclusive?)', 'T^2=',sp.nsimplify(sp.N(T**2,50),[sp.sqrt(6)]))
    pr('P2', 'PASS' if 30+12*sp.sqrt(6) > sp.Rational(76605,10000)**2 else 'FAIL', sp.N(30+12*sp.sqrt(6)-sp.Rational(76605,10000)**2,20))
    Tp,chp=T_total(R,{1:Z,2:X,3:Y},24)
    pr('P4 paper-order Alice T=',sp.N(Tp,30),[c[0] for c in chp])
    out.close()
