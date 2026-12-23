"""Micro-review boundary checks: Lemma 0 / Theorem 1 at n=1, equal phases, pi/2; P3 text; delta_3 of the P12 control;
P14 with asymmetric clocks; P7 quadruple sums on odd rings. Usage: python3 -B boundary.py QU2_DIR"""
import sys, itertools; sys.dont_write_bytecode=True; sys.path.insert(0, sys.argv[1])
import numpy as np, qu2_check as q
from scipy.optimize import linprog
pi=np.pi
for name,ph in dict(n1=[1.0],n1_half=[pi/2],equal=[1.0]*3,equal_half=[pi/2]*3,half_mixed=[pi/2,1.2],res=[pi/6,pi/2]).items():
    n=len(ph); U=q.band_step(ph); J=q.polar(U)[0]; D,S=q.ds_sets(ph); sep=q.separation(D,S); w,z=q.clock(D,S,40)
    if w is None: print(name,'sep',sep,'no clock'); continue
    a=max(abs(q.average(q.anti(X,J),U,w)).max() for X in (q.rsym(2*n) for _ in range(5)))
    rk=q.rank_gap([q.average(q.rsym(2*n),U,w).ravel() for _ in range(n*(2*n+1)+5)])[0]
    print(name,'sep %.3g z %.3g anti %.1e rank %d n^2 %d'%(sep,z,a,rk,n*n))
U=q.band_step([pi/2]*3); J=q.polar(U)[0]; X=q.rsym(6); print('pi/2 clock {0,1}: err',abs((X+U.T@X@U)/2-q.lin(X,J)).max())
for N in (3,4,5,6,7,8):
    a=q.circ(np.angle(np.linalg.eigvals(q.ring_step(N,1)))); print('P3 N',N,'least nonzero |eigenphase|',a[a>1e-7].min())
print('delta_3 at c=pi/2, Delta=0:',2*min(abs(np.sin(pi/2)),abs(np.sin(pi))))
for N in (3,5,7,9,11):
    t=q.uniq(q.polar(q.ring_step(N,2))[1]); print('odd ring',N,'least |a+b+c+d| mod 2pi',min(q.circ(sum(x)) for x in itertools.combinations_with_replacement(t,4)))
t=np.arange(-200,201)
for d in (0.1,0.3,0.4,0.7,1.0,1.4):
    A=[np.ones(len(t))]+[f(s*d*t) for s in (2,3,4) for f in (np.cos,np.sin)]; b=[1]+[0]*6
    v=[-linprog(-np.cos(d*t-al),A_eq=np.array(A),b_eq=b,bounds=(0,None),method='highs').fun for al in np.linspace(0,2*pi,24,endpoint=False)]
    print('P14 asym d',d,'max |w(d)| over 24 phases %.6f'%max(v))
