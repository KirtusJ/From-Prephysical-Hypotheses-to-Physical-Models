"""Exact algebraic certificates used in the uniform three-axis echo bound."""

from sympy import Matrix, Rational as Q, diff, factor, simplify, sqrt, symbols


# p,q are initial and middle populations of the designated state. On the
# chamber p>=q>=1/2, the maximizing joint mass is q (align majorities).
p,q=symbols("p q",positive=True)
max_gain=(q-p*q)**2/(p*(1-p)*q*(1-q))
assert simplify(max_gain - q*(1-p)/(p*(1-q))) == 0

# u<=v<=t=u+v are sorted absolute projections along 0,60,120 degrees.
u,v=symbols("u v",nonnegative=True)
t=u+v
transverse_squared=Q(4,3)*(u*u+u*v+v*v)
assert simplify(t*t-u*v-Q(3,4)*transverse_squared)==0
# tanh[atanh(t)-atanh(u)-atanh(v)].
d_tanh=(t-(u+v)/(1+u*v))/(1-t*(u+v)/(1+u*v))
assert simplify(d_tanh-t*u*v/(1-Q(3,4)*transverse_squared))==0

# At fixed R, v decreases with s=u/v while t increases on 0<=s<=1.
s=symbols("s",nonnegative=True)
v_scaled=1/sqrt(1+s+s*s)
t_scaled=(1+s)*v_scaled
assert simplify(2*(1+s+s*s)**Q(3,2)*diff(v_scaled,s))==-1-2*s
assert simplify(2*(1+s+s*s)**Q(3,2)*diff(t_scaled,s))==1-s

# At a=v, minimize tanh[S]^2 over x=s+s^2 in [0,2].
x=symbols("x",nonnegative=True)
assert factor(7*(7+4*x)-(7+x)**2-x*(14-x))==0
a_star=sqrt(Q(3,7))
c_star=simplify((1-a_star)/(1+a_star))
assert simplify(c_star-(5-sqrt(21))/2)==0

# Pure equality state has azimuth pi/6 and z=a_star; two of its three
# midpoint populations equal the initial one, and one is balanced.
r=Matrix([sqrt(Q(3,7)),sqrt(Q(1,7)),sqrt(Q(3,7))])
n=(Matrix([1,0,0]),Matrix([Q(1,2),sqrt(3)/2,0]),Matrix([-Q(1,2),sqrt(3)/2,0]))
assert r.dot(r)==1
assert [simplify(abs(axis.dot(r))) for axis in n]==[a_star,a_star,0]
print("Worst possible retained absolute bias:",c_star,"=",float(c_star))
print("Equality, sorted absolute midpoint axes:", 0, a_star, a_star)
