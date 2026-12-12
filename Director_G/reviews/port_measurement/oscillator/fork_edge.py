"""Independent numerical edge check. Product spectral sums, no Green recursion."""
from pathlib import Path
from math import sqrt,pi
import numpy as np,json
from evolve import check

def direct(n):
    k=pi*np.arange(1,n+1)/(n+1)
    mass=2*np.sin(k)**2/(n+1)
    a=2*np.cos(k)
    m=r=0.
    for x,w in zip(a,mass):
        v=1/(4-x-a)
        m+=w*(mass@v)
        r+=w*(mass@(v*v))
    # Solve (4-T)y=b by eliminating just the square, retaining nine sites.
    A=np.diag(np.full(9,4.))-np.diag(np.ones(8),1)-np.diag(np.ones(8),-1)
    A[-1,-1]-=m
    b=np.eye(9)[0]
    y=np.linalg.solve(A,b)
    c=4-y[0]
    tail=y@y+y[-1]**2*r
    weight=1/(1+tail)
    check(413403/110771<=c<=564719/151316 and tail<1/8,'edge bracket')
    check(max(abs(A@y-b))<1e-14 and r<=1/pi,'edge equation')
    return dict(side=n,m0=float(m),r0=float(r),critical=float(c),tail_squared=float(tail),
                atom_weight=float(weight),completion_upper=float(1-(2*weight-1)**2))
if __name__=='__main__':
    rows=[direct(n) for n in (16,32,64,128,256,512,1024,2048)]
    m=2-16/(3*pi)
    r=2/pi-.5
    for _ in range(9):
        m=1/(4-m)
        r=m*m*(1+r)
    last=rows[-1]
    check(abs(last['m0']-(2-16/(3*pi)))<1e-11 and abs(last['r0']-(2/pi-.5))<1e-7,'corner')
    check(abs(last['critical']-(4-m))<1e-14 and abs(last['atom_weight']-1/(1+r))<1e-14,'exact recursion')
    print(rows[-1])
    Path('fork_edge.json').write_text(json.dumps(rows,indent=2)+'\n')
