# Micro-review probe: loads qu3_check.py without running main, tests boundary cases.
src=open('/tmp/rv3/qu3_check.py').read().rsplit('main()',1)[0]
exec(src)
print('control',bound(3,2),bound(4,3),bound(5,4))
g=gates(); F3=ikron([U,U,U,E,E,E,E])
print('E4 ticks commute',[bool((F3@a==a@F3).all()) for a in g])
# solo pass
H=np.array([[1.,1.],[1.,-1.]])/math.sqrt(2); w=0
for n in (1,2,3):
  for _ in range(5):
    A,_j=random_step(n); D=2*n
    W=np.kron(H,np.eye(D))@(np.kron(np.diag([1.,0]),A)+np.kron(np.diag([0,1.]),np.eye(D)))@np.kron(H,np.eye(D))
    B=W[D:,:D]; rho=random_real_state(D); w=max(w,abs(np.trace(B@rho@B.T)-np.trace(rho@(np.eye(D)-(A+A.T)/2))/2))
print('solo pass err',w)
# P2 per (n,m): how near do random maps come
for n in (4,5):
  A=np.kron(kron(*[rot(1.0)]*n),np.eye(2)); secs=sector_projections(n); d=2**n
  for m in range(2,n+1):
    p=sum(q for s,q in secs.items() if len(set(s[:m]))==1); v=[]
    for _ in range(8):
      V=commuting_orthogonal(A,1.0); o=V@np.kron(product_state(n),random_real_state(2))@V.T
      v.append(np.trace(np.kron(p,np.eye(2))@o))
    print('P2',n,m,'bound',bound(n,m),'range',min(v),max(v))
# P6 formula against matrix, monotonic in r
for N in (3,4,5,8,9,40):
  a=np.sort(np.abs(np.angle(np.linalg.eigvals(ring_step(N))))); b=np.sort([math.acos(math.cos(2*math.pi*k/N)/math.sqrt(2)) for k in range(N)]*2)
  print('ring',N,np.abs(a-b).max(),'max phase/pi',b[-1]/math.pi)
q=math.pi/4
print('P6 pair pi/4',[(r,exact_error(q,q,r)) for r in (1,2,5,10,25,50,75,100,150,200)])
# P7 with complements computed from cdf
def p7b(r,clip):
  vals=[-math.acos(-.5/math.sqrt(2)),-q,q,math.acos(-.5/math.sqrt(2))]
  k=np.arange(r+1);c=1-2*k/r;pm=lambda t:binom.pmf(k,r,(1-math.cos(t))/2)
  x=np.floor(r*(1-np.outer(c,c))/2+1e-9)
  ag={(a,b):binom.sf(x,r,(1-math.cos(a+b))/2)@pm(b) for a in vals for b in vals}
  no={(a,b):binom.cdf(x,r,(1-math.cos(a+b))/2)@pm(b) for a in vals for b in vals} if not clip else {z:1-y for z,y in ag.items()}
  B=[]
  for a,b,e in itertools.product(vals,repeat=3):
    t=0.
    if a*b<0:t+=(pm(a)*ag[a,b]).sum()
    if a*e<0:t+=(pm(a)*no[a,b]*ag[a,e]).sum()
    if b*e<0:t+=(pm(a)*no[a,b]*no[a,e]).sum()
    B.append(t)
  return min(B),max(B)
for r in (100,400,800): print('P7',r,'as coded min/max',p7b(r,1),'cdf',p7b(r,0))
# passes needed vs s near 0
def need(a,b):
  r=8
  while exact_error(a,b,r)>1e-2: r=int(r*1.15)+1
  return r
for t in (.4,.2,.1):
  s=math.sin(t)**2; print('need same',t,'s',s,need(t,t),'vs pi/2: s',math.sin(t),need(t,math.pi/2),'vs pi-t',need(t,math.pi-t))
print('P5 edge',[(t,r,exact_error(t,t,r),6*math.exp(-r*math.sin(t)**4/18)) for t in (1e-3,math.pi-1e-3,math.pi/2) for r in (1,2,50)])
# R1: size and symmetry
def r1b(N,x0,x1,T,mode):
  Us=ring_step(N);K=(Us-Us.T)/2;w,v=np.linalg.eigh(K.T@K);J=K@v@np.diag(w**-.5)@v.T
  s=np.arange(2*N)//2;C=np.where(s[:,None]==s[None,:],-1.,1.)
  a=np.zeros(2*N);b=a.copy();a[2*x0]=1;b[2*x1+1]=1
  if mode=='spread': a[2*x0+2]=1;b[2*x1+3]=1
  psi=np.outer(a,b)
  if mode=='aligned': psi=psi-J@psi@J.T
  psi/=np.linalg.norm(psi);o=[]
  for t in range(T):
    o.append(round(float((((psi+J@psi@J.T)/2)**2).sum()),6)); psi=C*(Us@psi@Us.T)
  return o
for N in (48,120): print('R1 aligned',N,r1b(N,12,20,45,'aligned')[8:])
print('R1 spread product N=120',r1b(120,12,20,45,'spread'))
