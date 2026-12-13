"""Independent port test. Evolve the actual two settings and retain the two joint laws."""
from evolve import np,check,basis,json,Path
from scipy.integrate import solve_ivp
from ramp import move
def run(nx,ny):
    i,j=np.indices((nx,ny));odd=(i+j)%2
    x=2.5*np.sqrt(np.arange(1,nx)/2)[:,None]
    y=3.2*np.sqrt(np.arange(1,ny)/2)[None,:]
    D=i+2*j
    def solve(a,f,t):
        u=solve_ivp(f,(0,t),a.ravel(),method='DOP853',rtol=3e-12,atol=2e-14)
        check(u.success,'solver')
        return u.y[:,-1].reshape(a.shape)
    def rhs(t,v):
        a=v.reshape(nx,ny)
        return (move(a,x,y)-1j*(D+2*odd)*a).ravel()
    init=np.zeros((nx,ny),complex);init[0,0]=1
    a=solve(init,rhs,np.pi)
    start=np.stack([a*(1-odd),a*odd])
    tau=.05
    def rotate(e,theta):
        def rhs(t,v):
            u,d=v.reshape(2,nx,ny)
            speed=theta/(2*tau)
            return np.stack([-1j*D*u-speed*d+e*move(d,x,y),-1j*(D+2)*d+speed*u+e*move(u,x,y)]).ravel()
        return solve(start,rhs,tau)
    q=(np.arange(4096)-2047.5)/128
    u=basis(q,nx).T
    pp=u*((-1j)**np.arange(nx))
    k=np.pi/10
    f=-(9*np.sin(k*q)*np.exp(-k*k/200)+np.sin(3*k*q)*np.exp(-9*k*k/200))/8
    g=(9*np.cos(10*q)*np.exp(-.5)-np.cos(30*q)*np.exp(-4.5))/8
    ops=[pp.conj().T@(f[:,None]*pp)/128,u.T@(g[:,None]*u)/128]
    def table(v,r):
        out=[]
        for op in ops:
            cells=[]
            for a in [r,-r]:
                z=v[0 if a>0 else 1]
                mass=np.linalg.norm(z)**2
                avg=np.vdot(z,op@z).real
                cells.extend([(mass+avg)/2,(mass-avg)/2])
            out.append(cells)
        return out
    def stats(U,V):
        p=np.array(table(U,1)+table(V,-1))
        check(abs(p.sum(1)-1).max()<1e-9 and p.min()>-1e-10,'outcome')
        E=p@[1,-1,-1,1]
        marginal=p[:,0]+p[:,2]
        return dict(S=float(E@[1,1,1,-1]),pointer_TV=abs(marginal[:2]-marginal[2:]).tolist(),prob=p.tolist())
    rows=[]
    for e in [0.,1e-5,.01,.04,.05,.1,.2]:
        U,V=[rotate(e,t*np.arctan(3)) for t in [-1,1]]
        check(np.linalg.norm(U-V*np.array([1,-1])[:,None,None]*(-1.)**odd)<1e-10,'setting parity relation')
        # The reduced density difference has only twice the off-diagonal parity block.
        T=U.reshape(2,-1).T
        re,ro=[np.linalg.qr(T[odd.ravel()==k],mode='r') for k in [0,1]]
        delta=float(2*np.linalg.svd(re@ro.conj().T,compute_uv=False).sum())
        a=stats(U,V);b=stats(U*np.exp(1j*D*tau),V*np.exp(1j*D*tau))
        check(max(a['pointer_TV']+b['pointer_TV'])<=delta+1e-10,'Helstrom bound')
        print(nx,e,delta,a['S'],b['S'],a['pointer_TV'],flush=True)
        rows.append(dict(epsilon=e,delta=delta,guess=(1+delta)/2,lab=a,tracked=b))
    return rows
if __name__=='__main__':
    out={n:run(n,m) for n,m in [(40,24),(68,48)]}
    Path('residual_port.json').write_text(json.dumps(out,indent=2)+'\n')
