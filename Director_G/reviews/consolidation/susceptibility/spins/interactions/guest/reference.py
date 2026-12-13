from fractions import Fraction
import numpy as np,re
def spectral(delta,g):
    w,V=np.linalg.eigh([[0,-g],[-g,1]])
    W,U=np.linalg.eigh([[1,-g],[-g,delta]])
    return float(2*np.sum(abs(U.T@V[:,0])**2/(W-w[0])))
def compare(j,vals):
    delta=Fraction(j+10,10)
    a,b,ab,curv,strength=vals
    assert (a,b,ab,curv,strength)==(1,1,4-4/delta,-8+16/delta,1)
    h=.001
    hs=[spectral(float(delta),k*h) for k in [-2,-1,0,1,2]]
    curvature=(-hs[4]+16*hs[3]-30*hs[2]+16*hs[1]-hs[0])/(12*h*h)
    assert abs(curvature-float(curv))<1e-7
    return abs(curvature-float(curv))
def check(s):
    rows=re.findall(r"^MODE (\d+) (\d+) (-?\d+) (\d+)$",s,re.M)
    vals={(int(j),int(k)):Fraction(int(n),int(d)) for j,k,n,d in rows}
    assert len(rows)==len(vals)==205
    return max(compare(j,[vals[j,k] for k in range(5)]) for j in range(41))
