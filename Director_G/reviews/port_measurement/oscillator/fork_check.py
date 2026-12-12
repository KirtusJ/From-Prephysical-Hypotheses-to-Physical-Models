"""Independent floating paths and PCP-OS receipt comparison. Run after fork.py."""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy.sparse import eye,diags,kron,block_diag
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv
from relative_replay import check,snapshot,settings,joint,score,loss,readout

def unitary():
    x,y=np.indices((68,48))
    D=diags((x+2*y+2*((x+y)%2)).ravel(),dtype=float)
    def mom(n):
        v=1j*np.sqrt(np.arange(1,n)/2)
        return diags([v,-v],[-1,1])
    V=2.5*kron(mom(68),eye(48))+3.2*kron(eye(68),mom(48))
    comm=float(abs(D@V-V@D).sum(axis=1).max())
    check(comm<121,'commutator')
    c=np.zeros(68*48,complex);c[0]=1
    for g,d in [(1,25/8)]+[(j/8,1/128) for j in (7,5,3,1)]:
        c=expm_multiply((-1j*d)*(D+g*V),c)
    check(abs(np.linalg.norm(c)-1)<2e-11,'plateau')
    c=c.reshape(x.shape)
    ref=np.load('evolution.npy')[-1]
    diff=float(np.linalg.norm(c-ref/np.linalg.norm(ref)))
    check(diff<121/196608,'ramp sanity')
    q=snapshot(c,1)
    i,_,j=np.indices(q.shape)
    r=loss(np.stack([(q*((i+j)%2==h)).reshape(76,-1) for h in (0,1)]))
    p=joint(r,*settings(readout(),32,0,False,7,(1,5)))
    check(score(p)>2.01936926,'score')
    return p,dict(commutator_row=comm,ket_vs_polynomial=diff,table=p.tolist(),score=score(p))

def walk(detune,a):
    N=208
    def path(n):return diags([np.ones(n-1)]*2,[-1,1])
    A=path(N)
    H=block_diag([path(10),kron(A,eye(N))+kron(eye(N),A)],format='lil')
    H[9,10]=H[10,9]=1
    H[0,0]=detune
    H=H.tocsr()
    v=np.zeros(H.shape[0],complex);v[0]=1
    H=H/(4 if detune==0 else 7)
    # Accumulate orthogonal polynomials in the complex, ungauged basis.
    ticks=np.arange(0,321,8)
    u=(ticks/4)*(4 if detune==0 else 7)
    X=np.outer(jv(0,u),v)
    b=-1j*(H@v)
    for k in range(1,721):
        coeff=2*jv(k,u)
        for i in np.flatnonzero(abs(coeff)>1e-17):X[i]+=coeff[i]*b
        v,b=b,v-2j*(H@b)
    check(max(abs(np.linalg.norm(X,axis=1)-1))<1e-11,'Chebyshev')
    prob=abs(X)**2
    done=prob[:,10:].reshape(-1,N,N)[:,2:,2:].sum((1,2))
    if detune:
        check(min(prob[:,0])>=1/3 and max(done)<=2/3,'trap')
        return dict(tick=ticks.tolist(),start=prob[:,0].tolist(),done=done.tolist())
    d=np.r_[np.arange(10),10+np.indices((N,N)).sum(0).ravel()]
    dx=np.linalg.norm(X-((-1j)**(d%4))*a[ticks]/2**50,axis=1)
    check(dx.max()<1e-10,'state path')
    return float(dx.max())

def replay():
    p,data=unitary()
    raw=json.loads(Path('fork_guest.json').read_bytes())
    check(hashlib.sha256(Path('fork_guest.c').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==raw['source'],'guest source')
    a=np.load('fork_states.npy',mmap_mode='r')
    check(a.shape==(321,43274),'grid')
    idx=np.arange(1,a.shape[1]+1)
    check([r[0] for r in raw['samples']]==list(range(0,321,2)),'sample count')
    m=0.
    for t,h,r in raw['samples']:
        v=a[t]
        check(int((idx*((v^(v>>32))&0xffffffff)).sum())%2**32==h,'fold')
        q=v[10:].reshape(208,208)[2:,2:]
        check(int((((q+2**24)>>25)**2).sum())==r,'guest squares')
        m=max(m,float(abs(((q/2**50)**2).sum()-r/2**50)))
    data.update(guest_samples=161,max_rounding=m,complex_l2=walk(0,a),trap=walk(6,a))
    P=p.reshape(4,2,2)
    rows=[]
    for t,v in enumerate(a):
        q=(v[10:].reshape(208,208)/2**50)**2
        done=float(q[2:,2:].sum());one=float(q[2:,:2].sum());two=float(q[:2,2:].sum())
        neither=float(q[:2,:2].sum()+((v[:10]/2**50)**2).sum())
        total=done+one+two+neither
        tab=(done*P+one*P.sum(2,keepdims=True)/2+two*P.sum(1,keepdims=True)/2+neither/4)/total
        s=score(tab.reshape(4,4))
        check(abs(s-done*score(p))<1e-10,'all trials')
        rows.append([t,done,one,two,neither,s])
        if t in [40,224,320]:data['table_'+str(t)]=tab.reshape(4,4).tolist()
    data.update(order=['tick','both','A_only','B_only','neither','S'],samples=rows)
    print({k:v for k,v in data.items() if isinstance(v,(int,float))},min(r[-1] for r in rows[224:]),max(data['trap']['done']))
    Path('fork_check.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':replay()
