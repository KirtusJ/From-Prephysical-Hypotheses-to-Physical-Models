"""Exact polynomial check of the twenty-component two-shell zero doublet."""
import sympy as s
a=s.symbols('a', real=True)
I=s.eye(2)
sx=s.Matrix([[0,1],[1,0]])
sy=s.Matrix([[0,-s.I],[s.I,0]])
roots=[(0,2),(-1,-1),(1,-1)]
def h(x,y):
    return (s.sqrt(3)*x*sx+y*sy)/2
def t(x,y):
    return I+(y*sx-s.sqrt(3)*x*sy)/2
def zero(m):
    assert m.applyfunc(s.simplify)==s.zeros(*m.shape)
central=(1-a*a)*I
blocks=[central]
res=s.zeros(2)
for j,(x,y) in enumerate(roots):
    b=-a*h(x,y)*t(x,y)
    blocks.append(b)
    res+=a*t(x,y)*b
    r=h(x,y)*b+a*t(x,y)*central
    for l,(dx,dy) in enumerate(roots):
        if j==l: continue
        kin=h(x-dx,y-dy)
        c=-a*kin*t(dx,dy)*b/3
        blocks.append(c)
        zero(kin*c+a*t(dx,dy)*b)
        r+=a*t(dx,dy)*c
    zero(r)
zero(res)
u=a*a
gram=sum((m.H*m for m in blocks),s.zeros(2))
current=sum((m.H*sx*m for m in blocks),s.zeros(2))
zero(gram-(1+4*u+13*u*u)*I)
zero(current-(1-5*u+7*u*u)*sx)
assert s.expand(28*(1-5*u+7*u*u)-(14*u-5)**2)==3
print("Two-shell zero modes, normalization, projected velocity and positive numerator verified.")
