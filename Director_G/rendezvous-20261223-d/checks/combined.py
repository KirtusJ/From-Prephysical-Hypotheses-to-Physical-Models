"""Combined stress test using the normalized printed matrix, finite gates and finite counts."""
import sys
from pathlib import Path
from math import log,sqrt
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sampling import PI0, R, count, draw, box
from model import H,W,require,roots
from readout import C,apply
from itertools import permutations

rng=np.random.Generator(np.random.PCG64(23122627))
h=.25
k=32
r,s=box(h)
z=r*np.exp(-(rng.random((R,1))+np.arange(k))*h)

def tests(order):
    a,b=(apply(lines,order) for lines in (H,W))
    t1,t2=[-log(float(t))+log(r) for t in roots(a,b)]
    require(t1>h and t2-t1>h and t2<(k-1)*h,"all phases hit")
    ref=np.array(C,float)[:,order]@PI0
    arms=[]
    for lines in (a,b):
        x,y=np.array(lines,float).T
        arms.append(ref+s*z[:,:,None]*(x+z[:,:,None]*y))
    def gap(u,v):
        return np.max(np.abs(u-ref),axis=2)-np.max(np.abs(v-ref),axis=2)
    require(np.all(count(gap(*arms),0)==2),"phase check")
    if order!=(0,1,2):
        return
    print("Reported labels 012. NumPy",np.__version__,"repetitions",R)
    print("per-arm,per-gate n | raw mean | raw two | any certified | two certified")
    for n in [1000,10**6,10**12,10**14,10**15]:
        g=gap(*(draw(rng,n,u)/n for u in arms))
        raw=count(g,0)
        band=count(g,2*sqrt(log(12*k/.05)/(2*n)))
        print(n,f"{raw.mean():.5f}",(raw==2).sum(),(band>=1).sum(),(band==2).sum())
        print("  above two certified",int((band>2).sum()))

if __name__=='__main__':
    for perm in permutations(range(3)):
        tests(perm)
    print("PASS all six noiseless time grids retain two for every phase")
