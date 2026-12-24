import sys, math, itertools, numpy as np
sys.path.insert(0,'/tmp/rw2'); sys.dont_write_bytecode=True
import qu4_check as q
S,E,J=q.S,q.E,q.J
R=np.array([[1,-1],[1,1]]); print('control sqrt2^3*cube /2 =',(R@R@R//2).tolist(),'(times 2^-1/2)')
# n=2 far upstream vs site 0, all q
for d in (0,1,7,200,1001):
    st=np.kron(np.eye(4,dtype=int),np.kron([[1],[0]],E))   # q arbitrary
    M=q.passage(2,(d,),extra=3,start=st); one=np.eye(16,dtype=int)
    print('n=2 delay',d,'mis',max(int(abs((one-q.Kop(2,1))@m).max()) for m in M),'nonzero',all(abs(m).max()>0 for m in M))
# n=4
for sites in ((1,1,1),(1,1,2),(4,4,4),(1,2,4),(0,1,3)):
    G=q.gate(4,sites);d=128
    print('n=4 gate',sites,sorted(set(np.unique(G).tolist())),bool((abs(G).sum(0)==d).all() and (abs(G).sum(1)==d).all() and (G.T@G==d*np.eye(1024,dtype=int)).all()))
for dl in ((0,0,0),(0,0,1),(2,1,0),(0,3,1)):
    M=q.passage(4,dl,extra=2); one=np.eye(1024,dtype=int)
    X=M[0].astype(float); X/=math.sqrt((X**2).sum()); X=X.reshape(16,64,16)
    print('n=4 delays',dl,'mis',max(int(abs((one-q.Kop(4,j))@m).max()) for m in M for j in (1,2,3)),'S(F)',q.entropy(np.einsum('iaj,ibj->ab',X,X)))
for dl in ((0,0),(0,1),(2,0)):
    X=q.passage(3,dl)[0].astype(float); X/=math.sqrt((X**2).sum()); X=X.reshape(8,16,8); print('n=3 S(F)',dl,q.entropy(np.einsum('iaj,ibj->ab',X,X)))
# kappa bound: exact supremum by mode, and ring N=4 at k=pi/2, N=3
th=lambda k: math.acos(math.cos(k)/math.sqrt(2))
def sup(kap):
    ks=np.linspace(0,kap,400); t=np.array([th(k) for k in ks]); a=np.cos(t[:,None]+t)**2; b=np.sin(t[:,None]-t)**2
    return a.max(),b.max()
for kap in [2*math.pi*m/64 for m in range(1,7)]+[1.,1.5,math.pi/2]:
    a,b=sup(kap); print('kappa %.4f sup K+ %.6f sup K- %.6f k^4 %.6f ratio %.3f'%(kap,a,b,kap**4,max(a,b)/kap**4))
for N,ms in ((3,(0,1)),(4,(0,1)),(64,(16,))):
    Us=q.ring(N,2)/math.sqrt(2); Jr=q.polar(Us)
    for m in ms: print('ring',N,'m',m,'kappa',round(2*math.pi*m/N,4),'worst',max(q.walkers(N,q.low_state(N,m,i%2),Us,Jr) for i in range(200)))
# P3: replicate the maps with the program's stream, split the two families
q.rng=np.random.default_rng(q.SEED)
for f in (q.e3,q.p2): f()
K=-np.kron(J,J).astype(float);Pm,Pp=(np.eye(4)-K)/2,(np.eye(4)+K)/2;X4=np.roll(np.eye(4),1,axis=0);f1=np.diag([0.,1,0,0])
good=(np.kron(np.eye(4),np.eye(4)-f1)+np.kron(np.kron(E,np.diag([1.,-1.])),f1))@(np.kron(Pp,np.eye(4))+np.kron(Pm,X4))
rec=[]
for i in range(400):
    g=q.rng.normal(size=(16,16));g=g-g.T
    V=q.expm(g) if i<200 else q.expm(q.rng.uniform(0,.12)*g)@good
    f0=q.rng.normal(size=4);f0/=np.linalg.norm(f0)
    if i>=200:f0=np.eye(4)[0]
    o=(V@np.kron(np.eye(4)/4,np.outer(f0,f0))@V.T).reshape(4,4,4,4)
    e=np.trace(Pm@np.einsum('iaja->ij',o)); rec.append((e,q.entropy(np.einsum('iaib->ab',o))))
for nm,r in (('random',rec[:200]),('near-aligning',rec[200:])):
    e=np.array([x[0] for x in r]); s=np.array([x[1] for x in r]); rhs=np.array([1-x-q.h(x) for x in e])
    print(nm,'eps',e.min(),e.max(),'rhs>0:',int((rhs>0).sum()),'max rhs',rhs.max(),'least margin',(s-rhs).min(),'sharper 1-h margin',min(a-(1-q.h(x)) for a,x in zip(s,e)))
lo,hi=1e-6,.5
for _ in range(60):
    mid=(lo+hi)/2; lo,hi=(mid,hi) if 1-mid-q.h(mid)>0 else (lo,mid)
print('rhs zero at eps',lo)
for e in (0,1e-12,1e-6,1e-3,.5,.999,1-1e-6,1): print('eps',e,'stated',1-e-q.h(e),'1-h',1-q.h(e))
