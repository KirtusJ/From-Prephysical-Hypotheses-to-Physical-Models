"""Exact connected family in an unbounded uniform stability class."""
from pathlib import Path
import sympy as s,json
x,F,z=s.symbols('x F z',positive=True)
# 0 < x <= 1/2. epsilon=x^6 and excited energy b=x^2.
H=s.diag(0,1,x**2,1)
Q=s.Matrix([[0,1,0,0],[1,0,x**4,0],[0,x**4,0,x],[0,0,x,0]])
g=s.eye(4)[:,0]
R=s.diag(0,1,x**-2,1)
def equal(lhs,rhs):
    if s.factor(lhs-rhs)!=0:raise ArithmeticError((lhs,rhs))
cyclic=s.Matrix.hstack(*(Q**i*g for i in range(4))).det()
equal(cyclic,x**9)
for j in [1,2,3]:
    equal((Q*g).dot(R**j*Q*g),1)
equal((z*s.eye(3)-Q[1:,1:]).det(),z*(z**2-x**8-x**2))
v=[g];E=[0]
for k in range(1,7):
    E.append(s.factor(-g.dot(Q*v[-1])))
    v.append(R*(Q*v[-1]+sum((E[j]*v[k-j] for j in range(1,k)),s.zeros(4,1))))
equal(E[2],-1)
equal(E[4],1-x**6)
branch=sum(E[k]*F**k for k in range(1,7))
P=s.Poly((z*s.eye(4)-H+F*Q).det(method='berkowitz').subs(z,branch),F)
for j in range(7):equal(P.nth(j),0)
K=s.factor(-s.Rational(5,2)*E[6]/E[4]**2)
K=s.cancel(K)
equal(s.limit(K,x,0,dir='+'),5)
eps=x**6
kap=x**-2
rho=(x**8+x**2)/x**4
equal(rho,(1+eps)*kap)
# Worst-case algebra. Both kappa and rho bounded by 2/x^2 at each x.
M=2/x**2
envelope=s.expand(eps*(1+2*M)+2*eps*M+2*eps*M+2*s.sqrt(eps*M*M))
equal(envelope,x**6+12*x**4+4*x)
# Envelope/x increases on positive x by inspection of its polynomial.
equal((envelope/x).subs(x,s.Rational(1,2)),s.Rational(177,32))
report=dict(cyclic_det=str(cyclic),epsilon=str(eps),kappa=str(kap),rho=str(s.factor(rho)),coefficients=list(map(str,E)),K=str(K),series=str(K.series(x,0,10)),worst_case_numerator=str(envelope))
Path('uniform.json').write_text(json.dumps(report,indent=2))
print(report)
