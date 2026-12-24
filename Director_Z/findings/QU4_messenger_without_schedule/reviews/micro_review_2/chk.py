import numpy as np
from math import log2,pi
r=2**-.5; I=np.eye(2); J=np.array([[0,-1],[1,0]]); S=r*np.array([[1,1],[1,-1]]); sg=np.diag([1,-1])
ex=lambda c:np.cos(c)*I+np.sin(c)*J
def kr(*a):
    o=np.eye(1)
    for x in a:o=np.kron(o,x)
    return o
P=[np.diag([1,0]),np.diag([0,1])]
print("control",np.allclose(np.linalg.matrix_power(ex(pi/4),-2),-J))
def run(U1,U2,wait=0):  # parts 1,2, path p ; one passage
    i1,i2=np.linalg.inv(U1),np.linalg.inv(U2)
    f=kr(U1,U2,I); T=kr(U1,U2,S)
    s1=kr(U1,U2,P[0])+kr(i1,U2,P[1]); s2=kr(U1,U2,P[0])+kr(U1,i2,P[1]); s4=kr(U1,S,P[0])+kr(U1,U2,P[1])
    return s4@T@s2@s1@T@np.linalg.matrix_power(f,wait)
K=-kr(J,J)
Pp,Pm=(np.eye(4)+K)/2,(np.eye(4)-K)/2
def wK(M,Pin,p,Pout):  # weight of Pout for maximally mixed state on Pin
    return np.trace(kr(Pout,I)@M@kr(Pin,P[p])@M.T)/np.trace(Pin)
for a in range(1,8):
  for b in (a,4-a,8-a):
    if 0<b<8 and a<=b:
      M=run(ex(a*pi/8),ex(b*pi/8),3)
      R=kr(np.linalg.matrix_power(ex(a*pi/8),-2),np.linalg.matrix_power(ex(b*pi/8),-2))
      ph=lambda Q:(np.trace(Q@R)/2).round(3)
      print("eigenphases/pi",a/8,b/8,"P(K=+1 after|K0=+),(|K0=-)",round(wK(M,Pp,0,Pp),3),round(wK(M,Pm,0,Pp),3),"cos rel phase K+,K-",ph(Pp),ph(Pm))
M=run(ex(pi/4),ex(pi/4))
print("start p=1: P(K=+1)",wK(M,Pp,1,Pp).round(12),wK(M,Pm,1,Pp).round(12))
G=M
for t in range(2,5):
    G=M@G; print("passes",t,"P(K=+|K0=+),(K0=-)",round(wK(G,Pp,0,Pp),6),round(wK(G,Pm,0,Pp),6))
def Sv(rho):
    w=np.linalg.eigvalsh(rho); w=w[w>1e-13]; return float(-(w*np.log2(w)).sum())
def pent(M,v):
    x=(M@np.kron(v,[1,0])).reshape(4,2); return Sv(x.T@x.conj())
best=[]
for a in np.linspace(0,pi,49):
    for b in np.linspace(0,pi,49):
        best.append((pent(M,np.kron([np.cos(a),np.sin(a)],[np.cos(b),np.sin(b)])),a,b))
print("messenger entropy over pure real products: min,max",min(best),max(best)[0])
h=lambda e:0 if e in(0,1) else -e*log2(e)-(1-e)*log2(1-e)
B=lambda e,m:(1-e)*(m-1)-h(e)-e*log2(1-2**(1-m))
for m in(2,3): print("m",m,[(e,round(B(e,m),5)) for e in(0,1e-6,.25,.5,.75,1-1e-6,1)], "m=2 diff" ,max(abs(B(e,2)-(1-h(e))) for e in np.linspace(0,1,101)))
# three walkers fixed momentum
def Uk(k): return np.diag([np.exp(-1j*k),np.exp(1j*k)])@S@sg
def three(ks,sgn):
    U=[Uk(k) for k in ks]; th=[np.arccos(np.cos(k)*r) for k in ks]
    Js=[(u-np.cos(t)*I)/np.sin(t) for u,t in zip(U,th)]
    iv=[np.linalg.inv(u) for u in U]
    vec=[]
    for j,s in zip(Js,sgn):
        w,V=np.linalg.eig(j); vec.append(V[:,np.argmin(abs(w-1j*s))])
    psi=kr(*[v.reshape(2,1) for v in vec],[[1],[0]],[[1],[0]])
    for m in(0,1):
        pr=lambda x:kr(x,I) if m==0 else kr(I,x)
        def step(A0,A1): return kr(*A0,pr(P[0]))+kr(*A1,pr(P[1]))
        T=kr(*U,pr(S)); j=m+1
        bk=lambda q,x:[x if i==q else U[i] for i in range(3)]
        psi=step(bk(j,S),U)@T@step(U,bk(j,iv[j]))@step(U,bk(0,iv[0]))@T@psi
    out={}
    for a,b in((0,1),(0,2),(1,2)):
        L=[I,I,I]; L[a]=Js[a]; L[b]=Js[b]
        KK=-kr(*L,I,I); out[(a+1,b+1)]=float(((np.vdot(psi,psi)-np.vdot(psi,KK@psi))/2).real)
    return out
for kap in(.1,.3,.5): print("kappa",kap,"kappa^4",kap**4,three([kap]*3,(1,1,1)))
print("3 parts at momentum pi",three([pi]*3,(1,1,1)),three([pi]*3,(1,-1,1)))
# ring: entries of U^-3
N=8; W=np.zeros((2*N,2*N)); C=S@sg
for x in range(N):
    for c in(0,1):
        for d in(0,1): W[2*((x+(1 if d==0 else -1))%N)+d,2*x+c]=C[d,c]
for q in(-1,-3):
    A=np.linalg.matrix_power(W,q); print("ring U^",q,"abs entries",sorted(set(abs(A).round(4).ravel())),"nonzero per row",set((abs(A)>1e-9).sum(1)))
# wide packet, max mixed parts: messenger entropy
y=-np.arange(200)
for sig in(.01,1,20):
    phi=np.exp(-(y+100)**2/(4*sig**2)).astype(complex); phi/=np.linalg.norm(phi)
    a,b=phi*np.exp(-1j*pi/2*y),phi*np.exp(1j*pi/2*y)
    rho=(np.outer(a,a.conj())+np.outer(b,b.conj()))/4
    w=np.linalg.eigvalsh(rho); w=np.append(w[w>1e-13],.5); print("packet sigma",sig,"entropy",round(float(-(w*np.log2(w)).sum()),4))
# five planes
q=np.array([5-2*bin(i).count('1') for i in range(32)]); 
for n in(4,5): print("n",n,"coinciding",[(a,b) for a in range(-n,n+1,2) for b in range(-n,n+1,2) if a<b and a!=-b and (b-a)%8==0])
