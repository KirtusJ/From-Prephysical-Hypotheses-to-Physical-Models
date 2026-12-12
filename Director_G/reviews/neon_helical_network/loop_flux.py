"""Infinite triangular graph, exact integer return amplitude polynomials for fixed tick."""
from collections import defaultdict
from itertools import product
from math import cos
moves=((1,0),(0,1),(-1,-1))
def returns(ticks):
    states={(0,0,0,0):1}
    for _ in range(ticks):
        nxt=defaultdict(int)
        for (x,y,i,e),a in states.items():
            for j,(dx,dy) in enumerate(moves):
                # Exponent of exp(i Phi/2) for the straight link (Landau gauge).
                nxt[x+dx,y+dy,j,e+(2*x+dx)*dy]+=a*(-1 if i==j else 2)
        states=nxt
    poly=[{e:v for (x,y,r,e),v in states.items() if x==y==0 and r==j and v} for j in range(3)]
    return poly
def intensity(poly):
    c=defaultdict(int)
    for rail in poly:
        for (a,v),(b,w) in product(rail.items(),repeat=2):
            c[a-b]+=v*w
    return {k:v for k,v in sorted(c.items()) if v}
if __name__=='__main__':
    for n in (1,2,3,4,5,6):
        poly=returns(n)
        c=intensity(poly)
        print(n,poly,c)
        if n in (1,2,4,5):assert not c
        if n==3:assert c=={0:288}
        if n==6:
            print("zero and pi",sum(c.values()),round(sum(v*cos(k*3.141592653589793/2) for k,v in c.items())),3**(2*n))

def direct(phi,gauge):
    import numpy as np
    u=np.zeros((17,17,3),complex)
    u[8,8,0]=1
    x,y=np.indices((17,17))-8
    site_phase=(.17*x*x-.21*x*y+.34*y) if gauge else 0*x
    coin=(2*np.ones((3,3))-3*np.eye(3))/3
    for n in range(1,7):
        scattered=u@coin.T
        for j,(dx,dy) in enumerate(moves):
            peierls=phi*(2*x+dx)*dy/2
            peierls+=np.roll(site_phase,(-dx,-dy),axis=(0,1))-site_phase
            u[:,:,j]=np.roll(scattered[:,:,j]*np.exp(1j*peierls),(dx,dy),axis=(0,1))
        assert abs(np.linalg.norm(u)-1)<1e-12
        want=[sum(a*np.exp(1j*e*phi/2) for e,a in rail.items())/3**n
              for rail in returns(n)]
        assert np.max(abs(u[8,8]-want))<1e-12
if __name__=='__main__':
    for angle in (0,.71,-.71,3.141592653589793):
        for gauge in (False,True):
            direct(angle,gauge)
    print("Direct normalized lattice walk and both site gauges agree.")
