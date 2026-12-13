"""Full clock × qubit dynamics, closed controls, and a sampled Fourier replay."""
import numpy as np,json,hashlib
from pathlib import Path
from scipy.linalg import expm
from scipy.sparse import eye,kron,diags,csr_matrix
from scipy.sparse.linalg import expm_multiply
from latch_check import operators,build
from dwell import base,check
def guest():
    x=json.loads(Path('dwell_guest.json').read_bytes())
    y=json.loads(Path('dwell_cert.json').read_bytes())
    check(hashlib.sha256(Path('dwell_guest.c').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==x['source'],'guest digest')
    check(len(x['samples'])==101 and x['samples']==[r[:3] for r in y['series']],'integer trace')
    return len(x['samples'])
def full():
    H,jumps=operators(0)
    O=eye(26,format='csr');P=O.copy();P[15,15]=0
    H=kron(H,eye(2))-20*kron(P,diags([1.,-1.]))
    I=eye(52)
    L=-1j*(kron(H,I)-kron(I,H.T))
    for a in jumps:
        for k,r in ((a,1),(a.T,1/537)):
            K=kron(k,eye(2))
            L+=r*(kron(K,K)-.5*(kron(K.T@K,I)+kron(I,K.T@K)))
    L0,_=build(1,0,1/537)
    u=np.zeros((52,52));u[30:32,30:32]=.5
    v=np.zeros(676);v[15*27]=1
    xs=expm_multiply(L,u.ravel(),start=0,stop=10,num=41).reshape(-1,52,52)
    ys=expm_multiply(L0,v,start=0,stop=10,num=41).reshape(-1,26,26)
    off=2*xs[:,30,31]
    dx=float(np.max(abs(xs[:,::2,::2]+xs[:,1::2,1::2]-ys)))
    c=base().toarray()/1074+40j*np.diag(np.r_[np.ones(379),0])
    z=np.zeros(380,complex);z[-1]=1
    a=expm_multiply(c,z,start=0,stop=10,num=41)
    dy=float(np.max(abs(off-a[:,-1])))
    check(max(dx,dy)<1e-11 and np.linalg.eigvalsh(xs).min()>-1e-10,'full meter')
    return dict(clock_error=dx,offdiag_error=dy)
def sampled():
    f=np.load('first_return.npy')
    N=8192;M=N+1;L=8*N
    # p_k=[z^N] U(z)^(N-k), U the first-return generating polynomial.
    # Damped roots of unity control wrap. The vector is gated on a final full flag.
    r=np.exp(-4/N)
    u=np.fft.fft(np.r_[0,f*r**np.arange(1,N+1)],n=L)[:L//2+1]
    weights=np.exp((2j*np.pi/8)*(np.arange(len(u))%8))
    weights[0]*=.5;weights[-1]*=.5
    b=weights*2/r**N/L
    p=np.zeros(M)
    for i in range(1,N+1):
        b*=u
        p[N-i]=b.real.sum()
    meter=np.fft.ifft(p)*M
    A=base().toarray()/1074
    B=expm(A*(1000/N))
    errors=[]
    for k in [0,1,29,683,4096]:
        T=B.astype(complex)
        T[:-1]*=np.exp(2j*np.pi*k/M)
        z=np.linalg.matrix_power(T,N)[-1,-1]
        errors.append(float(abs(z-meter[k])))
    check(abs(p[0]-B[-1,-1]**N)<1e-10 and max(errors)<1e-9 and min(p)>-1e-10,'DFT')
    estimate=float((meter[0].real+2*meter.real[1:4097].sum())/M)
    check(abs(estimate-p[0])<1e-12,'fold')
    check(abs(p.sum()-.9888858406776)<1e-9,'last full')
    return dict(points=M,drive_count=4097,p0=p[0],final_mass=float(p.sum()),signed=estimate,
       worst_error=max(errors),wrap=float(np.exp(-32)),modes=[float(meter[i].real) for i in (0,1,29,683,4096)],
       coarse_wrap={str(j):float(p[::j].sum()) for j in [2,4,8,16,32,64,128,256,512,1024]})
def closed():
    X=np.array([[0.,1.],[1.,0.]])
    P=np.diag([0.,1.]);Z=np.diag([1.,-1.])
    v=np.array([1,1,0,0])/np.sqrt(2)
    logs=[]
    for h,w in [(0,16),(3,0),(3,16)]:
        H=np.pi*(h*np.kron(X,np.eye(2))-w/2*np.kron(P,Z))
        t=np.linspace(0,1,241)
        U=np.array([expm(-1j*u*H) for u in t])
        err=float(np.max(abs(U[-1]-(-1 if h else 1)*np.eye(4))))
        a=(U@v).reshape(-1,2,2)
        away=(abs(a[:,1])**2).sum(1)
        z=2*(a[:,0,0]*a[:,0,1].conj()).real
        exact=(0 if h==0 else (1 if not w else 9/25))
        check(err<1e-12 and abs(away[120]-exact)<1e-12,'closed return')
        logs.append(dict(h=h,omega=w,phase_error=err,half=away[120],away=away.tolist(),score=z.tolist()))
    return logs
if __name__=='__main__':
    result=dict(guest=guest(),open=full(),sampled=sampled(),closed=closed())
    print(result['guest'],result['open'],result['sampled'])
    Path('dwell_check.json').write_text(json.dumps(result,indent=2)+'\n')
