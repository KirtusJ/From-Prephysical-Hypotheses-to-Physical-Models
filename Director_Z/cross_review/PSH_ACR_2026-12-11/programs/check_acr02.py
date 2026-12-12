"""Independent recomputation of the displayed mathematics of
"Electromagnetic stress test of the prephysical speculations" (PSH-EM-ACR-2026-12-10-02).
Written by Director Z6 from the report's text alone; the report's scripts were not supplied.
All arithmetic exact (sympy rationals/symbols). Predicates fixed before the first run:

S1    chi = K^-1 from F=(1/2)x^T K x - h^T x for symbolic symmetric 2x2 K (stationary point, derivative wrt h).
R1a   Lorentz chi(w)=1/(k-m w^2-i eta w) (k=1, nq^2/eps0=1): chi(0)=1 for A,B,C; chi(1)=2i, (-12+2i)/37, i/2; chi_A(2)=-3/10+i/10.
R1b   energy balance d/dt[n(m xdot^2+k x^2)/2] = E*dP/dt - n eta xdot^2 given m xddot+eta xdot+k x=qE, P=nqx (symbolic).
      NOTE the report prints "E P - n eta xdot^2"; predicate R1c tests the literal printed form.
R1c   the literal printed form (E*P, no time derivative) is NOT an identity (expected: not identical).
R1d   undamped natural frequencies sqrt(k/m): A=1, B=1/2.
R2    K=[[2,-1,0],[-1,2,-1],[0,-1,2]]: leading minors 2,3,4; inverse as printed; K13=0, chi13=1/4.
R3a   chi(h)=diag(1,1+h1): symmetric, positive definite iff h1>-1; d1 chi22=1, d2 chi21=0.
R3b   loop integral of dP2=chi21 dh1+chi22 dh2 around the counterclockwise unit square = 1.
R3c   Hessian control: chi=Hess of (h1^2+h2^2)/2+h1 h2^2/2 passes mixed-derivative test (and is it positive definite? report the domain).
R4a   int exp(i w t) exp(-|t|)/2 dt = 1/(1+w^2); poles at +-i.
R4b   int_0^inf exp(i w t) exp(-t) sin t dt = 1/(2-w^2-2iw); poles at +-1-i (both in lower half plane).
R5a   truncated oscillator matrices (dimension 12): <n|X^2|n> = n+1/2 for n=0,1; energies 1/2, 3/2.
R5b   i<n|[X(t),X]|n> with X(t)=X cos t+P sin t equals sin t for n=0..10 in the truncation, and FAILS at the top state n=11 (cutoff defect, as the report says).
R6    chi_A=1/(2-w^2), chi_B=3/(4-w^2): both 1 at w=1; d(w(1+chi))/dw = 4 and 8/3.
F1a   det(k k^T-|k|^2 I+w^2 eps), eps=diag(4,9,9), equals w^2 (9w^2-|k|^2)(36w^2-4kx^2-9ky^2-9kz^2) exactly.
F1b   k=(0,0,k): E=(0,1,0) solves with w=k/3; E=(1,0,0) with w=k/2; swapped pairings fail; D.k=0 for both.
F1c   controls: eps=I gives w^2 (w^2-|k|^2)^2; eps=diag(4,1,1) with k along x: both transverse branches w^2=k^2 (coincide); k along z: speeds 1 and 1/2 (split).
F2    chi^{abcd}=sqrt(-det g)(g^{ac}g^{bd}-g^{ad}g^{bc}): equal for g and Omega^2 g, all 256 components, for g=eta AND for a non-diagonal Lorentzian rational metric; volume element scales by Omega^4.
F3    Hodge star on 2-forms (6x6): squares to -I for eta=diag(-1,1,1,1), +I for the Euclidean metric.
F3b   a real symmetric 6x6 matrix cannot square to -I: for symbolic symmetric 2x2 block, trace(M^2)>=0 (sum of squares).
M1    E=(0,cos(x-t),0), B=(0,0,cos(x-t)): 8 Maxwell residuals 0; Poynting along +x; period energy pi; reversing B violates Faraday.
M2    phi=sin x gives rho=sin x (eps0=1); E=(1,0,0) has divergence 0, circulation 2 pi over x in [0,2pi]; potential -x changes by -2pi.
M2b   compact exclusion: on the 2-torus, for phi a trigonometric polynomial with symbolic coefficients and constant positive-definite eps, int grad phi . eps grad phi = -int phi div(eps grad phi) (integration by parts identity).
M3    Udot = V I - R I^2 from L Idot+R I+q/C=V, qdot=I, U=q^2/(2C)+L I^2/2.
C1a   T=uI-EE^T-BB^T: trace = u; ||T-(u/3)I||_F^2 = (2/3)u^2+(E^2-B^2)^2/2+2(E.B)^2 identically (6 symbols).
C1b   det(EE^T+BB^T)=0 identically (rank <= 2).
C2    average of T over three unit fields along axes (E only) is (u/3)I with p=u/3; coherent sum E=(1,1,1) has off-diagonal stress.
C3    continuity d rho/da = -3(rho+p)/a with p=rho/3 gives rho ~ a^-4; rho+3p=2 rho.
C4    periodic 4-node graph Laplacian: L phi = rho solvable only if sum(rho)=0 (rank 3, left null vector ones).
C5    int_R^inf (eps0/2)(Q/(4 pi eps0 r^2))^2 4 pi r^2 dr = Q^2/(8 pi eps0 R); diverges as R->0.
C6    rho=K+G+V, p=K-G/3-V: rho+3p=4K-2V.
"""
import sys, os, json, itertools, sympy as sp
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
R={}
def rec(k,ok,val=None): R[k]={"result":"PASS" if ok else "FAIL","value":str(val)}
I=sp.I
# S1
k11,k12,k22,h1,h2,x1,x2=sp.symbols('k11 k12 k22 h1 h2 x1 x2')
K=sp.Matrix([[k11,k12],[k12,k22]]); xv=sp.Matrix([x1,x2]); hv=sp.Matrix([h1,h2])
F=(xv.T*K*xv)[0]/2-(hv.T*xv)[0]
sol=sp.solve([sp.diff(F,x1),sp.diff(F,x2)],[x1,x2])
chi=sp.Matrix([[sp.diff(sol[a],b) for b in (h1,h2)] for a in (x1,x2)])
rec("S1",sp.simplify(chi-K.inv())==sp.zeros(2))
# R1
w=sp.symbols('w'); ch=lambda m,eta,ww: 1/(1-m*ww**2-I*eta*ww)
A=(1,sp.Rational(1,2)); B=(4,sp.Rational(1,2)); C=(1,2)
vals=[sp.nsimplify(sp.simplify(ch(*p,1))) for p in (A,B,C)]
rec("R1a",all(ch(*p,0)==1 for p in (A,B,C)) and sp.simplify(vals[0]-2*I)==0 and sp.simplify(vals[1]-(-12+2*I)/37)==0 and sp.simplify(vals[2]-I/2)==0 and sp.simplify(ch(*A,2)-(-sp.Rational(3,10)+I/10))==0,vals)
t=sp.symbols('t'); m,eta,k,q,n=sp.symbols('m eta k q n',positive=True); X=sp.Function('x')(t); E=sp.Function('E')(t)
xdd=(q*E-eta*X.diff(t)-k*X)/m
lhs=sp.diff(n*(m*X.diff(t)**2+k*X**2)/2,t).subs(X.diff(t,2),xdd)
P=n*q*X
rec("R1b",sp.simplify(lhs-(E*P.diff(t)-n*eta*X.diff(t)**2))==0)
rec("R1c",sp.simplify(lhs-(E*P-n*eta*X.diff(t)**2))!=0,"literal 'E P' is not the identity; difference = %s"%sp.simplify(lhs-(E*P-n*eta*X.diff(t)**2)))
rec("R1d",sp.sqrt(sp.Rational(1,1))==1 and sp.sqrt(sp.Rational(1,4))==sp.Rational(1,2))
# R2
K3=sp.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
rec("R2",[K3[:i,:i].det() for i in (1,2,3)]==[2,3,4] and K3.inv()==sp.Matrix([[3,2,1],[2,4,2],[1,2,3]])/4,K3.inv())
# R3
chiH=sp.Matrix([[1,0],[0,1+h1]])
rec("R3a",chiH==chiH.T and sp.diff(chiH[1,1],h1)==1 and sp.diff(chiH[1,0],h2)==0 and chiH.det()==1+h1)
loop=0+sp.integrate(chiH[1,1].subs(h1,1),(h2,0,1))+0+sp.integrate(chiH[1,1].subs(h1,0),(h2,1,0))
rec("R3b",loop==1,loop)
G=(h1**2+h2**2)/2+h1*h2**2/2; Hs=sp.hessian(G,(h1,h2))
P2=sp.diff(G,h2)
rec("R3c",sp.diff(Hs[1,1],h1)==sp.diff(Hs[1,0],h2),"Hessian=%s det=%s (positive definite only where 1+h1>h2^2)"%(Hs.tolist(),sp.expand(Hs.det())))
# R4
wr=sp.symbols('wr',real=True); tt=sp.symbols('tt',real=True)
ft=sp.integrate(sp.exp(I*wr*tt)*sp.exp(-tt)/2,(tt,0,sp.oo),conds='none')+sp.integrate(sp.exp(I*wr*tt)*sp.exp(tt)/2,(tt,-sp.oo,0),conds='none')
rec("R4a",sp.simplify(ft-1/(1+wr**2))==0 and set(sp.solve(1+w**2,w))=={I,-I},sp.simplify(ft))
fc=sp.integrate(sp.exp(I*wr*tt)*sp.exp(-tt)*sp.sin(tt),(tt,0,sp.oo),conds='none')
rec("R4b",sp.simplify(fc-1/(2-wr**2-2*I*wr))==0 and set(sp.solve(2-w**2-2*I*w,w))=={1-I,-1-I},(sp.simplify(fc),sp.solve(2-w**2-2*I*w,w)))
# R5
N=12
a=sp.zeros(N,N)
for i in range(N-1): a[i,i+1]=sp.sqrt(i+1)
Xm=(a+a.T)/sp.sqrt(2); Pm=(a-a.T)/(I*sp.sqrt(2)); Hm=(Pm*Pm+Xm*Xm)/2
X2=Xm*Xm
rec("R5a",X2[0,0]==sp.Rational(1,2) and X2[1,1]==sp.Rational(3,2) and Hm[0,0]==sp.Rational(1,2) and Hm[1,1]==sp.Rational(3,2))
comm=Pm*Xm-Xm*Pm  # [P,X] should be -i
d=[sp.simplify(I*comm[i,i]) for i in range(N)]   # i<[X(t),X]> = sin t * i<[P,X]>
rec("R5b",all(v==1 for v in d[:N-1]) and d[N-1]!=1,"i<n|[P,X]|n> for n=0..11: %s"%d)
# R6
cA=1/(2-w**2); cB=3/(4-w**2)
rec("R6",cA.subs(w,1)==1 and cB.subs(w,1)==1 and sp.diff(w*(1+cA),w).subs(w,1)==4 and sp.diff(w*(1+cB),w).subs(w,1)==sp.Rational(8,3))
# F1
kx,ky,kz=sp.symbols('kx ky kz',real=True); kv=sp.Matrix([kx,ky,kz]); k2=kx**2+ky**2+kz**2
def Mw(eps): return kv*kv.T-k2*sp.eye(3)+w**2*eps
d1=sp.factor(Mw(sp.diag(4,9,9)).det())
rec("F1a",sp.expand(d1-w**2*(9*w**2-k2)*(36*w**2-4*kx**2-9*ky**2-9*kz**2))==0,d1)
Mz=Mw(sp.diag(4,9,9)).subs({kx:0,ky:0})
ey=sp.Matrix([0,1,0]); ex=sp.Matrix([1,0,0])
okb=(Mz.subs(w,kz/3)*ey==sp.zeros(3,1)) and (Mz.subs(w,kz/2)*ex==sp.zeros(3,1)) and (Mz.subs(w,kz/2)*ey!=sp.zeros(3,1)) and (Mz.subs(w,kz/3)*ex!=sp.zeros(3,1))
rec("F1b",okb and (sp.diag(4,9,9)*ey).dot(sp.Matrix([0,0,1]))==0 and (sp.diag(4,9,9)*ex).dot(sp.Matrix([0,0,1]))==0)
dI=sp.factor(Mw(sp.eye(3)).det()); dU=Mw(sp.diag(4,1,1))
rec("F1c",sp.expand(dI-w**2*(w**2-k2)**2)==0 and sp.factor(dU.subs({ky:0,kz:0}).det())==sp.factor(4*w**2*(w**2-kx**2)**2) and sp.expand(sp.factor(dU.subs({kx:0,ky:0}).det())-4*w**2*(w**2-kz**2)*(4*w**2-kz**2)/4*1)==0,(dI,sp.factor(dU.subs({ky:0,kz:0}).det()),sp.factor(dU.subs({kx:0,ky:0}).det())))
# F2
Om=sp.symbols('Omega',positive=True)
def chiT(g):
    gi=g.inv(); s=sp.sqrt(-g.det())
    return {(a_,b_,c_,d_): sp.simplify(s*(gi[a_,c_]*gi[b_,d_]-gi[a_,d_]*gi[b_,c_])) for a_,b_,c_,d_ in itertools.product(range(4),repeat=4)}
eta_=sp.diag(-1,1,1,1)
g2=sp.Matrix([[-2,1,0,0],[1,3,1,0],[0,1,2,sp.Rational(1,2)],[0,0,sp.Rational(1,2),1]])
sig=sorted(sp.re(sp.N(e)) for e in g2.eigenvals())  # run 1 crashed here: rounding left a 1e-28 imaginary part
ok=True; cnt=0
for g in (eta_,g2):
    c1=chiT(g); c2=chiT(Om**2*g)
    for key in c1:
        cnt+=1
        if sp.simplify(c1[key]-c2[key])!=0: ok=False
rec("F2",ok and sp.simplify(sp.sqrt(-(Om**2*eta_).det())-Om**4)==0 and sig[0]<0 and all(s>0 for s in sig[1:]),"%d components compared; signature of second metric %s"%(cnt,[str(sp.N(s,4)) for s in sig]))
# F3
pairs=[(0,1),(0,2),(0,3),(2,3),(3,1),(1,2)]
def hodge(g):
    gi=g.inv(); s=sp.sqrt(sp.Abs(g.det())); H=sp.zeros(6,6)
    for i,(a_,b_) in enumerate(pairs):       # (*F)_{ab} = (1/2) sqrt|g| eps_{abcd} F^{cd}
        for j,(c_,d_) in enumerate(pairs):
            # F = dx^c ^ dx^d basis: F_{cd}=1, F_{dc}=-1 ; raise indices
            val=0
            for e,f in itertools.permutations(range(4),2):
                Fup=gi[e,c_]*gi[f,d_]-gi[e,d_]*gi[f,c_]
                val+=sp.Rational(1,2)*s*sp.LeviCivita(a_,b_,e,f)*Fup
            H[i,j]=val
    return H
HL=hodge(eta_); HE=hodge(sp.eye(4))
rec("F3",HL*HL==-sp.eye(6) and HE*HE==sp.eye(6))
s11,s12,s22=sp.symbols('s11 s12 s22',real=True); Ms=sp.Matrix([[s11,s12],[s12,s22]])
rec("F3b",sp.expand((Ms*Ms).trace()-(s11**2+2*s12**2+s22**2))==0,"trace(M^2) is a sum of squares, so M^2=-lambda^2 I is impossible for real symmetric M")
# M1
x,y,z=sp.symbols('x y z',real=True)
def maxwell(E_,B_):
    Xc=[x,y,z]
    curl=lambda Fv: sp.Matrix([sp.diff(Fv[2],y)-sp.diff(Fv[1],z),sp.diff(Fv[0],z)-sp.diff(Fv[2],x),sp.diff(Fv[1],x)-sp.diff(Fv[0],y)])
    div=lambda Fv: sum(sp.diff(Fv[i],Xc[i]) for i in range(3))
    return [sp.simplify(r) for r in [div(E_),div(B_)]+list(curl(E_)+sp.diff(B_,t))+list(curl(B_)-sp.diff(E_,t))]
c=sp.cos(x-t); Ev=sp.Matrix([0,c,0]); Bv=sp.Matrix([0,0,c]); u=(Ev.dot(Ev)+Bv.dot(Bv))/2; S=Ev.cross(Bv)
rec("M1",all(r==0 for r in maxwell(Ev,Bv)) and S[0]==c**2 and sp.integrate(u.subs(t,0),(x,0,2*sp.pi))==sp.pi and sp.simplify(sp.diff(u,t)+sp.diff(S[0],x))==0 and any(r!=0 for r in maxwell(Ev,-Bv)))
# M2
rec("M2",-sp.diff(sp.sin(x),x,2)==sp.sin(x) and sp.integrate(1,(x,0,2*sp.pi))==2*sp.pi and (-x).subs(x,2*sp.pi)-(-x).subs(x,0)==-2*sp.pi)
cs=sp.symbols('c0:8',real=True); e11,e12,e22=sp.symbols('e11 e12 e22',real=True)
phi=cs[0]*sp.sin(x)+cs[1]*sp.cos(x)+cs[2]*sp.sin(y)+cs[3]*sp.cos(2*y)+cs[4]*sp.sin(x+y)+cs[5]*sp.cos(x-2*y)+cs[6]*sp.sin(3*x+y)+cs[7]
eps=sp.Matrix([[e11,e12],[e12,e22]]); gr=sp.Matrix([sp.diff(phi,x),sp.diff(phi,y)]); Dv=-eps*gr
i1=sp.integrate(sp.integrate(sp.expand((gr.T*eps*gr)[0]),(x,0,2*sp.pi)),(y,0,2*sp.pi))
i2=sp.integrate(sp.integrate(sp.expand(phi*(sp.diff(Dv[0],x)+sp.diff(Dv[1],y))),(x,0,2*sp.pi)),(y,0,2*sp.pi))
rec("M2b",sp.simplify(i1-i2)==0,"int grad.eps.grad = int phi div D (so div D=0 forces the quadratic form to vanish)")
# M3
Lc,Rc,Cc=sp.symbols('L R C',positive=True); qf=sp.Function('q')(t); Vf=sp.Function('V')(t); If=qf.diff(t)
U=qf**2/(2*Cc)+Lc*If**2/2
Ud=sp.diff(U,t).subs(qf.diff(t,2),(Vf-Rc*If-qf/Cc)/Lc)
rec("M3",sp.simplify(Ud-(Vf*If-Rc*If**2))==0)
# C1
Es=sp.Matrix(sp.symbols('E1:4',real=True)); Bs=sp.Matrix(sp.symbols('B1:4',real=True))
uu=(Es.dot(Es)+Bs.dot(Bs))/2; T=uu*sp.eye(3)-Es*Es.T-Bs*Bs.T; Dm=T-uu/3*sp.eye(3)
fro=sum(Dm[i,j]**2 for i in range(3) for j in range(3))
rec("C1a",sp.expand(T.trace()-uu)==0 and sp.expand(fro-(sp.Rational(2,3)*uu**2+(Es.dot(Es)-Bs.dot(Bs))**2/2+2*Es.dot(Bs)**2))==0)
rec("C1b",sp.expand((Es*Es.T+Bs*Bs.T).det())==0)
Ts=[sp.Rational(1,2)*sp.eye(3)-sp.Matrix(v)*sp.Matrix(v).T for v in ([1,0,0],[0,1,0],[0,0,1])]
avg=(Ts[0]+Ts[1]+Ts[2])/3; e3=sp.Matrix([1,1,1]); Tco=sp.Rational(3,2)*sp.eye(3)-e3*e3.T
rec("C2",avg==sp.Rational(1,6)*sp.eye(3) and Tco[0,1]!=0,"average = (u/3) I with u=1/2: %s ; coherent off-diagonal %s, coherent energy 3/2 vs mean 1/2"%(avg.tolist(),Tco[0,1]))
# C3
av=sp.symbols('a',positive=True); rho=sp.Function('rho')
solr=sp.dsolve(sp.Eq(rho(av).diff(av),-3*(rho(av)+rho(av)/3)/av),rho(av))
rec("C3",sp.simplify(solr.rhs*av**4).free_symbols=={sp.Symbol('C1')},solr)
# C4
Lg=sp.Matrix([[2,-1,0,-1],[-1,2,-1,0],[0,-1,2,-1],[-1,0,-1,2]])
rec("C4",Lg.rank()==3 and sp.ones(1,4)*Lg==sp.zeros(1,4))
# C5
Q,e0,Rr,r=sp.symbols('Q epsilon0 R r',positive=True)
Ush=sp.integrate(e0/2*(Q/(4*sp.pi*e0*r**2))**2*4*sp.pi*r**2,(r,Rr,sp.oo))
rec("C5",sp.simplify(Ush-Q**2/(8*sp.pi*e0*Rr))==0 and sp.limit(Ush,Rr,0,'+')==sp.oo,Ush)
# C6
Kk,Gg,Vv=sp.symbols('K G V')
rec("C6",sp.expand((Kk+Gg+Vv)+3*(Kk-Gg/3-Vv)-(4*Kk-2*Vv))==0)
json.dump(R,open(out,"x"),indent=1,sort_keys=True)
fails=[k_ for k_,v in R.items() if v["result"]!="PASS"]
print(len(R),"predicates;",len(R)-len(fails),"PASS;",len(fails),"FAIL",fails)
for k_ in sorted(R): print(k_,R[k_])
