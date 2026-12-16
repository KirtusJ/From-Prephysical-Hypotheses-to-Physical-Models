"""BH4V. Non-spinning equal BL punctures. Uses rhs.c with NumPy arrays."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import ctypes as ct
import math
import time
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
def check(ok,label):
    if not ok: raise ValueError(label)


def initial(x,z,d):
    """Return log psi and its x,z,xx,xz,zz derivatives. d<0 is flat."""
    psi=np.ones_like(x+z)
    fx,fz,fxx,fxz,fzz=np.zeros((5,)+psi.shape)
    if d>=0:
        for a in (-d/2,d/2):
            y=z-a
            j=1/(x*x+y*y)
            b=.25*np.sqrt(j)
            psi+=b
            m=b*j
            fx-=m*x
            fz-=m*y
            fxx+=m*(3*x*x*j-1)
            fxz+=m*3*x*y*j
            fzz+=m*(3*y*y*j-1)
    fx/=psi
    fz/=psi
    return np.log(psi),fx,fz,fxx/psi-fx*fx,fxz/psi-fx*fz,fzz/psi-fz*fz


def mesh(inv,qmax,scale=1.):
    n=round(qmax*inv)
    q=(np.arange(-3,n+3)+.5)/inv
    r=scale*np.sinh(q/scale)
    b=1/np.cosh(q/scale)
    bb=-r*b**3/scale**2
    return r,b,bb


def background(inv,qmax,d,scale):
    r,b,bb=mesh(inv,qmax,scale)
    x,z=r[:,None],r[None,:]
    f,fx,fz,fxx,fxz,fzz=initial(x,z,d)
    return np.stack(np.broadcast_arrays(1/x,b[:,None],b[None,:],bb[:,None],bb[None,:],
                     np.exp(-4*f),fx,fz,fxx,fxz,fzz),axis=2)


def operators():
    lib=ct.CDLL(str(root/('core.dll' if os.name=='nt' else 'core.so')))
    a=np.ctypeslib.ndpointer(dtype=np.float64,ndim=3,flags='C_CONTIGUOUS')
    lib.rhs.argtypes=[ct.c_int,ct.c_double,ct.c_double,a,a,a,ct.c_int]
    lib.rhs.restype=None
    lib.project.argtypes=[ct.c_int,a]
    lib.project.restype=ct.c_int
    return lib


def curvature(u,inv,d,scale=1.):
    """H from contracted BSSN Ricci, E^2, B^2, antisymmetric curl and |K|^2."""
    n=len(u)+6
    check(n<=512 and u.shape==(n-6,n-6,13),'state shape')
    bg=background(inv,(n-6)/inv,d,scale)
    v=np.zeros((n,n,13))
    v[3:-3,3:-3]=u
    out=np.zeros_like(v)
    operators().rhs(n,inv,0,v,bg,out,1)
    return out[3:-3,3:-3,:5].copy()


def evolve(d,inv,total,qmax=3.,scale=1.,ko=.25,cfl=.25,snap=.25,hook=None,extra=()):
    n=round(inv*qmax)+6
    check(32<=n<=512 and 0<cfl<=.3 and 0<=ko<=.8 and scale>=.8,'grid')
    dt=cfl/inv
    frames=round(snap/dt)
    last=round(total/dt)
    check(abs(last*dt-total)<1.e-9 and abs(frames*dt-snap)<1.e-9,'times must fit step')
    extra={round(t/dt) for t in extra}
    lib=operators()
    bg=background(inv,qmax,d,scale)
    u,v,k,acc=np.zeros((4,n,n,13))
    def sample(step):
        f=u[3:-3,3:-3]
        if hook is not None: hook(step*dt,f)
        print('t %.6f  minL %.8g max|g-I| %.8g max|K| %.8g wall %.2f'%(
          step*dt,1+np.min(f[...,11]),np.max(abs(f[...,:4])),np.max(abs(f[...,10])),time.monotonic()-start),flush=True)
    start=time.monotonic()
    sample(0)
    for step in range(1,last+1):
        for stage,r in enumerate((.5,.5,1.,0.)):
            lib.rhs(n,inv,ko,u if stage==0 else v,bg,k,0)
            if stage<3:
                np.multiply(k,dt*r,out=v)
                v+=u
                if stage==0: acc[:]=k
                else:
                    acc+=k
                    acc+=k
                bad=lib.project(n,v)
            else:
                acc+=k
                acc*=dt/6
                u+=acc
                bad=lib.project(n,u)
            if bad:
                raise ArithmeticError(('invalid cell',step,stage,divmod(bad,n)))
        if step%frames==0 or step==last or step in extra: sample(step)
    return u


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('d',type=float)
    p.add_argument('inv',type=int)
    p.add_argument('time',type=float)
    p.add_argument('--qmax',type=float,default=3.)
    p.add_argument('--scale',type=float,default=1.)
    p.add_argument('--ko',type=float,default=.25)
    p.add_argument('--cfl',type=float,default=.25)
    p.add_argument('--extra',type=float,nargs='*',default=[])
    p.add_argument('--snap',type=float,default=.25)
    p.add_argument('--keep',type=float,default=1.6)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    def save(t,u):
        if a.out is None: return
        a.out.mkdir(exist_ok=True)
        m=round(a.inv*a.keep)
        with (a.out/('t%06d.npy'%round(10000*t))).open('xb') as file:
            np.save(file,u[:m,:m],allow_pickle=False)
    evolve(a.d,a.inv,a.time,a.qmax,a.scale,a.ko,a.cfl,a.snap,save,a.extra)
