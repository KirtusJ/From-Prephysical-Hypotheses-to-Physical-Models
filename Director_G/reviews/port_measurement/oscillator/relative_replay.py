"""Independent number-sector calculation after physical loss and with explicit dark masks."""
import itertools, math
from exchange import snapshot,np,check,json,Path
from evolve import basis
from scipy.special import erf
from scipy.stats import binom
from functools import lru_cache
def state():
    c=np.load('evolution.npy',allow_pickle=False)[-1]
    c=c/np.linalg.norm(c)
    q=snapshot(c,1)
    spin=(np.indices(q.shape)[0]+np.indices(q.shape)[2])%2
    mats=np.array([(q*(spin==j)).reshape(76,-1) for j in [0,1]])
    return mats
def loss(mats):
    x=mats.reshape(152,-1)
    a=x@x.conj().T
    r=np.zeros_like(a)
    for l in range(76):
        v=np.arange(l,76)
        K=np.kron(np.eye(2),np.diag(np.sqrt(binom.pmf(l,v,.2)),l))
        r+=K@a@K.T
    check(abs(np.trace(r)-1)<1e-12,'trace')
    return r
def readout():
    # Momentum after loss with the output electronics only.
    p=(np.arange(8192)-4095.5)/128
    u=basis(p,76).T*((-1j)**np.arange(76))
    return u.conj().T@(-erf(p[:,None]/np.sqrt(.02))*u)/128
@lru_cache(None)
def bank(M,minus):
    masks=np.arange(1<<M)
    count=np.array([int(m).bit_count() for m in masks])
    response=np.where(np.isin(count,minus),-1,1)
    flags=np.array([masks|(1<<j) for j in range(M)])
    photon=np.zeros(len(masks));photon[0]=1
    # Explicitly OR the independent dark mask into the photon pattern.
    dark=.01**count*.99**(M-count)
    gain=response[masks[:,None]|masks]@dark
    out=[]
    for n in range(76):
        out.append(photon@gain)
        photon=np.bincount(flags.ravel(),weights=np.tile(photon/M,M),minlength=len(masks))
    return np.diag(out)
def amp(L,phase,offset=False):
    i=np.arange(L)
    v=np.sin(np.pi*(i+1+.5*offset)/(L+1+offset))*np.exp(-1j*phase*i)
    return v/np.linalg.norm(v)
def lift(O,r):
    # Sum independent local total-energy blocks. Boundary blocks stay in the POVM.
    a=np.zeros_like(O,dtype=complex)
    mass=np.zeros(len(O))
    for E in range(len(O)+len(r)-1):
        i=np.arange(max(0,E-len(r)+1),min(E+1,len(O)))
        g=r[E-i]
        a[np.ix_(i,i)]+=g.conj()[:,None]*O[np.ix_(i,i)]*g
        mass[i]+=abs(g)**2
    check(np.max(abs(mass-1))<1e-12 and max(abs(np.linalg.eigvalsh(a)))<1+1e-11,'compressed effect')
    return a
def settings(F,L,phase,offset,M,minus):
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    spin=amp(L,phase)
    return [lift((3*X+t*Z)/np.sqrt(10),spin) for t in [1,-1]], [lift(F,amp(L,0,offset)),bank(M,minus)]
def joint(r,A,B):
    return np.array([np.trace(r@np.kron((np.eye(2)+a*u)/2,(np.eye(76)+b*v)/2)).real
                     for u in A for v in B for a in [1,-1] for b in [1,-1]]).reshape(4,4)
def score(p):
    check(p.min()>-1e-10 and max(abs(p.sum(1)-1))<1e-10,'probabilities')
    return float(np.array([1,1,1,-1])@p@np.array([1,-1,-1,1]))
def control(r,A,B):
    # Four local sign bits s,R_s,n,R_n. A sign reversal flips only the X term.
    tables={};counts=np.zeros((2,4,8),int)
    for i in range(16):
        x=np.array([(i>>k)&1 for k in range(4)])
        j=x.sum()%2
        for k in range(4):counts[j,k,np.delete(x,k)@np.array([1,2,4])]+=1
        a=A if x[0]==x[1] else [-A[1],-A[0]]
        b=[B[0] if x[2]==x[3] else -B[0],B[1]]
        tables[i]=joint(r,a,b)
    check(np.all(counts==1),'every proper triple equally distributed')
    avg=np.mean(list(tables.values()),axis=0)
    even=np.mean([v for k,v in tables.items() if k.bit_count()%2==0],axis=0)
    odd=np.mean([v for k,v in tables.items() if k.bit_count()%2],axis=0)
    check(np.max(abs(even-tables[0]))<1e-10,'ideal table under even masks')
    return dict(even=even.tolist(),odd=odd.tolist(),independent=avg.tolist(),
                S=[score(v) for v in [even,odd,avg]],triple_counts=counts.tolist())
cases=[(22,.032,True,7,(1,5)),(23,.032,True,7,(1,5)),(24,0,False,7,(1,)),
       (32,0,False,7,(1,5)),(86,0,False,7,(1,5)),(86,.0315,False,2,(1,)),(97,0,False,2,(1,)),(128,.0315,False,2,(1,))]
def run():
    mats=state()
    r=loss(mats)
    F=readout()
    out=[]
    for case in cases:
        A,B=settings(F,*case)
        p=joint(r,A,B);n=score(p)
        row=dict(case=case,table=p.tolist(),S=n)
        if case[0] in (23,32,86):row['masks']=control(r,A,B)
        print(case,n,flush=True)
        out.append(row)
    for name in ['reference_bound','banks']:
        report=json.loads(Path(name+'.json').read_text())
        for item in report['witnesses']:
            k=next(w for w in out if w['case'][0]==item['size'] and w['case'][3]==(2 if name=='reference_bound' else 7))
            lo,hi=[float(item[x].strip('[').split()[0]) for x in ['lower','upper']]
            check(lo<k['S']<hi and abs(k['S']-(lo+hi)/2)<1e-7,'comparison')
    Path('relative_replay.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
