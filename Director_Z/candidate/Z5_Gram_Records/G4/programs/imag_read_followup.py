"""Follow-up to imag_read.py (run1: Q1 and Q2 FAILED, kept). Diagnosis: sympy.simplify left
1 - (-1)**(1/3) + exp(2 i pi/3) unreduced; the zero is a checker failure. This follow-up decides
the same two sentences with expand_complex (cos/sin of rational multiples of pi, exact).
 Q1a  expand_complex(rho_R - (3I - J)/6) is the zero matrix, and for the 6 real symmetric basis
      effects E, expand_complex(Tr E rho_R - Tr E rho_Q) == 0.
 Q2a  expand_complex(F3* F3 - 3I) is the zero matrix.
 Q5   Control, forced to fail: expand_complex(F3* F3 - 2I) is NOT the zero matrix.
"""
import sys, sympy as sp
ec=lambda M: M.applyfunc(lambda e: sp.nsimplify(sp.expand_complex(e)))
w=sp.exp(2*sp.pi*sp.I/3); F=sp.Matrix(3,3,lambda i,j:w**(i*j))
psi=sp.Matrix([1,w,w**2])/sp.sqrt(3); rQ=psi*psi.H; rR=(rQ+rQ.conjugate())/2
Z=sp.zeros(3,3)
ok1=ec(rR-(3*sp.eye(3)-sp.ones(3,3))/6)==Z
for i in range(3):
  for j in range(i,3):
    E=sp.zeros(3,3); E[i,j]=1; E[j,i]=1
    ok1=ok1 and sp.nsimplify(sp.expand_complex((E*rR).trace()-(E*rQ).trace()))==0
ok2=ec(F.H*F-3*sp.eye(3))==Z
ok5=ec(F.H*F-2*sp.eye(3))!=Z
f=open(sys.argv[1],'x')
for n,o in (("Q1a",ok1),("Q2a",ok2),("Q5",ok5)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
