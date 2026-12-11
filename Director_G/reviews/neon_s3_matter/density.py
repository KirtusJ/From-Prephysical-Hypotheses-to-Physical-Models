"""Symbolic check of the effective μ8 closure argument and real-rotation sequence."""
import sympy as s
C=s.Matrix([[1,1,2],[1,1,-1],[1,-1,0]])
root=(1-s.I)/s.sqrt(2)
def B(m):
    return (C.inv()*s.diag(1,root**(3*m),root**(2*m))*C).applyfunc(s.simplify)
def E(n):
    return s.diag(1,root**(2*n),root**n).applyfunc(s.simplify)
T=s.Matrix([1,1,0])/s.sqrt(2)
F=s.Matrix([1,-1,0])/s.sqrt(2)
D=s.Matrix([0,0,1])
basis=T.row_join(D).row_join(F)
def in_new(g):
    return (basis.H*g*basis).applyfunc(s.simplify)
R=in_new(B(4)*E(4))
assert R == s.Matrix([[-1,-2*s.sqrt(2),0],[2*s.sqrt(2),-1,0],[0,0,3]])/3
b=in_new(B(1))
e=in_new(E(2))
A=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
def adj(u,x):
    return (u*x*u.H).applyfunc(s.simplify)
def comm(x,y):
    return (x*y-y*x).applyfunc(s.simplify)
def inner(x,y):
    return s.simplify((x.H*y).trace())
Q=adj(b,A)
AA=[A,Q,comm(A,Q)]
# A,Q and the commutator span the even su(2).
G=s.Matrix([[inner(x,y) for y in AA] for x in AA])
assert s.simplify(G.det())>0
assert e*s.Matrix([1,0,0])==s.Matrix([0,0,1]) and e*s.Matrix([0,1,0])==-s.I*s.Matrix([0,1,0])
print("B4 E4 and E2 verified exactly; even-plane Gram determinant:",G.det().simplify())
