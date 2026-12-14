"""G3 objection O1, Director Z6, 11 December 2026. Map cell: rule row, first face (count against square) via S4's test.

Question: does an S5 read (a class step, then the end-vertex read) on the cube-root carrier
separate the cube-root state from its real part rho_R = Re(rho_Q) = (3I - J)/6, which matches
every real symmetric effect (ACR13, as replayed in Z6-11's g6_scope)?

Exact arithmetic (sympy, omega = exp(2 pi i/3)).
Predicates (before the first run):
 Q1  rho_R == (3I - J)/6 and Tr(E rho_R) == Tr(E rho_Q) for the 6 basis real symmetric matrices E
     (E_ii, and E_ij + E_ji): the matching premise, reproduced.
 Q2  F3 = [omega^(ij)] satisfies F3* F3 = 3I (a class step, degree 3, cube-root gains).
 Q3  After F3 the end-vertex read of rho_Q is (1, 0, 0) up to order, and of rho_R is (1/2, 1/2, 0) up to order:
     the class's own instrument and read separate them.
 Q4  Control, forced: on the real state (1,1,1)/sqrt3 (which equals its real part) the two reads agree.
"""
import sys, sympy as sp
w=sp.exp(2*sp.pi*sp.I/3)
F=sp.Matrix(3,3,lambda i,j:w**(i*j))
psi=sp.Matrix([1,w,w**2])/sp.sqrt(3)
def rd(v): return v*v.H
rQ=sp.simplify(rd(psi)); rR=sp.simplify((rQ+rQ.conjugate())/2)
J=sp.ones(3,3); ok1=sp.simplify(rR-(3*sp.eye(3)-J)/6)==sp.zeros(3,3)
for i in range(3):
  for j in range(i,3):
    E=sp.zeros(3,3); E[i,j]=1; E[j,i]=1
    ok1=ok1 and sp.simplify((E*rR).trace()-(E*rQ).trace())==0
ok2=sp.simplify(F.H*F-3*sp.eye(3))==sp.zeros(3,3)
def read(r): U=F/sp.sqrt(3); s=U*r*U.H; return sorted([sp.nsimplify(sp.simplify(s[k,k])) for k in range(3)],reverse=True)
q,r=read(rQ),read(rR)
ok3= q==[1,0,0] and r==[sp.Rational(1,2),sp.Rational(1,2),0]
phi=sp.Matrix([1,1,1])/sp.sqrt(3); rq=rd(phi); rr=(rq+rq.conjugate())/2
ok4= read(rq)==read(rr)
f=open(sys.argv[1],'x')
f.write(f"read rho_Q={q}\nread rho_R={r}\n")
for n,o in (("Q1",ok1),("Q2",ok2),("Q3",ok3),("Q4",ok4)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
