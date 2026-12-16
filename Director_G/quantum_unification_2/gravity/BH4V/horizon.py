"""BH4V axisymmetric MOTS search in vacuum BSSN or exact Brill-Lindquist data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from evolve import initial,check,np
import math

def kernel(x,n):
    """Centered n-point value and derivative weights."""
    left=np.floor(x).astype(int)-(n//2-1)
    j=left[:,None]+np.arange(n)
    y=x[:,None]-j
    w=np.ones_like(y)
    wd=np.zeros_like(y)
    m=np.arange(n)[None,:]
    for k in range(n):
        a=(m!=k)
        den=m-k+~a
        old=w
        f=np.where(a,y[:,k,None]/den,1.)
        wd=wd*f+old*(a/den)
        w=old*f
    return np.where(j<0,~j,j), (j<0),w,wd

def interp(x,z,u,inv,scale=1.,order=6):
    (i,ix,wx,dx),(j,iz,wz,dz)=(kernel(inv*scale*np.arcsinh(v/scale)-.5,order) for v in (x,z))
    if max(i.max(),j.max())>=u.shape[0]:
        raise IndexError('surface outside saved domain')
    sub=u[i[:,:,None],j[:,None,:]]
    odd=ix[:,:,None]^iz[:,None,:]
    sub[...,3]*=1-2*odd
    sub[...,7]*=1-2*odd
    sub[...,8]*=1-2*ix[:,:,None]
    sub[...,9]*=1-2*iz[:,None,:]
    def dot(a,b): return np.einsum('mi,mj,mijk->mk',a,b,sub)
    fac=lambda v: inv/np.hypot(1,v/scale)
    return dot(wx,wz),dot(dx*fac(x)[:,None],wz),dot(wx,dz*fac(z)[:,None])

def surface(theta,f,p,b,d,state=None,inv=0,center=0.,scale=1.,order=6):
    """Return outward/inward null expansion and area density per dtheta dphi.
       Embedding radius R=exp(f), p=f', b=f''. Nodes must lie off axis."""
    sn,cs=np.sin(theta),np.cos(theta)
    R=np.exp(f)
    x,z=R*sn,center+R*cs
    tx,tz=cs+p*sn,-sn+p*cs
    nx,nz=-tz,tx
    phi,fx,fz,*_=initial(x,z,d)
    if state is None:
        psi2=np.exp(2*phi)
        H=((2-b/(1+p*p)-p*cs/sn)+4*R*(nx*fx+nz*fz)) / (R*np.hypot(1,p)*psi2)
        return H,-H,R*x*psi2**2*np.hypot(1,p)
    val,dx,dz=interp(x,z,state,inv,scale,order)
    a,c,e,h,A,B,E,J,_,_,K,_,Q=val.T
    a,c,e,Q=1+a,1+c,1+e,1+Q
    ux=(c*nx-h*nz)/(a*c-h*h)
    uz=(a*nz-h*nx)/(a*c-h*h)
    D=np.sqrt(ux*nx+uz*nz)
    G=a*tx**2+c*tz**2+2*h*tx*tz
    fg=ux*(fx-dx[:,12]/(4*Q))+uz*(fz-dz[:,12]/(4*Q))
    # Physical connection with first index paired with the covector n.
    wx=.5*dx[:,0]*tx**2+dz[:,0]*tx*tz+(dz[:,3]-.5*dx[:,1])*tz**2
    wz=(dx[:,3]-.5*dz[:,0])*tx**2+dx[:,1]*tx*tz+.5*dz[:,1]*tz**2
    ntt=ux*wx+uz*wz-2*G*fg
    nyy=ux*((a-e)/x-.5*dx[:,2])+uz*(h/x-.5*dz[:,2])-2*e*fg
    chi=Q*np.exp(-4*phi)
    H=np.sqrt(chi)*((1+p*p-b-R*ntt)/G+(1-p*cs/sn-R*nyy)/e)/(D*R)
    Kt=(A*tx**2+2*J*tx*tz+B*tz**2)/G+E/e+2*K/3
    return H-Kt,-H-Kt,R*x*np.sqrt(e*G)/chi

def basis(n,center,theta):
    m=np.arange(n)[None,:]*(1 if center else 2)
    th=theta[:,None]*m
    return np.cos(th),-m*np.sin(th),-m*m*np.cos(th)

def solve(d,state=None,inv=0,center=0.,scale=1.,order=6,n=24,seed=.55,mean=None,
          tol=2.e-10,steps=28):
    """Fourier log-radius Newton method. If mean is specified, solve a
       constant-expansion family with mean(log R)=log(mean)."""
    theta=(np.arange(n)+.5)*np.pi/(n*(1 if center else 2))
    M,P,B=basis(n,center,theta)
    args=d,state,inv,center,scale,order
    def fn(f,p,b):
        return surface(theta,f,p,b,*args)[0]
    a=np.zeros(n)
    if np.isscalar(seed): a[0]=np.log(seed)
    else: a[:min(len(seed),n)]=seed[:n]
    if mean is not None:a[0]=math.log(mean)
    def reduce(y):
        if mean is None:return y
        return (y-y.mean(axis=0))[:-1]
    for it in range(steps):
        f,p,b=M@a,P@a,B@a
        y=fn(f,p,b)
        res=reduce(y)
        err=max(abs(res))
        if err<tol: return a,y.mean(),it
        eps=2.e-6
        df=(fn(f+eps,p,b)-fn(f-eps,p,b))/(2*eps)
        dp=(fn(f,p+eps,b)-fn(f,p-eps,b))/(2*eps)
        db=fn(f,p,b+1)-y
        J=df[:,None]*M+dp[:,None]*P+db[:,None]*B
        if mean is not None:J=J[:,1:]
        da=np.linalg.solve(reduce(J),res)
        if mean is not None:da=np.r_[0.,da]
        for r in (1,.5,.25,.125,.0625,.03125,.015625,.0078125):
            g=a-r*da
            if np.max(abs(M@g))>4: continue
            try: trial=reduce(fn(M@g,P@g,B@g))
            except IndexError: continue
            if max(abs(trial))<err: break
        else: raise ArithmeticError(('Newton step',it,err))
        a=g
    raise ArithmeticError(('Newton limit',steps,err))

def assess(a,d,state=None,inv=0,center=0.,scale=1.,order=6,nodes=100):
    """Off-grid residual and area by Gauss-Legendre integration."""
    u,w=np.polynomial.legendre.leggauss(nodes)
    width=np.pi/(1 if center else 2)
    theta=(u+1)*width/2
    M,P,B=basis(len(a),center,theta)
    out,inn,area=surface(theta,M@a,P@a,B@a,d,state,inv,center,scale,order)
    pol,eq=np.exp(basis(len(a),center,np.array([0,np.pi/2]))[0]@a)
    A=2*np.pi**2*(w@area)/2
    return np.array([pol,eq,A,np.sqrt(A/(16*np.pi)),out.min(),out.max(),inn.min(),inn.max()])
