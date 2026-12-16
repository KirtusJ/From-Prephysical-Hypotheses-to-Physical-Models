"""Vacuum tests at the common branch. Independent normal displacements in the
meridian, plus compact metric samples for the separate geometry verifier."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from horizon import interp, initial, np, basis, surface, solve, assess, check
from scipy.optimize import minimize_scalar, brentq
import csv,math

def readstate(d,k,i):
    u=np.load(d/('r%d'%k)/'states'/('%04d.npy'%i),allow_pickle=False)
    check(u.dtype=='<f8' and u.shape==(math.ceil(1.6*k),)*2+(13,),'state grid')
    return u

def write(out,name,rows):
    with (out/(name+'.csv')).open('x',encoding='ascii',newline='') as f:
        writer=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def fold(d,state=None,inv=0,n=48,scale=1.,order=8,lo=.38,hi=.62):
    a=solve(.76,n=n)[0]
    def val(v,full=False):
        p,y,it=solve(d,state,inv,n=n,order=order,seed=a,scale=scale,mean=v)
        return (p,y,it) if full else y
    q=minimize_scalar(val,bounds=(lo,hi),method="bounded",options={"xatol":1.e-7})
    p,y,it=val(q.x,True)
    return q.x,y,p

def geom(x,z,state,inv,order):
    """In-plane physical g, g derivative, K and y components."""
    phi,fx,fz,*_=initial(x,z,1.)
    u,dx,dz=interp(x,z,state,inv,order=order)
    phi-=np.log1p(u[:,12])/4
    fx-=dx[:,12]/(4*(1+u[:,12]))
    fz-=dz[:,12]/(4*(1+u[:,12]))
    chi=np.exp(-4*phi)
    g=u[:,:4]+np.array([1,1,1,0])
    raw=np.column_stack((chi,g,u[:,4:8],u[:,10],fx,fz,dx[:,:4],dz[:,:4]))
    G=g/chi[:,None]
    K=u[:,4:8]/chi[:,None]+G*(u[:,10:11]/3)
    GX=dx[:,:4]/chi[:,None]+G*(4*fx[:,None])
    GZ=dz[:,:4]/chi[:,None]+G*(4*fz[:,None])
    return G,K,GX,GZ,u[:,11]+1,raw,dx[:,11],dz[:,11]

def measure(curve,state,inv,order):
    """Arbitrary immersion (x(θ),z(θ)) revolved about z. Units physical.
       Returns unit normal, meridional & azimuthal lengths, normal bundle
       connection, expansion in orthonormal principal axes and lapse."""
    x,z,tx,tz,bx,bz=curve
    G,K,GX,GZ,alpha,raw,ax,az=geom(x,z,state,inv,order)
    xx,zz,yy,xz=G.T
    a,b,e,h=K.T
    wx=.5*GX[:,0]*tx**2+GZ[:,0]*tx*tz+(GZ[:,3]-.5*GX[:,1])*tz**2
    wz=(GX[:,3]-.5*GZ[:,0])*tx**2+GX[:,1]*tx*tz+.5*GZ[:,1]*tz**2
    det=xx*zz-xz**2
    S2=xx*tx**2+2*xz*tx*tz+zz*tz**2
    mx=(-tz*zz-tx*xz)/np.sqrt(S2*det)
    mz=(tx*xx+tz*xz)/np.sqrt(S2*det)
    Bm=-(np.sqrt(det/S2)*(tx*bz-tz*bx)+mx*wx+mz*wz)/S2
    Ba=mx/x+(mx*GX[:,2]+mz*GZ[:,2])/(2*yy)
    Km=(a*tx**2+2*h*tx*tz+b*tz**2)/S2
    Ka=e/yy
    om=-((a*mx+h*mz)*tx+(h*mx+b*mz)*tz)
    kss=mx**2*a+2*mx*mz*h+mz**2*b
    return mx,mz,np.sqrt(S2),x*np.sqrt(yy),om,Bm-Km,Ba-Ka,alpha,raw[:,9],ax*mx+az*mz-alpha*kss

def radial(th,a):
    f,p,b=[mat@a for mat in basis(len(a),0,th)]
    x,z=np.exp(f)*np.sin(th),np.exp(f)*np.cos(th)
    return np.stack((x,z,x*p+z,z*p-x,x*(b+p*p-1)+2*p*z,z*(b+p*p-1)-2*p*x))

def variation(th,mx,mz):
    """Interpolate normal components with axis and equator parities."""
    freq=np.arange(1,len(th)*2,2)
    Y=th[:,None]*freq[None,:]
    S,C=np.sin(Y),np.cos(Y)
    a,b=[(2/len(th))*(M.T@v) for M,v in [(S,mx),(C,mz)]]
    return np.stack((mx,mz,C@(a*freq),-S@(b*freq),-S@(a*freq**2),-C@(b*freq**2)))

def stability(a,u,k,n=64,order=8,eps=.0002,times=None):
    """Collocate the normal variation operator, distinct from the log R
       Newton matrix. times is a list of finite-difference weights and states."""
    th=(np.arange(n)+.5)*np.pi/(2*n)
    M,P,B=basis(n,0,th)
    Minv=2*M.T/n
    Minv[0]/=2
    D=P@Minv
    curve=radial(th,a)
    def expansion(x,state=u):
        r=measure(x,state,k,order)
        return r[5]+r[6]
    mx,mz,S,L,om,c1,c2,alpha,tr,red=measure(curve,u,k,order)
    delta=variation(th,mx,mz)
    def deriv(h):
        return (expansion(curve+h*delta)-expansion(curve-h*delta))/(2*h)
    raw=deriv(eps)
    V=(4*deriv(eps/2)-raw)/3
    # Laplacian and first derivative on axisymmetric even functions.
    drift=2*om-1/np.tan(th)-D@np.log(L/S/np.sin(th))
    op=np.diag(V)+(drift[:,None]*D-B@Minv)/S[:,None]**2
    eig,r=np.linalg.eig(op)
    ix=np.argsort(eig.real)
    y=eig[ix[0]]
    check(abs(y.imag)<1.e-7 and eig[ix[1]].real-y.real>.01,'principal mode')
    lam=y.real
    phi=r[:,ix[0]].real.copy()
    phi/=phi.mean()
    # Integration of even cosine series times sin theta.
    weights=(1/(1-4*np.arange(n)**2))@Minv
    da=4*np.pi*weights*L*S/np.sin(th)
    ev,vec=np.linalg.eig(op.T)
    j=np.argmin(abs(ev-lam))
    w=vec[:,j].real.copy()
    w/=sum(w)
    adj=w/da*da.sum()
    check(min(phi)>0 and min(adj)>0,'positive modes')
    square=c1*c1+c2*c2
    I0=da@((D@np.log(phi)-om)**2/S**2)
    I1=da@square/2
    I2=lam*sum(da)
    I3=da@((c1+c2)*(tr+.5*(c1+c2)))
    label=dict(angular=n,theta=float(np.mean(c1+c2)),dev=float(np.ptp(c1+c2)),
               lambda0=lam,gap=eig[ix[1]].real-lam,minphi=min(phi),minadj=min(adj),
               area=sum(da),I0=I0,I1=I1,I2=I2,gb=I0+I1+I2-4*np.pi,
               gbcorr=I0+I1+I2+I3-4*np.pi,v_error=np.max(abs(raw-V)))
    if times is not None:
        change=sum(f*expansion(curve,state) for f,state in times)
        source=square*alpha
        label.update(time=w@change,source=w@source,projection=w@(change+source)+lam*(w@alpha),
                     projected=w@(change+source-red*(c1+c2))+lam*(w@alpha))
    return label

def fixedtimes(d,k,i):
    h=4 if i%4==0 else 2 if i==282 else 1
    if i==280:
        return [(512*a/(12*h),readstate(d,k,i+h*j)) for a,j in ((1,-2),(-8,-1),(8,1),(-1,2))]
    return [(256*j/h,readstate(d,k,i+h*j)) for j in (-1,1)]

def branches(d):
    data=[]
    for k in (32,64,128):
        for i in (276,280,284,282,281):
            if i%(128//k): continue
            u=readstate(d,k,i)
            times=fixedtimes(d,k,i)
            for n in ((32,48,64) if i in (280,284) else (64,)):
                z,y,a=fold(1.,u,k,n=n)
                h=.010
                def ce(v): return solve(1.,u,k,n=n,order=8,mean=v,seed=a)
                left,right=ce(z-h),ce(z+h)
                ab=[('minimum',a)]
                if y<0:
                    dist=h*np.sqrt(-2*y/(left[1]+right[1]-2*y))
                    for sig,label in ((-1,'inner'),(1,'outer')):
                        b=ce(z+sig*dist)[0]
                        ab.append((label,solve(1,u,k,n=n,order=8,seed=b)[0]))
                for kind,c in ab:
                    met=assess(c,1.,u,k,order=8,nodes=151)
                    ztest=stability(c,u,k,n=n,times=times)
                    row=dict(inv=k,step512=i,kind=kind,rmean=np.exp(c[0]),left=left[1],right=right[1],
                             ylow=met[4],yhigh=met[5],ingmin=met[6],ingmax=met[7],
                             **ztest)
                    data.append(row)
    return data

def samples(d):
    rows=[]
    for k in (64,128):
        folder=d/('r%d'%k)
        sf=list(csv.DictReader((folder/'surfaces.csv').read_text(encoding='ascii').splitlines()))
        for i in (0,288,384,512,1280):
            name='upper' if not i else 'common'
            row,=[z for z in sf if int(z['step512'])==i and z['kind']==name]
            u=readstate(d,k,i)
            a=np.array([float(row['c%d'%j]) for j in range(64)])
            center=float(row['center'])
            v,w=np.polynomial.legendre.leggauss(32)
            th=(v+1)*np.pi/(2 if center else 4)
            s,c=np.sin(th),np.cos(th)
            f,p,b=[M@a for M in basis(len(a),center,th)]
            R=np.exp(f)
            raw=geom(R*s,center+R*c,u,k,8)[5]
            labels='w s c R p b chi gxx gzz gyy gxz Axx Azz Ayy Axz K fx fz xx_x zz_x yy_x xz_x xx_z zz_z yy_z xz_z'.split()
            for j,r in enumerate(np.column_stack((w,s,c,R,p,b,raw))):
                rows.append(dict(inv=k,step512=i,kind=name,node=j,**dict(zip(labels,r,strict=True))))
    return rows

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('data',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    write(args.out,'geometry',samples(args.data))
    write(args.out,'branches',branches(args.data))
