"""Direct time evolution with a delayed spatial connection.
The floating-point examples test conventions and approximations.
They do not enter the proof over all symmetric powers.
"""
from pathlib import Path
import math
import os
import sys
from collections import Counter
from itertools import combinations_with_replacement, product

os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.integrate import solve_ivp, quad

sys.path.insert(0,str(Path(__file__).resolve().parent))
from laboratory import exact,bin_grid


def check(b,why):
    if not b:raise ArithmeticError(why)


def spectrum(N):
    X=(1,1,1,-3,0)
    c=Counter(sum(group) for group in combinations_with_replacement(X,N))
    check(sum(c.values())==math.comb(N+4,4),"dimension")
    return c


def residue(N):
    m=N+4
    h=math.pi/m
    sa,sb=math.sin(h),math.sin(4*h)
    return -m*((m-3)*math.cos(3*h)+(math.cos(h)/sa+
                   math.cos(4*h)/sb)*math.sin(3*h))/(8*sa*sb)


def characters():
    for N in range(4,101):
        c=Counter()
        # weak compositions, collecting the first three parts
        for r in range(N+1):
            for j in range(N-r+1):
                c[r-3*j]+=math.comb(r+2,2)
        if N<17: check(c==spectrum(N),"charges")
        chi=math.fsum(v*math.cos(2*math.pi*q/(N+4)) for q,v in c.items())
        h=residue(N)
        check(h<0 and abs(chi-h)<1e-11*abs(h),"character")
    # A different angle cannot simply be substituted into the identity.
    c=spectrum(4)
    check(sum(v*math.sin(.2*q/8)**2 for q,v in c.items())<sum(c.values())/2,
          "small pulse")


def profile(t):
    if 0<t<1:return math.exp(-.8/(t*(1-t)))
    return 0.


def run(N,n,tol):
    charges=spectrum(N)
    t0=(12+math.log(N+4))/4
    width=1/200
    norm,err=quad(profile,0.,1.,epsabs=1e-15,epsrel=2e-14,limit=500)
    check(err<1e-12 and norm>0,"profile")
    data=[]
    for q,(s,z,w),spin in product(sorted(charges),bin_grid(n),(-1,1)):
        # Inequivalent Clifford blocks. Rotating a single Bloch sphere
        # twice with the same handedness could hide a spin splitting.
        data.append((q,s,z,w*charges[q]/(2*sum(charges.values())),
                     spin,exact(q,s,z)))
    q,s,z,weights,spin,analytic=np.array(data).T
    check(abs(weights.sum()-1)<2e-14,"weights")
    x=spin*np.sqrt(s)
    def axis(a,b):
        return np.array((x,np.full_like(x,a),z+b*q))
    H0=axis(.8,2.)
    H1=axis(1.2,0.)
    def unit(h):return h/np.linalg.norm(h,axis=0)
    state=-unit(H0)
    out=unit(H1)
    kick=np.pi*q/(N+4)
    def segment(s0,lo,hi,add=False):
        def rhs(t,v):
            a=t0+width*t if add else t
            V=2/(1+math.exp(4*a))
            dx=x
            dy=1.2-.2*V
            dz=z+q*V
            if add:
                dx=dx*width
                dy=dy*width
                dz=dz*width+kick*profile(t)/norm
            u,v,w=v.reshape((3,-1))
            return (2*np.array((dy*w-dz*v,dz*u-dx*w,dx*v-dy*u))).ravel()
        sol=solve_ivp(rhs,(lo,hi),s0.ravel(),rtol=tol,atol=tol/4,
                      t_eval=[hi],method='DOP853')
        check(sol.success and sol.t[0]==hi,"evolution")
        return sol.y[:,-1].reshape(3,-1)
    def output(a):
        check(abs(np.sum(a*a,axis=0)-1).max()<100*tol,"norm")
        return (1+(a*out).sum(axis=0))/2
    mid=segment(state,-9,t0)
    baseline=output(segment(mid,t0,9))
    err=float(abs(baseline-analytic).max())
    check(err<50*tol,"exact baseline")
    bare=mid.copy()
    for i in (0,1):
        bare[i]=np.cos(2*kick)*mid[i]+(2*i-1)*np.sin(2*kick)*mid[1-i]
    instant=output(bare)
    changed=output(segment(segment(mid,0.,1.,True),t0+width,9))
    check(abs(changed-instant).max()<.007,"kick approximation")
    check(abs(changed[q==0]-baseline[q==0]).max()<100*tol,"neutral")
    split=abs(changed[spin==1]-changed[spin==-1]).max()
    check(split>.005,"Clifford sectors")
    stats=[float(weights@v) for v in (analytic,instant,changed)]
    check(stats[0]<.13 and stats[2]>.15,"decision")
    print(N,n,tol,"means",*(round(v,10) for v in stats),
          "baseline error %.2g"%err,"spin %.3g"%split,flush=True)
    return stats


def main():
    characters()
    for N in (4,9):
        coarse=run(N,3,2e-8)
        fine=run(N,5,2e-10)
        check(max(abs(a-b) for a,b in zip(coarse,fine))<2e-6,"refinement")
    print("Character and direct delayed pulse checks passed")


if __name__=="__main__":main()
