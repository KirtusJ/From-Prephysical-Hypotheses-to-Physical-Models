"""Small-grid cross-check of the optional flag argument. No clock intervention."""
from itertools import product
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm
from latch_check import build
def check(ok,name):
    if not ok: raise ArithmeticError(name)

def grid(n,dt):
    L,_=build(1,0,1/537)
    # Keep complete density blocks, including coherences inside each flag sector.
    f=np.zeros(26,dtype=int)
    for j in range(16): f[j]=2*int(j//4==3)+int(j%4==3)
    ii,jj=np.where(f[:,None]==f[None,:])
    k=26*ii+jj
    T=expm(dt*L[k,:][:,k].toarray())
    trace=(ii==jj).astype(float)
    start=(k==405).astype(complex)
    acts=(f[ii,None]==np.arange(4)).T.astype(float)
    check(abs(trace@T-trace).max()<1e-12 and trace@start==1,'trace')
    # Marginalize a complete history tree to form the two-time table.
    p=start[:,None]
    signs=np.array([[-1,-1],[ -1,1],[1,-1],[1,1]])
    for _ in range(n):
        p=((T@p)[:,:,None]*acts.T[:,None,:]).reshape(len(k),-1)
    w=trace@p
    check(abs(w.imag).max()<1e-13 and abs(w.sum()-1)<1e-12 and w.real.min()>0,'word probabilities')
    rows=np.array([np.r_[1,signs[list(word)].ravel()] for word in product(range(4),repeat=n)])
    gram=(rows.T*w.real)@rows
    # Independently ask only the desired questions, skipping intermediate checks.
    g=np.eye(1+2*n)
    single=signs[f[ii]]
    for t in range(n):
        start=T@start
        for a in range(2):
            h=2*t+a+1
            g[0,h]=g[h,0]=np.real(trace@(start*single[:,a]))
            for bit in [-1,1]:
                u=start*(single[:,a]==bit)
                for s in range(t,n):
                    for b in range(2):
                        i=2*s+b+1
                        if i<=h:continue
                        for bit2 in [-1,1]:
                            g[h,i]+=bit*bit2*np.real(trace@(u*(single[:,b]==bit2)))
                        g[i,h]=g[h,i]
                    u=T@u
    err=float(abs(g-gram).max())
    ev=np.linalg.eigvalsh(g)
    check(err<1e-11 and min(ev)>0,'pair comparison')
    return dict(n=n,dt=dt,words=len(w),smallest_word=float(min(w.real)),
       gram_order=len(g),minimum_eigenvalue=float(min(ev)),pair_error=err,gram=g.tolist())

def adverse():
    # Pure +Y, Z then X. All queried subsets look like fair independent bits.
    I=np.eye(2);Z=np.diag([1,-1]);X=np.array([[0,1],[1,0]])
    v=np.array([1,1j])/np.sqrt(2)
    records={}
    for pattern in [(Z,),(X,),(Z,X)]:
        states=[v]
        for A in pattern:states=[(I+s*A)@y/2 for y in states for s in [1,-1]]
        p=np.array([np.vdot(u,u).real for u in states])
        check(max(abs(p-1/len(p)))<1e-14,'uniform')
        if len(pattern)==2:
            r=np.stack(states)
            vals=np.linalg.eigvalsh(r@r.conj().T)
            check(np.allclose(vals,[0,0,.5,.5]),'copy rank')
            records['coherent_copy_spectrum']=vals.tolist()
    records['probabilities']=p.tolist()
    return records
if __name__=='__main__':
    table=[grid(4,125/1024),grid(4,10)]
    print([(x['minimum_eigenvalue'],x['pair_error']) for x in table])
    Path('flag_pairs.json').write_text(json.dumps(dict(tests=table,adverse=adverse()),indent=2)+'\n')
