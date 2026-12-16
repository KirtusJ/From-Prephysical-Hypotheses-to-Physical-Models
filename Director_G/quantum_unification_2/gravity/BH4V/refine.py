"""Targeted time refinement. No state or surface interpolation in time."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stability import write,solve,assess,interp,np,check,fold,stability,basis
from evolve import evolve
from adm import diagnose
from controls import rms

TARGET=.54704263

def refine(k):
    # Target from the minimum-expansion slope at 280/512.
    # Independent simulations take exactly 9k/4 steps to TARGET.
    count=9*k//4
    dt=TARGET/count
    saved={}
    def take(t,u):
        if t:
            i=round(t/dt)-count
            n=round(1.38*k)
            saved[i]=u[:n,:n].copy()
    evolve(1.,k,(count+2)*dt,qmax=2.0,cfl=k*dt,snap=(count+2)*dt,
           hook=take,extra=[(count+j)*dt for j in range(-2,2)])
    u=saved[0]
    times=[(a/(12*dt),saved[j]) for a,j in ((1,-2),(-8,-1),(8,1),(-1,2))]
    rows=[]
    for n in (32,48,64):
        z,y,a=fold(1.,u,k,n=n)
        data=stability(a,u,k,n=n,times=times)
        met=assess(a,1.,u,k,order=8,nodes=151)
        for h in (.010,.005):
            b=[solve(1.,u,k,n=n,order=8,seed=a,mean=z+j*h) for j in (-1,1)]
            curve=(b[0][1]+b[1][1]-2*y)/h**2
            th=np.linspace(0,np.pi/2,128)
            R=basis(n,0,th)[0]
            derivative=R@(b[1][0]-b[0][0])/(2*h)
            lod=assess(a,1.,u,k,order=6,nodes=127)
            rows.append(dict(inv=k,t=TARGET,dt=dt,h=h,mean=z,y=y,
                           outlo=met[4],outhi=met[5],res6=max(abs(lod[4:6])),
                           curvature=curve,radialMin=min(derivative),**data))
    return rows

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    args=p.parse_args()
    write(args.out,'critical',sum([refine(k) for k in (32,64,128)],[]))
