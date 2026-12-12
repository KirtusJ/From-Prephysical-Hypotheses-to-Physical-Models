"""Search for two driven isometries, with fixed duration and probe-only controls.
The finite control existence argument is separate. This numerical search tests implementability.
"""
import numpy as np, scipy.optimize as opt, json
from pathlib import Path
I=np.eye(2);X=I[::-1];Z=np.diag([1.,-1.])
H=np.array([[0.,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]])
Q=np.kron(I,X)
drift=np.kron(H,I)
ctrl=np.array([np.kron(np.eye(4),X),np.kron(np.eye(4),Z),np.kron(Q,X)])
start=np.eye(8)[:,::2]
read=np.kron((np.eye(4)+Q)/2,I)+np.kron((np.eye(4)-Q)/2,X)
swap=np.zeros((8,8))
for i in range(8):swap[4*(i%2)+2*(i//2%2)+(i//4),i]=1.
# Swap into a probe initially set to 1. Prepend a probe flip to use the same blank 0.
goals=[read@start,swap@np.kron(np.eye(4),X)@start]
N=64;dt=.36
def evolve(x):
    ham=drift+(x.reshape(N,3)@ctrl.reshape(3,64)).reshape(N,8,8)
    ev,V=np.linalg.eigh(ham)
    T=V.transpose(0,2,1)
    U=(V*np.exp(-1j*dt*ev)[:,None,:])@T
    return ev,V,T,U
def fg(x,target):
    ev,V,T,U=evolve(x)
    before=np.empty((N,8,4),complex)
    a=start
    for i in range(N):
        before[i]=a
        a=U[i]@a
    error=a-target
    back=np.empty_like(before)
    b=error
    for i in reversed(range(N)):
        back[i]=b
        b=U[i].conj().T@b
    L=ev[:,:,None];R=ev[:,None,:]
    dd=(-1j*dt)*np.exp((-0.5j*dt)*(L+R))*np.sinc((dt/(2*np.pi))*(L-R))
    weight=(T@back).conj()@(T@before).transpose(0,2,1)
    grad=(V@(weight*dd)@T).real.reshape(N,64)@ctrl.reshape(3,64).T
    return np.vdot(error,error).real/2,grad.ravel()
rng=np.random.default_rng(20261211)
results=[]
for j,goal in enumerate(goals):
    x=rng.normal(0,1.5,3*N)
    u=rng.normal(size=3*N);u/=np.linalg.norm(u)
    dh=1e-5
    num=(fg(x+dh*u,goal)[0]-fg(x-dh*u,goal)[0])/(2*dh)
    if abs(num-fg(x,goal)[1]@u)>1e-7:raise ValueError('gradient')
    result=opt.minimize(fg,x,args=(goal,),jac=True,method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-28,'gtol':1e-13,'maxcor':24})
    print(j,result.fun,result.nit,result.message,flush=True)
    results.append({'step':dt,'amplitudes':result.x.reshape(N,3).tolist(),'iterations':int(result.nit),
                    'loss':float(result.fun),'message':str(result.message)})
Path('controls_search.json').write_text(json.dumps(results,indent=2))
