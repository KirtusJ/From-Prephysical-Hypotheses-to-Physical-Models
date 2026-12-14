"""Exact rational diagnostics for one-sided inference in 03.
Enumerate two angles by their half-angle tangents. Test overlaps using the
two-dimensional Gram entries, without evaluating inverse trigonometry.
"""
from fractions import Fraction as F
def need(ok,title):
    if not ok:raise ArithmeticError(title)
T=[F(i,12) for i in range(13)]
def ray(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
rays={t:ray(t) for t in T}
n=0; failures=0; equality=0
for a,(ca,sa) in rays.items():
    for theta,(v,h) in rays.items():
        # Rotate the first ray towards blank by at most theta.
        optimum=1 if ca>=v else ca*v+sa*h
        # Independently include the exact tangency candidate.
        b=max(0,(a-theta)/(1+a*theta))
        for c in T:
            choices=[ray(t) for t in sorted(set(T+[b,c])) if t<=c]
            admissible=[p*p for p,q in choices if ca*p+sa*q>=v]
            need(bool(admissible)==(b<=c),'cap')
            if not admissible:
                failures+=1
                continue
            for w in [F(1,100),F(1,10),F(1,2),F(9,10),F(99,100)]:
                candidate=w*ca*ca+(1-w)*optimum**2
                need(candidate==w*ca**2+(1-w)*max(admissible),'maximum')
                n+=1
                if b==c:equality+=1
m=F(9512,10000);w=F(1,10);v=F(24,25)
need((m-(1-w))/w==F(512,1000),'weight')
need(m-(1-w)*F(7,25)==F(6992,10000),'difference')
need(w*F(4,5)+(1-w)*(2*v+F(7,25))**2/5==m,'attainment')
# c_other = 0 makes the angle cap active even when a* = theta.
need(all((ca>=v)==(ca*ca>=v*v) for ca,sa in rays.values()),'binding cap')
print('PASS rational averages',n,'including cap equalities',equality,'infeasible angle triples',failures)
print('Rare branch floors 0.512 0.6992 0.8')
