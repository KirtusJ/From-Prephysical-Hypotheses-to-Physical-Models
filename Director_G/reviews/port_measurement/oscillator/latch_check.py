"""Independent 26 x 26 complex density, with optional irreversible reset marker."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import numpy as np,json
from scipy.sparse import eye,kron,csr_matrix,bmat
from scipy.sparse.linalg import expm_multiply
from evolve import check
def operators(d):
    # Pair of four-level systems ordered before the ten prep sites in reverse order.
    X=np.zeros((4,4));X[0,1]=X[1,2]=1;X+=X.T
    T=np.zeros_like(X);T[3,2]=1
    def block(t):
        return np.pad(t,((0,10),(0,10)))
    H=block(np.kron(X,np.eye(4))+np.kron(np.eye(4),X))
    for i in range(16,26):
        j=i-1 if i>16 else 0
        H[i,j]=H[j,i]=1
    H[25,25]=d
    return csr_matrix(H),[csr_matrix(block(np.kron(T,np.eye(4)))),csr_matrix(block(np.kron(np.eye(4),T)))]
def build(g,d,q):
    H,J=operators(d)
    U=eye(26)
    L=-1j*(kron(H,U)-kron(U,H.T))
    R=csr_matrix(L.shape,dtype=complex)
    for t in J:
        for j,w,mark in [(t,g,False),(t.T,q,True)]:
            P=j.T@j
            A=w*kron(j,j)
            L+=A-(w/2)*(kron(U,P)+kron(P,U))
            if mark:R+=A
    return L.tocsr(),R.tocsr()

sectors=np.zeros(26,int)
sectors[:16]=(np.arange(16)%4==3).astype(int)+(np.arange(16)//4==3)
def solve(g,d,q):
    L,_=build(g,d,q)
    x=np.zeros(676);x[-1]=1
    a=expm_multiply(L,x,start=0,stop=80,num=81).reshape(-1,26,26)
    check(abs(a-a.conj().transpose(0,2,1)).max()<1e-11 and np.linalg.eigvalsh(a).min()>-1e-11,'density')
    p=np.diagonal(a.real,axis1=1,axis2=2)
    check(abs(p.sum(1)-1).max()<1e-11,'probability')
    return np.stack([p[:,sectors==j].sum(1) for j in range(3)],axis=1)
def marker():
    r=537
    L,R=build(1,0,1/r)
    w=np.array([r**int(j) for j in sectors],float)
    w/=w.sum()
    check(np.linalg.norm(L@np.diag(w).ravel())<1e-13,'stationary')
    start=np.zeros(676);start[27*15]=1
    # Tally the first return jump. Subsequent transitions keep the marker set.
    joint=bmat([[L-R,None],[R,L]],format='csr')
    ts=np.arange(0,1001,10)
    b=expm_multiply(joint,np.r_[start,start*0],start=0,stop=1000,num=101)
    c=expm_multiply(L,start,start=0,stop=1000,num=101)
    check(np.max(abs(b[:,:676]+b[:,676:]-c))<2e-11,'marker leaves clock unchanged')
    flagged=c[:,27*15].real
    clean=b[:,27*15].real
    check(abs(clean-np.exp(-2*ts/r)).max()<2e-11 and min(flagged)>=2-1/w[15]-1e-11,'reset')
    return dict(r=r,mass=w[15],min_conditional=2-1/w[15],
       trajectory=np.stack([ts,flagged,clean,flagged-clean],axis=1).tolist())
def run():
    z=json.loads(Path('latch_cert.json').read_bytes());u=z['unit']
    native=json.loads(Path('latch_guest.json').read_bytes())
    check(sha256(Path('latch_guest.c').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==native['source'],'source')
    check(len(native['samples'])==405,'count')
    stats=[];used=0
    for row in z['rows']:
        g,d,q=[row[k] for k in ('g','d','q')]
        p=solve(g,d,q)
        dx=abs(p[:,2]-np.array(row['table'])[:,1]/u)
        check(len(p)==len(row['table'])==81 and all(i==t and dx[i]<=e/u+1e-12 for i,(t,n,e) in enumerate(row['table'])),'agreement')
        err=None
        if not d:
            b=[a[2:] for a in native['samples'] if a[:2]==[g,q]]
            check(len(b)==len(p) and all(t==i and m==row['table'][i][1] for i,(t,x,y,m) in enumerate(b)),'guest')
            used+=len(b)
            err=float(abs(p-np.array(b)[:,1:]/u).max())
            check(err<1e-10,'components')
        stats.append(dict(g=g,d=d,q=q,max_error=float(max(dx)),guest_max=err,P=p.tolist()))
    check(used==405,'guest coverage')
    report=marker()
    print(used,max(x['max_error'] for x in stats),report['mass'],report['min_conditional'],report['trajectory'][-1],flush=True)
    mean=json.loads(Path('latch_mean.json').read_bytes())
    target=next(x for x in mean if x['g']==1 and x['shift']==6)
    check(Q(target['mean'])>1362956258615105000 and Q(target['trace_bound'])<1401897866004110000,'Lean inputs')
    Path('latch_check.json').write_text(json.dumps(dict(runs=stats,marker=report),indent=2)+'\n')
if __name__=='__main__':run()
