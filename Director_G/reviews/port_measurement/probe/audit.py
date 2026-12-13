"""Independent detector replay. No imports from the submission."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm,block_diag
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import csr_matrix
pi=np.pi
X=np.array([[0.,1.],[1.,0.]])
H2=np.diag([0.,2.]);H4=block_diag(0.,[[3.,1.],[1.,1.]],2.)
Q4=block_diag(X,X)
J=np.diag([1.,-1.,-1.,1.])
T=2.97598250932
def norm(a):return float(np.linalg.norm(a,2))
def need(ok,what):
    if not ok:raise ArithmeticError(what)
def gauss(n,l,r):
    x,w=roots_legendre(n)
    return l+(x+1)*(r-l)/2,w*(r-l)/2
def adj(a):return a.conj().swapaxes(-2,-1)
def pos(H,Q,d,N,channels=False):
    # Integrate Gaussian Fourier amplitude directly over p, no periodization.
    # Pocket x<0 is calculated separately. The same rule never straddles zero.
    p,w=gauss(4*N,-7.5,7.5)
    x,wx=gauss(N,0.,22.)
    E,U=np.linalg.eigh(d*H+6*p[:,None,None]*Q)
    A=(U*np.exp(-1j*E)[:,None,:])@adj(U)
    u=w*(2/pi)**.25*np.exp(-p**2)/np.sqrt(2*pi)
    grid=np.r_[x,-x]
    K=((np.exp(1j*grid[:,None]*p)*u)@A.reshape(len(p),-1)).reshape(len(grid),len(H),len(H))
    K*=np.sqrt(np.tile(wx,2))[:,None,None]
    diff=lambda V: V[:N].sum(0)-V[N:].sum(0)
    effects=adj(K)@K
    need(norm(effects.sum(0)-np.eye(len(H)))<1.e-11,'normalization')
    if channels:return K[:N],K[N:]
    return diff(K[:,:,:1]@adj(K[:,:,:1])),diff(effects)
def timing(H,r,D,n=36,split=True):
    E,V=np.linalg.eigh(H)
    a=V.T@r@V;b=V.T@D@V
    gaps=(E[None,:]-E[:,None]).ravel()
    def corr(t):
        return (np.exp(1j*np.asarray(t)[...,None]*gaps)@(a*b.T).ravel()).real
    x,w=gauss(n,0,1)
    f=lambda u:3*(1-u)**2
    A=w@(f(x)*corr(T*x))
    u=x[:,None];v=x[None,:]
    # Treat |u-v| with two triangles, since finite kicks add odd phases.
    plus=w@(f(u)*f(v)*corr(T*(u+v)))@w
    if split:minus=2*w@(u*f(u)*f(u*v)*corr(T*u*(1-v)))@w
    else:minus=w@(f(u)*f(v)*corr(T*abs(u-v)))@w
    B=(plus+minus)/2
    # Independent reduction to one-dimensional densities of U+V and |U-V|.
    # For z<1 substitute v=z-u, then (1-u)(1-v)=(1-z)+u(z-u).
    def plus_pdf(z):
        if z>1:return 9*(2-z)**5/30
        return 9*((1-z)**2*z+(1-z)*z**3/3+z**5/30)
    def minus_pdf(z):
        if z>=1:return 0.
        return 18*(z*z*(1-z)**3/3+z*(1-z)**4/2+(1-z)**5/5)
    if split:
        alt=quad(lambda z:.5*(plus_pdf(z)+minus_pdf(z))*float(corr(T*z)),0.,2.,
                 points=[1.],epsabs=2e-14,epsrel=2e-14)[0]
        need(abs(alt-B)<1.e-12,'convolution')
    else:alt=None
    taps=corr(pi*np.arange(4.))
    c=np.cos(pi*np.sqrt(2));avg=taps[1:]@np.array([1,-2*c,1])/(2-2*c)
    return dict(A=float(A),B=float(B),convolution=alt,residual=float(B-A*A),taps=taps.tolist(),weighted=float(avg))
def replay():
    rows=[]
    for N in [72,108,160]:
        for d in [0.,.0005,.001,.002,.1]:
            rec=dict(d=d,N=N)
            for label,H,Q in [('spin',H2,X),('four',H4,Q4)]:
                r,D=pos(H,Q,d,N)
                data=timing(H,r,D)
                data['tensor32_B']=timing(H,r,D,32,False)['B']
                data['split56_B']=timing(H,r,D,56)['B']
                need(abs(data['split56_B']-data['B'])<1.e-12,'triangles')
                need(abs(data['weighted']-(0 if label=='four' else data['taps'][0]))<1.e-11,'parity')
                if label=='four':
                    data['even_norm']=norm((D+J@D@J)/2)
                    need(data['even_norm']<1.e-12,'odd')
                rec[label]=data
            rec['difference']=rec['four']['B']-rec['spin']['B']
            rec['tensor32_difference']=rec['four']['tensor32_B']-rec['spin']['tensor32_B']
            rows.append(rec)
    need(max(abs(rows[i]['difference']-rows[i+5]['difference']) for i in range(10))<1.e-11,'convergence')
    def harmonic(g,theta,d,N):
        n=np.arange(N);a=np.diag(np.sqrt(n[1:]),1)
        P=(a-a.T)/(1j*np.sqrt(2))
        F=np.kron(X,g*P);G=np.kron(np.eye(2),np.diag(theta*n))
        init=np.eye(2*N)[:,0]
        def go(M):return expm_multiply(-1j*csr_matrix(M),init)
        state=go(G+F+d*np.kron(H2,np.eye(N)))
        imp=go(F);ref=go(G+F)
        f=g/np.sqrt(2)
        alpha=f*np.exp(-.5j*theta)*np.sinc(theta/(2*pi))
        phase=(f**2*(theta-np.sin(theta))/theta**2) if theta else 0.
        c=np.ones(N,complex)
        c[1:]=np.cumprod(alpha/np.sqrt(n[1:]))
        c*=np.exp(1j*phase-abs(alpha)**2/2)
        pred=np.r_[c*(n%2==0),c*(n%2==1)]
        err=norm(pred-ref)
        need(err<1.e-11 and norm(state-ref)<=d*np.sqrt(2)+1.e-11,'harmonic')
        return dict(g=g,theta=theta,d=d,N=N,analytic_error=err,raw=norm(state-imp),
                    phase_free=float(np.sqrt(max(0,2-2*abs(np.vdot(state,imp))))),
                    matched=norm(state-ref),ref_displacement=abs(complex(alpha)),global_phase=float(phase))
    harm=[harmonic(g,t,.01,N) for N in [60,96] for t in [.05,pi,2*pi] for g in [1.,2.,4.]]
    # Independent rotation on each two-dimensional sign eigenspace.
    def rotation():
        D=np.zeros((4,4),complex);e=0.
        for s in [1,-1]:
            V=np.kron(np.eye(2),np.array([[1.],[s]]))/np.sqrt(2)
            K=V@expm(-.7j*(1.5*np.eye(2)+s*X/2))@V.T
            P=V@V.T
            e=max(e,norm(adj(K)@K-P),norm(P@K-K))
            D+=s*(K[:,:1]@adj(K[:,:1]))
        U=expm(-1j*H4)
        c=float(np.trace(Q4@U@D@adj(U)).real)
        need(e<1.e-15 and abs(c+.2807557348)<1.e-10,'rotation')
        return [c,e,timing(H4,D,Q4)]
    # Adverse even contribution for a biased first sign. Offset is an allowed effect.
    rho=np.diag([1.,0.,0.,0.])
    adv=timing(H4,rho,.9*Q4+.1*np.eye(4))['weighted']
    need(abs(adv-.1)<1.e-13,'bias')
    report=dict(quadrature=rows,harmonic=harm,rotation=rotation(),biased=adv)
    Path('audit.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    for r in rows[-5:]:print(r['d'],r['difference'],r['tensor32_difference'],r['four']['taps'][2],r['spin']['weighted'])
    for h in harm[9:12]:print(h)
    print(rows[-3],report['rotation'])

if __name__=="__main__":replay()
