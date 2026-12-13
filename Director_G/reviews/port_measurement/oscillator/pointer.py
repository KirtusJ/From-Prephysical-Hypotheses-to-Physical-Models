"""Fresh full-spin cross-check of the ungated oscillator and reduced-state discrimination."""
from evolve import basis,np,diags,eye,kron,expm_multiply,check,json,Path
from scipy.sparse import csr_matrix
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss
def states(nx,ny,ns):
    spin=np.diag([0.,2.]) if ns==2 else np.array([[0.,0.,0.,0.],[0.,3.,1.,0.],[0.,1.,1.,0.],[0.,0.,0.,2.]])
    q=np.kron(np.eye(ns//2),np.array([[0,1],[1,0]]))
    def p(n):
        v=np.sqrt(np.arange(1,n)/2)
        return 1j*diags([v,-v],[-1,1])
    W=2.5*kron(p(nx),eye(ny))+3.2*kron(eye(nx),p(ny))
    H=kron(csr_matrix(spin),eye(nx*ny))+kron(csr_matrix(q),W)
    H+=diags(np.tile((np.arange(nx)[:,None]+2*np.arange(ny)).ravel(),ns))
    H=H.tocsr();H.eliminate_zeros()
    check((H-H.getH()).nnz==0,'full Hermiticity')
    v=np.zeros(nx*ny*ns,dtype=complex);v[0]=1
    return expm_multiply(-1j*H,v,start=0,stop=2*np.pi,num=9).reshape(9,ns,nx,ny)
def compare(s,t):
    c=np.column_stack((s.reshape(2,-1).T,t.reshape(4,-1).T))
    _,r=np.linalg.qr(c,mode='reduced')
    v=np.linalg.eigvalsh((r*[1,1,-1,-1,-1,-1])@r.conj().T)
    G=c.conj().T@c
    confirm=np.linalg.eigvals(np.diag([1,1,-1,-1,-1,-1])@G)
    check(abs(sum(v))<1e-10 and max(abs(np.sort(confirm.real)-v))<1e-10,'trace')
    distance=float(sum(abs(v))/2)
    delta=(abs(s)**2).sum(0)-(abs(t)**2).sum(0)
    number=float(abs(delta).sum()/2)
    vacuum=float(delta[0,0])
    check(abs(vacuum)<=number+1e-10 and number<=distance+1e-10,'data processing')
    return dict(vacuum=vacuum,number_tv=number,trace_distance=distance,optimal_success=(1+distance)/2)
def stats(s):
    i,j=np.indices(s.shape[1:])
    prob=(abs(s)**2).sum(0)
    return dict(energy=float((prob*(i+2*j)).sum()),vacuum=float(prob[0,0]),full=float(abs(s[0,0,0])**2))
def signed(s,x):
    b=basis(x,s.shape[1]).T
    return sum(f*(abs(b@v)**2).sum(1) for f,v in zip([1,-1,-1,1],s))
def mid(s):
    x=(np.arange(2048)-1023.5)/64
    v=signed(s,x)/64
    key=lambda k:-abs(np.cos(k*x)@v)
    opt=minimize_scalar(key,bounds=(9,10.25),method='bounded',options={'xatol':1e-12})
    # Integrate inside each bin instead of assigning grid-edge samples to a side.
    a,w=leggauss(20)
    means={}
    for h in [.1,.2,.3,.4]:
        centers=h*np.arange(-int(14/h),int(14/h)+1)
        mass=signed(s,(centers[:,None]+a*h/2).ravel()).reshape(-1,len(a))@w*h/2
        means[str(h)]=float(np.cos(10*centers)@mass)
    return dict(peak_near_10=float(opt.x),cos10=float(v@np.cos(10*x)),aligned=means)
def joint(s,n):
    x=(np.arange(n)-n//2)*20/n
    u=basis(x,s.shape[1]).T;v=basis(x,s.shape[2])
    rho=[abs(u@m@v)**2 for m in s]
    p=sum(rho);z=sum(t*w for t,w in zip(rho,[1,-1,-1,1]))
    return p*(20/n)**2,float((abs(z).sum()-abs(z.sum(1)).sum())*(20/n)**2)
def run():
    out={}
    for nx,ny in [(52,36),(68,48)]:
        s,t=[states(nx,ny,n) for n in (2,4)]
        results=dict(H2=stats(s[-1]),H4=stats(t[-1]),trace=[compare(a,b) for a,b in zip(s,t)])
        out[str(nx)]=results
        print(nx,results['trace'][-1],flush=True)
    results['midpoint']=[mid(v[4]) for v in [s,t]]
    samples={}
    for n in [256,512,1024]:
        a,x=joint(s[4],n);b,y=joint(t[4],n)
        u,_=joint(s[-1],n);v,_=joint(t[-1],n)
        samples[n]=dict(extra_l1=[x,y],position_tv=[float(abs(a-b).sum()/2),float(abs(u-v).sum()/2)])
    results['grids']=samples
    check(abs(results['H4']['vacuum']-.643656009193)<1e-9,'H4 return')
    check(abs(out['52']['trace'][-1]['trace_distance']-results['trace'][-1]['trace_distance'])<1e-5,'cutoffs')
    print(samples,flush=True)
    Path('pointer.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
