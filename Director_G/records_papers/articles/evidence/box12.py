"""A twelve-dimensional interval, two weight choices and a broken premise.
All corners by forward ball products. J-symmetry removes the duplicate sector.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from polarities import check, H,Q,centers,v,cols,edges,acb_mat,acb,arb,ctx,product,np
from functools import lru_cache
ctx.prec=192
pi=arb.pi()
ii=acb(0,-1)
def adj(A):return A.transpose().conjugate()
J=acb_mat([[j*int(i==k) for k in range(4)] for i,j in enumerate([1,-1,-1,1])])
check(J*H*J==H and J*Q*J==-Q,'paired sectors')
init=acb_mat([[1,0],[1,0],[0,1],[0,1]])/arb(2).sqrt()
@lru_cache(None)
def drift(t):return (H*(ii*t/1000)).exp()
@lru_cache(None)
def pulse(m):return (H*(ii/50)+Q*(ii*pi*m/20000)).exp()
def word(i,factors):
    u=drift(0)
    end=0
    for t,delta,s in zip(centers[i],factors,[1,1,-1,1,-1,1],strict=True):
        u=pulse(s*(10000+delta))*drift(t-end-10)*u
        end=t+10
    return drift(8000-end)*u
# Negative polarity has propagator J U J. Accumulate a pair of
# prepared vectors per row and one observable per suffix.
@lru_cache(None)
def prepare(a):
    out=[]
    for i in range(8):
        u=word(i,a)
        out.append((u*init,J*u*J*init))
    return out
@lru_cache(None)
def suffix(b):
    out=[]
    for j in range(28):
        u=word(j+8,b)
        t=adj(u)*Q*u
        out.append((t/2,-J*t*J/2))
    return out
dots=np.array(v[:8],dtype=np.int64)@np.array(cols,dtype=np.int64).T
@lru_cache(None)
def packed(b):
    return [[tuple(sum((suffix(b)[j][l]*int(dots[i,j]) for j in rng),acb_mat(4,4)) for l in (0,1))
        for i in range(8)] for rng in (range(12),range(12,28))]
def compress(us,ts):
    return adj(us[0])*ts[0]*us[0]+adj(us[1])*ts[1]*us[1]
def matrices(x,exception=False):
    u=list(prepare(x[:6]))
    if exception:
        f=list(x[:6]);f[1]=-100
        u[5]=prepare(tuple(f))[5]
    p,t=[sum((compress(u[i],row[i]) for i in range(8)),acb_mat(2,2)) for row in packed(x[6:])]
    return ((6*p+t)/384,(16*p+3*t)/1056,p/48,(2*p+t)/192)
def coeff(A):
    a,b=A[0,0].real,A[1,1].real
    return (a+b)/2,A[0,1].real,-A[0,1].imag,(a-b)/2
def eig(A):
    a,x,y,z=coeff(A)
    r=(x*x+y*y+z*z).sqrt()
    return a-r,a+r
def norm(A):
    l,u=eig(A)
    return u.max(-l)
def fmt(x):return x.str(16)
def curvature():
    # Use a different step from the supplied audit. Coordinates are in 1/10000.
    step=2
    h=arb(step)/10000
    rem=pi**4*(arb(12)/100)**2/2
    e2=pi**4*h*h/12
    e3=e2/h+pi**5*h*h/6
    zero=(0,)*12
    def move(x,j,d):return x[:j]+(x[j]+d,)+x[j+1:]
    cache=lru_cache(None)(matrices)
    def second(x,j):
        return [(p+m-2*a)/(h*h) for p,m,a in zip(cache(move(x,j,step)),cache(move(x,j,-step)),cache(x))]
    for j in range(12):
        base=second(zero,j)
        cap=[eig(t)[1]+e2+rem for t in base]
        for k in range(12):
            a,b=second(move(zero,k,step),j),second(move(zero,k,-step),j)
            cap=[t+(norm((l-r)/(2*h))+e3)/100 for t,l,r in zip(cap,a,b)]
        print('curvature',j+1,*(fmt(t) for t in cap),flush=True)
        check(cap[0]<arb('-1.20') and cap[1]<arb('-1.19') and cap[2]<arb('-1.11') and cap[3]<arb('-1.11'),'two concavity tests')
    cache.cache_clear()
def corners():
    low=[arb(1) for _ in range(4)]
    ends=list(product([-100,100],repeat=6))
    for a in ends:
        for b in ends:
            scores=matrices(a+b)
            for j,M in enumerate(scores):
                low[j]=low[j].min(eig(M)[0])
    print('minimum S R A B',*(fmt(t) for t in low),flush=True)
    check(arb('.6671448442676120')<low[0]<arb('.6671448442676124'),'original minimum')
    check(low[1]>arb('.66422640') and low[2]>arb('.69915') and low[3]>arb('.63503'),'other scores')
    bad=(-100,100,-100,100,-100,-100)*2
    for exc in [False,True]:
        scores=matrices(bad,exc)
        print('P6 changed',exc,'minima',*[fmt(eig(t)[0]) for t in scores],flush=True)
        check(eig(scores[1])[0]>arb('.66361715')>arb(175)/264,'R survives')
        if not exc:check(eig(scores[0])[0]<arb('.6671448442676124'),'corner')
        # J maps the given negative-sign vector to J_+ (2,-i) / sqrt(5).
        u=acb_mat([[2],[ii]])
        probs=[(adj(u)*m*u)[0,0].real/5 for m in scores]
        print('P6 witness',*(fmt(t) for t in probs),flush=True)
        if exc:
            check(arb('.66661365712493')<probs[0]<arb('.66661365712495'),'exception')
            check(eig(scores[2])[0]>arb('.69857925') and eig(scores[3])[0]>arb('.63447752'),'P6 component minima')
            check(eig(scores[1])[0]-arb('.00073')>arb(175)/264 and eig(scores[2])[0]-arb('.00162')>arb(16727)/24000
                  and eig(scores[3])[0]-arb('.00162')>arb(5)/8,'P6 added error')
    check(low[1]-arb('.00134')>arb(175)/264 and low[2]-arb('.00219')>arb(16727)/24000
          and low[3]-arb('.00219')>arb(5)/8,'additional tolerances')
    print('PASS separate concavity of S and R, 4096 vertices and exception',flush=True)
if __name__=='__main__':
    curvature()
    corners()
