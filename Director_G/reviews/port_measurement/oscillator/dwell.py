"""One coherent dwell meter for the returned-flag experiment."""
from latch import pairs,D,make,check,json,Path,np
from scipy.sparse import diags,bmat
from scipy.linalg import expm
from fractions import Fraction as Q
from math import factorial
from flint import arb,ctx
def dist(x):
    if isinstance(x,int):return x+10
    return 10+sum(min(i,2) for i in x)
def base():
    G=make(537,0,1,537)
    R=G[:D,:D];J=G[D:,:D]
    # A diagonal gauge makes the clock generator real on these density blocks.
    v=(-1j)**np.array([(dist(x)-dist(y))%4 for x,y in pairs])
    Z=diags(v.conj())@(R+1j*J)@diags(v)
    check(abs(Z.imag).sum()==0,'bipartite phases')
    A=Z.real.astype(np.int64).tocsr();A.eliminate_zeros()
    check(D==380 and A[-1,-1]==-4,'FF')
    return A
def tilt(w):
    A=base()
    C=diags(np.r_[np.full(D-1,1074*w,dtype=np.int64),0],dtype=np.int64)
    return bmat([[A,-C],[C,A]],format='csr')
def vectors(A):
    x=np.zeros(D,dtype=np.int64);x[-1]=1
    def size(v):return Q(sum(abs(int(y)) for y in v))
    u=A@x;u[-1]=0
    v=A@u;v[-1]=0
    w=A@v
    return dict(C1=str(size(v)/(4*1074)),C2=str((size(w)-abs(int(w[-1])))/(4*1074**2)),
                derivative=str(Q(int(w[-1]),4*1074**2)))
def small(A):
    # One sampling step of length 125/1024. A is 1074 times the generator.
    order=34
    y=[0]*D;y[-1]=1
    p=Q(1)
    x=A.tocoo()
    nz=list(zip(x.row.tolist(),x.col.tolist(),x.data.tolist()))
    for k in range(1,order+1):
        r=[0]*D
        for i,j,w in nz:r[i]+=w*y[j]
        y=r
        p+=Q(y[-1]*125**k,(1024*1074)**k*factorial(k))
    e=Q(2**(order+1),factorial(order+1))
    ctx.prec=180
    f=lambda v:arb(v.numerator)/v.denominator
    a=f(p)+arb(0,f(e))
    clean=(-arb(2000)/537).exp()
    est=a**8192
    check(est>arb('.029') and est<arb('.031'),'sampled result')
    return dict(single=str(a),all=str(est),continuous=str(clean),bias=str(est-clean),tail=str(e))
def solve():
    A=base()
    x=vectors(A);y=small(A)
    print(x,y,flush=True)
    G=A.toarray()/1074
    dt=125/1024
    B=expm(G*dt)
    check(abs(B[-1,-1]-float(arb(y['single'])))<1e-13,'step')
    a=np.zeros(D);a[-1]=1
    returns=[]
    for j in range(8192):
        a=B@a
        returns.append(float(a[-1]))
        a[-1]=0
    check(min(returns)>-1e-13 and sum(returns)<1.0000000001,'first return')
    # Scalar renewal replay from the same finite step.
    f=np.array(returns)
    renewal=np.zeros(8193);renewal[0]=1
    for j in range(1,8193):renewal[j]=renewal[:j][::-1]@f[:j]
    old=json.loads(Path('latch_check.json').read_bytes())['marker']['trajectory'][-1][1]
    check(abs(renewal[-1]-old)<1e-10,'marker comparison')
    # Two-clock representation in a symmetric density subspace.
    perm={pair:i for i,pair in enumerate(pairs)}
    flip=np.array([perm[b,a] for a,b in pairs])
    check(np.array_equal(G[flip,:][:,flip],G),'symmetry')
    ix=np.where(flip>=np.arange(D))[0]
    C=G[ix,:][:,ix].copy()
    mask=flip[ix]!=ix
    C[:,mask]+=G[ix,:][:,flip[ix[mask]]]
    diag=np.eye(len(ix));diag[-1,-1]=0
    out=[]
    for w in [0,1,2,4,8,16,32,40,64,128]:
        K=expm(10*(C+1j*w*diag))
        z=np.zeros(len(ix),complex);z[-1]=1
        samples=[]
        for n in range(101):
            samples.append([n*10,float(z[-1].real),float(z[-1].imag)])
            z=K@z
        out.append(dict(omega=w,series=samples))
        print(w,samples[-1],flush=True)
    check(abs(out[0]['series'][-1][1]-old)<1e-10,'idle')
    np.save('first_return.npy',f)
    Path('dwell.json').write_text(json.dumps(dict(norms=x,sampling=y,frequencies=out,
         sampled_return=float(renewal[-1]),first_returns=f[:8].tolist(),unreturned=float(1-sum(f))),indent=2)+'\n')
if __name__=='__main__':solve()
