"""Additional checks for 03 and 04. This is separate from the packed Lean simulation."""
from itertools import product
from math import cos,pi,sin,sqrt
import numpy as np
def check(ok,msg):
    if not ok: raise ArithmeticError(msg)
# Post-contact states. Include strict inequality and saturation of the trace distance.
x=np.eye(3)
def test(a,b):
    v=abs(a.conj()@b)
    u,w=abs(a[0])**2,abs(b[0])**2
    check((u-w)**2+v**2<=1+1e-13,'visibility')
    return u,w,v
check(test(x[0],x[1])==(1,0,0),'attains')
check(test(x[1],x[2])==(0,0,0),'strict')
for a,b in product(range(41),repeat=2):
    test(np.array([cos(a),sin(a)*1j,0]),np.array([cos(b),sin(b)*cos(a),sin(b)*sin(a)]))
# Explicit SWAP, cycle and its small-step root on the real marker plane normal to (1,1,1).
c=x[[1,0,2]]; e=x[[2,1,0]]; L=c@e
K=(L-L.T)/sqrt(3)
for n in (1,3,254,1024):
    t=2*pi/(3*n)
    U=x+sin(t)*K+(1-cos(t))*K@K
    w=np.linalg.matrix_power(U,n)
    check(np.max(abs(w-L))<3e-13,'cycle')
    check(np.max(abs(c@w@x[1]-e@w@x[2]))<4e-13,'common marker')
# Stinespring reset |s> -> |s>|0>, |f> -> |s>|1>.
W=np.eye(4)[:,:2]
P=np.diag([1,0]);out=np.kron(P,np.eye(2))
check(np.linalg.norm(out@W@(np.eye(2)-P),2)==1,'reset')
rot=np.array([[1,-1],[1,1]])/sqrt(2)
a=np.array([1.,0.]);b=rot@a;g=rot@b
check(np.allclose([a@P@a,b@P@b,g@P@g,(W@g)@out@(W@g)],[1,.5,0,1]),'trajectory')
print('03 PASS endpoint inequality controls, small steps and reset')
# 04. Padded site array. At time 427 no perturbation or edge reaches the inspected interval.
x=np.arange(-1200,1200)
G=np.array([(u>>(x%6))&1 for u in (38,11)])
def put(p,j,u,v):
    q=p.copy()
    for i,mask in enumerate([u,v]):
        while mask:
            q[i,1200+j]^=mask&1;mask>>=1;j+=1
        if not i:j-=u.bit_length()
    return q
def evolve(p,n):
    a,b=p
    out=[a,b]
    for _ in range(n):
        left=np.roll(b,1);right=np.roll(b,-1)
        a,b=b,(a+b+left+right+left*right)%2
        out.append(b)
    return np.array(out)
M=put(put(G,20,15,0),2,15,0)
base=evolve(M,426)
check(np.array_equal(base[6:8],M) and np.array_equal(evolve(G,6)[6:],G),'period')
for s,d,mark,extra in [(0,0,(2,15,0),(0,0)),(0,1,(-1,78,23),(64,64)),(1,0,(-5,1395,470),(98,47)),(1,1,(-5,1555,194),(42,107))]:
    p=put(put(G,20,15,0),*mark)
    a=evolve(p,426)
    b=evolve(put(p,2,1,0),240)
    check((a[0,1202],*a[[30,240],1209],*b[[30,240],1209])==(s,0,0,d,d),'reports')
    check(np.array_equal(a[:30,1205:],base[:30,1205:]) and np.array_equal(a[30:,1187:],base[30:,1187:]),'film')
    for t in (168,426):check(np.array_equal(a[t:t+2,1189:1230],M[:,1189:1230]),'register')
    for t,j in ((30,-20),(54,-32)):check(np.array_equal(a[t:t+2],put(M,j,*extra)),'pair')
    check(np.array_equal(evolve(put(G,-32,*extra),12)[12:],put(G,-38,*extra)),'shift')
    check(-26+12<-13 and 2-(-26)>24,'within block')
    print('04 PASS',s,d,mark,extra)
