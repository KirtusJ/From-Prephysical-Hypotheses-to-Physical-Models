"""Resonant degenerate mixer. All axes and detector settings fixed before this sweep."""
from evolve import np,check,json,Path,basis,gammaln
from scipy.linalg import eigh_tridiagonal
from scipy.special import erf
from functools import lru_cache
from scipy.stats import poisson
import time
def load():
    c=np.load('evolution.npy',allow_pickle=False)[-1]
    c=c/np.linalg.norm(c)
    # rotate unused y modes within parity sectors for speed
    out=np.zeros((68,24),complex)
    for j in range(2):
        v,s,_=np.linalg.svd(c[:,j::2],full_matrices=False)
        out[:,j::2]=v[:,:12]*s[:12]
    check(1-np.linalg.norm(out)**2<2e-14,'y compression')
    return out
def coherent(mu,width=8):
    hi=int(np.ceil(mu+width*np.sqrt(mu)+width))
    m=np.arange(hi+1)
    return np.exp((m*np.log(mu)-mu-gammaln(m+1))/2)
def evolve(c,h,angle,cap=240,keep=0):
    # angle multiplies (b a^dagger^2 - h.c.)/2. Signal n=2k+par.
    L=len(h)+len(c)//2-2
    out=np.zeros((min(2*(L+1),cap),L+1,c.shape[1]),complex)
    for j in range(L+1):
        if j<len(h) and not np.any(h[:j+1]):continue
        for par in [0,1]:
            k=np.arange(min(j+1,cap//2))
            i=2*k+par
            valid=(i<len(c))&(j-k<len(h))
            if not valid.any():continue
            f=np.sqrt(((i+1)*(i+2)*(j-k))[:-1])/2
            w,V=eigh_tridiagonal(np.zeros(len(i)),f,lapack_driver='stev' if keep else 'stemr')
            D=(-1j)**(k%4)
            a=c[i[valid]]*h[j-k[valid],None]
            # D (i f_sym) D* equals the real skew generator
            b=(V@(np.exp(1j*angle*w)[:,None]*(V[valid].T@(D[valid,None].conj()*a))))*D[:,None]
            out[i,j-k]=b
    return out
@lru_cache(None)
def obs(n):
    # A = X times minus sign of noisy output momentum, B = Z times sensor response
    p=(np.arange(8192)+.5)/128-32
    u=basis(p,n)
    D=(-1j)**(np.arange(n)%4)
    a=-(u*erf(p/np.sqrt(2*.11/.8)))@u.T/128
    a[::2,::2]=0;a[1::2,1::2]=0
    m=np.arange(n)
    return D.conj()[:,None]*a*D,1-4*.99*(.6**m-.99*.2**m)
def read(C,exp_energy):
    n,m,y=C.shape
    W=C.reshape(n,-1)
    G=W@W.conj().T
    a,b=obs(n)
    p=abs(C)**2
    x=p.sum((1,2));pump=p.sum((0,2))
    z=(p.sum(1)@((-1.)**np.arange(y)))*((-1.)**np.arange(n))
    A=float(np.trace(G@a).real)
    B=float(b@z)
    nx=float(x@np.arange(n))
    nb=float(pump@np.arange(m))
    err=nx+2*nb-exp_energy
    check(abs(x.sum()-1)<1e-10 and abs(err)<1e-7,'mass or energy')
    return dict(A=A,B=B,S=float(2*(3*A+B)/np.sqrt(10)),nx=nx,nb=nb,
                mass=float(x.sum()),defect=err,edge=float(x[-4:].sum()))
def trial(c,mu,scale=1,cap=240,width=8,reverse=False):
    h=coherent(mu,width)
    if reverse:h*=(-1.)**np.arange(len(h))
    angle=np.log(4.5)*scale/np.sqrt(mu)
    C=evolve(c,h,angle,cap)
    nx=float(np.arange(len(c))@(abs(c)**2).sum(1))
    r=read(C,nx+2*mu)
    return dict(mu=mu,scale=scale,angle=float(angle),cap=cap,width=width,reverse=reverse,**r)
if __name__=='__main__':
    c=load()
    out=[]
    for mu in [1,2,4,8,16,32,64,128,256,512,1024]:
        t=time.perf_counter()
        r=trial(c,mu)
        print(mu,*[round(r[k],7) for k in ['S','A','B','nx','nb']],r['edge'],round(time.perf_counter()-t,2),flush=True)
        out.append(r)
        Path('pump.json').write_text(json.dumps(out,indent=2)+'\n')
