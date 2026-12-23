"""External replay-only check of the committed exposures via block matrix exponential."""
import numpy as np, scipy, math, sys
from scipy.linalg import expm
from scipy.optimize import brentq
from itertools import permutations
from pathlib import Path
root=Path(__file__).resolve().parent.parent
w=np.array([23.,26.,21.])
x,y,pi=[w**k/sum(w**k) for k in [1,2,5]]
v=np.array([-16.,59.,-43.])
u=v/np.sqrt(pi)
S=np.outer(np.sqrt(pi),np.sqrt(pi))-np.eye(3)-np.outer(u,u)/(u@u)
Q=np.diag(np.sqrt(pi))@S@np.diag(1/np.sqrt(pi))
window=expm(.25*np.block([[Q,np.eye(3)],[np.zeros((3,6))]]))[:3,3:]*4
C=np.array([[9994.,72.,342.],[4.,9592.,177.],[2.,337.,9482.]])
C/=C.sum(axis=0)
R=(root/'results/readout.txt').read_text().splitlines()[1:7]
print('Alternative propagation: NumPy',np.__version__,'SciPy',scipy.__version__)
for order,row in zip(permutations(range(3)),R):
    c=C[:,order]
    def gap(t):
        a=c@window@expm(t*Q)
        return (np.linalg.norm(a@(x-pi),1)-np.linalg.norm(a@(y-pi),1))/2
    ts=np.linspace(0,8,801)
    ys=[gap(t) for t in ts]
    rt=[brentq(gap,ts[i],ts[i+1]) for i in range(800) if ys[i]*ys[i+1]<0]
    prev=np.array(row.split()[3:5],float)+np.log((1+np.exp(-.25))/2)
    err=max(abs(prev-rt)) if len(rt)==2 else 1.
    if err>1e-8:raise ArithmeticError(order,err)
    print(''.join(map(str,order)), 'start-time roots',*[f"{v:.9f}" for v in rt],'max discrepancy',f'{err:.2g}')
P=expm(-math.log(.9)*Q)
if abs(P[2,0]/(1-P[0,0])-.07891006324014968)>1e-13:raise ArithmeticError('conditional law')
print('First different frame probabilities',P[2,0]/(1-P[0,0]),P[0,1]/(1-P[1,1]))
print('PASS. Independent numerical propagation, same physical inputs. Root grid does not prove completeness.')
