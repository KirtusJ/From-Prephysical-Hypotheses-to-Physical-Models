"""Independent direct dynamics. Requires NumPy and SciPy. Optional serial.log."""
import sys
from pathlib import Path
from math import sqrt, pi, cos, isqrt
import numpy as np
from scipy.sparse import eye, kron, csr_matrix
from scipy.sparse.linalg import expm_multiply


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


J = np.array([[0.,-1.],[1.,0.]])
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])


def local(m, j, k):
    return kron(eye(1 << (k-j)), kron(csr_matrix(m), eye(1 << j)), format='csr')


def data(k, sign=1):
    j = [local(J,i,k) for i in range(k+1)]
    x = [local(X,i,k) for i in range(k+1)]
    q = [-j[i] @ j[i+1] for i in range(k)]
    m = -sum(sqrt(i*(k+1-i))*(j[i-1] @ x[i]) for i in range(1,k+1))
    m += sign*sum(sqrt(i*(k-i))*(x[i] @ j[i+1]) for i in range(1,k))
    g = m*.5
    need((g+g.T).nnz == (g@j[0] - j[0]@g).nnz == 0,'structural checks')
    return g,q


def residual(k, wrong=False):
    g, q = data(k, -1 if wrong else 1)
    U = expm_multiply((pi/2)*g, np.eye(2<<k))
    # Full matrix intertwining includes coherent inputs and every basis state.
    return max(np.max(abs(q[k-i] @ U - (local(Z,i,k) @ U.T).T))
               for i in range(1,k+1))


def pair_det(k,shift,wrong=False):
    """Overlap from two mode rotations. shift is in unscaled time."""
    from scipy.linalg import expm
    def rotate(n):
        j=np.arange(1,n,dtype=float)
        sub=np.diag(np.sqrt(j*(n-j)),-1)
        return expm(shift*(sub-sub.T))
    A=rotate(k+1)
    B=np.eye(k+1)
    B[1:,1:]=rotate(k).T if wrong else rotate(k)
    return np.linalg.det((A+B)*.5)


def rows(k):
    m = 2 << k
    g, q = data(k)
    cols = [0,1,sum(1<<i for i in range(1,k+1,2))]
    times = expm_multiply(g, np.eye(m)[:,cols], start=0, stop=pi, num=5)
    for case,number in enumerate(cols):
        for tick,v in enumerate(times[:,:,case]):
            win = v.copy()
            means = []
            for link,Q in enumerate(q):
                win = (win + Q@win)*.5
                desired = 1-2*((number >> (k-link)) & 1)
                means.append((1+desired*(v @ (Q@v)))*.5)
            flipped = v.reshape(-1,2)[(m//2-1) ^ (number//2)]
            metrics = np.array([v@v,win@win,np.mean(means),flipped@flipped])
            need(abs(metrics[0]-1)<1e-12,'norm')
            if case < 2:
                need(abs(pair_det(k,(tick-2)*pi/4)-metrics[1]) < 1e-12,'determinant')
                end=-local(J,0,k) @ local(J,k,k)
                need(abs(v@(end@v)-cos((tick-2)*pi/4)**k)<1e-12,'endpoint')
            if tick==2:
                need(abs(metrics[1]-(case!=2))<1e-12,'peak')
                need(abs(metrics[2]-1)<1e-12,'link reversal')
            if tick in (0,4):
                need(abs(metrics[1]-2.**(-k))<1e-12,'endpoints')
            if tick==4:
                need(abs(metrics[3]-1)<1e-12,'coordinates not inverted')
            yield (k,case,tick),metrics


def check_serial(expected,lines):
    raw = [[int(s) for s in x.split()[1:]] for x in lines if x.startswith('CHAIN ')]
    need(len(raw)==len(expected)==120,'row count')
    err=0.
    for x,(key,values) in zip(raw,expected):
        need(len(x)==7 and tuple(x[:3])==key,'key')
        err=max(err,float(max(abs(np.array(x[3:])-1e6*values))))
    need(err<3.,('ppm',err))
    return err


def upper(k,thousandths):
    # Integer upper enclosure using downward square roots and upward division.
    W=10**10
    m=last=0
    for j in range(1,k+1):
        r=isqrt(W*W*j)
        q=(r+last)**2
        m+=(W**3*(k+1-j)+q-1)//q
        last=r
    need(100*m*thousandths**2 <= 1000**2*W*(k+1)**2,'unsafe half-window')


def flip():
    for k in (2,3,4,5,6,7,8):
        g,links=data(k,-1)
        end=-local(J,0,k) @ local(J,k,k)
        v=np.eye(1,2<<k)[0]
        for delta in (0.,.27,-.59):
            psi=expm_multiply((pi/2+delta)*g,v)
            need(abs(psi@(end@psi)-cos(delta)**k)<1e-12,'flipped endpoints')
            w=psi.copy()
            for q in links:
                w=(w+q@w)*.5
            if k%2:
                need(abs(w@w-pair_det(k,delta,True))<1e-12,'flipped determinant')
            if delta==0.:
                need(abs(w@w-k%2)<1e-12,'parity control')
    for k in (3,15,63,255):
        delta=k**(-.25)
        u=2*delta/(k+1)
        good=pair_det(k,u)
        bad=pair_det(k,u,True)
        print('offset discrimination',k,delta,good,bad,(1+cos(u)**k)/2)
        need(0<=bad<good<1,'ordering')
        v=sum((k+1-j)*(sqrt(j)+sqrt(j-1))**2 for j in range(1,k+1))/(k+1)**2
        need(abs(v+timing(k)[1]-k*(2*k+1)/(3*(k+1)))<1e-10,'variance identity')


def timing(k):
    # Rate omega=2/(k+1) keeps each two-plane generator norm <=1.
    T=pi*(k+1)/4
    variance=sum((sqrt(k+1-j)/(sqrt(j)+sqrt(j-1)))**2
                 for j in range(1,k+1))/(k+1)**2
    coarse=(k*(3+sum(1/j for j in range(1,k)))+1)/(4*(k+1)**2)
    need(0<variance<=coarse,'clock bound')
    return T,variance,0.1/sqrt(variance)


if __name__=='__main__':
    need(len(sys.argv)<=2,'optional serial.log only')
    expected = [r for k in range(1,9) for r in rows(k)]
    for k in (3,5,8):
        g,_=data(k)
        v=np.eye(1,2<<k)[0]
        for delta in (-.29,.03,.17,.69):
            ret=expm_multiply(delta*g,v)[0]**2
            psi=expm_multiply((pi/2+delta)*g,v)
            end=-local(J,0,k) @ local(J,k,k)
            need(abs(psi@(end@psi)-cos(delta)**k)<1e-12,'off-grid end')
            w=psi.copy()
            for j in range(k):
                w=(w-local(J,j,k)@(local(J,j+1,k)@w))*.5
            need(abs(w@w-ret)<1e-12,'off-grid full probability')
            need(abs(ret-pair_det(k,delta))<1e-12,'off-grid return')
    for k in (8,32,128):
        T,var,half=timing(k)
        prob=pair_det(k,2*half/(k+1))
        need(.99-1e-11<=prob<=1+1e-12,'clock window')
        print('return at window edge',k,prob)
    limit=max(residual(k) for k in range(1,9))
    fault=residual(4,True)
    need(limit<1e-12 and fault>.2,'intertwining')
    print('max entry residual, sign fault',limit,fault)
    flip()
    for k,h in [(8,275),(256,1098),(1000,2011),(1000000,48786)]:
        upper(k,h)
        print('k, T, variance, guaranteed 99 percent half-window',k,*timing(k))
    if len(sys.argv)==2:
        lines=Path(sys.argv[1]).read_text(errors='replace').splitlines()
        print('max absolute ppm discrepancy',check_serial(expected,lines))
    print('PASS 120 samples, all links and columns through 9 planes, sign fault rejected')
