"""Exact premise-removal control for the conservative real-network bound.

This is a finite matrix control, not a proof of the universal norm estimates.
A single shared real quantum source realizes the ideal score. It violates the
real-separable unconditional AC premise, demonstrating why that premise matters.
"""
from pathlib import Path
import hashlib
import itertools
import json
import sympy as s

HERE = Path(__file__).resolve().parent
I = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Z = s.diag(1, -1)
J = s.Matrix([[0, -1], [1, 0]])
r2 = s.sqrt(2)
kron = s.kronecker_product
checks = []

def eq(a,b):
    if isinstance(a,s.MatrixBase):
        return all(s.simplify(v)==0 for v in a-b)
    return s.simplify(a-b)==0

def check(name,value):
    checks.append({'name':name,'pass':bool(value)})
    if not value: raise ValueError(name)

omega = (s.eye(4)-kron(J,J))/4
check('shared real flag is positive and normalized',
      eq(omega,omega.T) and eq(s.trace(omega),1)
      and all(v>=0 for v in omega.eigenvals()))
check('shared flag correlation is minus one',eq(s.trace(omega*kron(J,J)),-1))
check('local real symmetric product reads cannot see the flag correlation',
      all(eq(s.trace((omega-s.eye(4)/4)*kron(a,c)),0)
          for a,c in itertools.product((I,X,Z),repeat=2)))

# Input order Ad,Cd,Af,Cf; permute to Alice=(Ad,Af), Charlie=(Cd,Cf).
P = s.zeros(16)
for ad,cd,af,cf in itertools.product((0,1),repeat=4):
    P[8*ad+4*af+2*cd+cf,8*ad+4*cd+2*af+cf]=1
e0,e1=I[:,0],I[:,1]
bells=[(kron(e0,e0)+kron(e1,e1))/r2,
       (kron(e0,e1)+kron(e1,e0))/r2,
       (kron(e0,e0)-kron(e1,e1))/r2,
       (kron(e0,e1)-kron(e1,e0))/r2]
rho=[P*kron(b*b.T,omega)*P.T for b in bells]
axes=[kron(Z,I),kron(X,I),kron(J,J)]
check('all three real local axes are symmetric reflections',
      all(eq(a,a.T) and eq(a*a,s.eye(4)) for a in axes))
check('all three pairs exactly anticommute',
      all(eq(axes[i]*axes[j]+axes[j]*axes[i],s.zeros(4))
          for i,j in itertools.combinations(range(3),2)))
C=[(axes[0]+axes[1])/r2,(axes[0]-axes[1])/r2,
   (axes[0]+axes[2])/r2,(axes[0]-axes[2])/r2,
   (axes[1]+axes[2])/r2,(axes[1]-axes[2])/r2]
check('all six real analyzers are symmetric reflections',
      all(eq(c,c.T) and eq(c*c,s.eye(4)) for c in C))
Tbs=[]
for state,(b1,b2) in zip(rho,itertools.product((0,1),repeat=2)):
    signs=[(-1)**b2,(-1)**b1,-(-1)**(b1+b2)]
    B=s.zeros(16)
    for i,j,cp,cm in [(0,1,0,1),(0,2,2,3),(1,2,4,5)]:
        B+=signs[i]*kron(axes[i],C[cp]+C[cm])+signs[j]*kron(axes[j],C[cp]-C[cm])
    Tbs.append(s.simplify(s.trace(state*B)/4))
    # Exact pair SOS identity; finite control only, universal expansion in proof.
    sos=s.zeros(16)
    for i,j,cp,cm in [(0,1,0,1),(0,2,2,3),(1,2,4,5)]:
        R=kron(signs[i]*axes[i],s.eye(4))-kron(s.eye(4),(C[cp]+C[cm])/r2)
        Q=kron(signs[j]*axes[j],s.eye(4))-kron(s.eye(4),(C[cp]-C[cm])/r2)
        sos+=R*R+Q*Q
    check(f'pair SOS identity at Bob label {b1}{b2}',eq(sos,r2*(6*r2*s.eye(16)-B)))
check('shared quantum source attains all four ideal unnormalized branch scores',
      all(eq(v,3*r2/2) for v in Tbs))
check('shared quantum source attains the ideal total score',eq(sum(Tbs),6*r2))
KA=(axes[0]*axes[1]*axes[2]-axes[2]*axes[1]*axes[0])/2
KC=KA
tau=sum(rho,s.zeros(16))/4
check('antisymmetric local triple products are nonzero',eq(KA.T,-KA) and not eq(KA,s.zeros(4)))
check('real separability zero-average premise fails in the adverse source',
      eq(s.trace(tau*kron(KA,KC)),-1))
check('product of actual local marginals gives zero instead',
      eq(s.trace((s.eye(16)/16)*kron(KA,KC)),0))
den=476+387*r2
check('constant simplification is exact',eq(r2*(17+7*r2)**2,den))
check('rational gap is conservative',s.Rational(3,2)**2>2 and 476+387*s.Rational(3,2)<1100)

# Clock bijectivity is also essential: two scalar unitary blocks mapped to
# the same output clock yield a nonunitary global matrix.
badclock=s.Matrix([[1,1],[0,0]])
check('noninjective clock map invalidates column orthogonality',badclock.T*badclock!=s.eye(2))

result={'status':'PASS','predicate_count':len(checks),'checks':checks,
        'T':str(s.simplify(sum(Tbs))),'unconditional_antisymmetric_product_expectation':'-1',
        'conservative_real_E1_bound':str(6*r2-1/den),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Exact finite premise-removal controls; does not replace the universal inequality proof.'}
(HERE/'real_flag_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
