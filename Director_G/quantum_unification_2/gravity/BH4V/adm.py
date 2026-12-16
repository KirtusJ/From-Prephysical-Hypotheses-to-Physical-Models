"""Independent ADM check from physical metric and extrinsic curvature.
No use of the conformal Ricci or Gamma evolution in the diagnostic."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from evolve import np,initial,mesh,check
E=np.einsum

def diagnose(u,inv,d,scale=1,transforms=None):
    n=len(u)
    r,b,bb=mesh(inv,n/inv,scale)
    r,b,bb=r[3:-3],b[3:-3],bb[3:-3]
    x,z=r[:,None],r[None,:]
    # Pack gamma_ij, K_ij and conformal metric. Use native physical fields.
    chi=np.exp(-4*initial(x,z,d)[0])*(1+u[...,12])
    g=u[...,:4]+np.array([1.,1.,1.,0.])
    G=g/chi[...,None]
    K=(u[...,4:8]+g*(u[...,10:11]/3))/chi[...,None]
    fields=np.concatenate((G,K,g),axis=2)
    if transforms is not None: transforms(fields)
    parity=np.tile([1,1,1,-1],3)
    F=np.concatenate((fields[2::-1]*parity,fields),axis=0)
    F=np.concatenate((F[:,2::-1]*parity,F),axis=1)
    # Sixth-order explicit derivatives.
    h=n-3
    dd=np.array([1/90,-.15,1.5,-49/18,1.5,-.15,1/90])*inv**2
    dm=np.array([-1/60,.15,-.75,0,.75,-.15,1/60])*inv
    def deriv(a,b,m):
        return sum(ai*bj*F[i:i+h,j:j+h,:m] for i,ai in enumerate(a) for j,bj in enumerate(b) if ai*bj)
    c=[0,0,0,1]
    dx=deriv(dm,c,12)
    dz=deriv(c,dm,12)
    bx=b[:h,None,None]; bz=b[None,:h,None]
    xx=deriv(dd,c,4)*bx*bx+dx[...,:4]*bb[:h,None,None]
    zz=deriv(c,dd,4)*bz*bz+dz[...,:4]*bb[None,:h,None]
    xz=deriv(dm,dm,4)*bx*bz
    dx*=bx
    dz*=bz
    ix=1/r[:h,None]
    def mat(a):
        m=np.zeros((3,3,h,h))
        m[0,0],m[1,1],m[2,2],m[0,1]=a.transpose(2,0,1)
        m[1,0]=m[0,1]
        return m
    def dy(m):
        p=np.zeros_like(m)
        p[0,2]=p[2,0]=(m[0,0]-m[2,2])*ix
        p[1,2]=p[2,1]=m[0,1]*ix
        return p
    def first(i):
        v=mat(fields[:h,:h,i:i+4])
        return v,np.stack((mat(dx[...,i:i+4]),mat(dz[...,i:i+4]),dy(v)))
    g,dg=first(0)
    k,dk=first(4)
    gt,dgt=first(8)
    g2=np.zeros((3,3,3,3,h,h))
    g2[0,0]=mat(xx);g2[1,1]=mat(zz);g2[0,1]=g2[1,0]=mat(xz)
    g2[2,0]=g2[0,2]=dy(dg[0])-ix*dg[2]
    g2[2,1]=g2[1,2]=dy(dg[1])
    g2[2,2]=dg[0]*ix
    g2[2,2,0,0]-=2*ix*dg[2,0,2]
    g2[2,2,2,2]+=2*ix*dg[2,0,2]
    g2[2,2,0,1]-=ix*dg[2,1,2]
    g2[2,2,1,0]=g2[2,2,0,1]
    # Einstein sums with the last two dimensions spatial samples.
    def inv(A):
        return np.linalg.inv(A.transpose(2,3,0,1)).transpose(2,3,0,1)
    B=inv(g)
    def lower(d):
        return .5*(d.swapaxes(-5,-4)+np.moveaxis(d,-5,-3)-d)
    # C_{ijk}=1/2(d_j g_ik+d_k g_ij-d_i g_jk)
    C=lower(dg)
    Ga=E('im...,mjk...->ijk...',B,C)
    dB=-E('ia...,jb...,lab...->lij...',B,B,dg)
    dGa=E('lim...,mjk...->lijk...',dB,C)+E('im...,lmjk...->lijk...',B,lower(g2))
    Ric=E('kkij...->ij...',dGa)-E('jkik...->ij...',dGa)
    Ric+=E('kij...,lkl...->ij...',Ga,Ga)-E('lik...,kjl...->ij...',Ga,Ga)
    R=E('ij...,ij...->...',B,Ric)
    kmix=E('ij...,jk...->ik...',B,k)
    tr=E('ii...->...',kmix)
    kh=E('ij...,ji...->...',kmix,kmix)
    H=R+tr**2-kh
    D=dk-E('mli...,mj...->lij...',Ga,k)-E('mlj...,im...->lij...',Ga,k)
    M=E('jk...,jik...->i...',B,D)-E('jk...,ijk...->i...',B,D)
    Mn=np.sqrt(E('ij...,i...,j...->...',B,M,M))
    ig=inv(gt)
    tg=E('im...,mjk...,jk...->i...',ig,lower(dgt),ig)
    Gm=tg[:2]-u[:h,:h,8:10].transpose(2,0,1)
    gauge=u[:h,:h,11]+3*np.log1p(u[:h,:h,12])
    ee=Ric+tr*k-E('im...,mj...->ij...',k,kmix)-g*H/3
    ec=E('ij...,jk...->ik...',B,ee)
    E2=E('ij...,ji...->...',ec,ec)
    gdet=(g[0,0]*g[1,1]-g[0,1]**2)*g[2,2]
    curl=np.stack([D[(i+1)%3,(i+2)%3]-D[(i+2)%3,(i+1)%3] for i in range(3)])
    bb=E('ij...,jk...->ik...',g,curl)/np.sqrt(gdet)
    bc=E('ij...,jk...->ik...',B,.5*(bb+bb.swapaxes(0,1)))
    B2=E('ij...,ji...->...',bc,bc)
    return r[:h],np.stack((H,Mn,np.hypot(*Gm),gauge,R,kh,tr,E2,B2)),M

def table(u,inv,d,exclude=.18,rmax=1.4):
    r,vals,M=diagnose(u,inv,d)
    x,z=r[:,None],r[None,:]
    mask=(np.hypot(x,z-d/2)>exclude)&(np.hypot(x,z)<rmax)
    print('rms',np.sqrt(np.mean(vals[:,mask]**2,axis=1)),
          'max',np.max(abs(vals[:,mask]),axis=1))
    return vals
