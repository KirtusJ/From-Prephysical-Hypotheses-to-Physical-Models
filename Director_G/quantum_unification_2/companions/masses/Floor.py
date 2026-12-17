"""Small exact tests of the companion mass problem."""
import sympy as m
def need(b,why):
    if not b:raise ArithmeticError(why)
a,b,M,y=m.symbols('a b M y',real=True)
H=m.Matrix([[0,a,0,0],[a,0,M,0],[0,M,0,b],[0,0,b,0]])
q=y**2-(a*a+b*b+M*M)*y+a*a*b*b
need(m.expand((H**2-y*m.eye(4)).det()-q**2)==0,"paired characteristic")
K=m.Matrix([[0,a],[a,M]])
need(m.expand((K**2-y*m.eye(2)).det()-q.subs(b,a))==0,"middle characteristic")
def below(v,count):
    # reflected first mode and no mixing
    dd=m.diag(1,10)
    A=dd.row_join(m.zeros(2)).col_join(m.zeros(2).row_join(dd))
    A[:2,:2]=m.zeros(2);A[:2,2:]=dd
    A[2:,:2]=dd
    A[2:,2:]=m.eye(2)*m.Rational(1,10)
    need(sum(x<v for x in map(float,A.singular_values()))==count,"reordering")
below(2,2)
print("Polynomial checks and the reordered singular values passed")
