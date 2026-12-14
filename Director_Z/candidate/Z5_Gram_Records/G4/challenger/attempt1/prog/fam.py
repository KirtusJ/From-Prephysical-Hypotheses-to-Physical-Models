"""Family scan, predicates fixed before first run:
F0 (cross-check) numpy code on the claim configuration (H on A, V on C, Alice X,Z,Y, M=24) gives
   sqrt(30+12 sqrt6) within 1e-12 (float check only; exact value established in t24.py).
F1 For M given (argv[2]): every family instance qualifies (U unitary checked per instance, count reported);
   max T over (U1 on A, U2 on C, Alice 3 obs from {+-Z,0,eq k}, Charlie 6 obs optimized per z) <= 7.656854+1e-9.
F2 Report the maximizer; exact recheck done separately in sympy.
Family: U mod global phase = [[1,a],[b,-a b]]/sqrt2 (a,b M-th roots) or [[1,0],[0,a]] or [[0,1],[a,0]].
"""
import numpy as np, sys, itertools
M=int(sys.argv[2]); out=open(sys.argv[1],'x')
def pr(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]).astype(complex);I2=np.eye(2)
S=[X,Y,Z]
def k(*m):
    r=m[0]
    for q in m[1:]: r=np.kron(r,q)
    return r
e=np.eye(4); phip=(e[0]+e[3])/np.sqrt(2)
bell={(0,0):(e[0]+e[3])/np.sqrt(2),(0,1):(e[2]+e[1])/np.sqrt(2),(1,0):(e[0]-e[3])/np.sqrt(2),(1,1):(e[2]-e[1])/np.sqrt(2)}
coefT={(1,1):lambda b1,b2:(-1)**b2,(1,2):lambda b1,b2:(-1)**b2,(2,1):lambda b1,b2:(-1)**b1,(2,2):lambda b1,b2:-(-1)**b1,
 (1,3):lambda b1,b2:(-1)**b2,(1,4):lambda b1,b2:(-1)**b2,(3,3):lambda b1,b2:-(-1)**(b1+b2),(3,4):lambda b1,b2:(-1)**(b1+b2),
 (2,5):lambda b1,b2:(-1)**b1,(2,6):lambda b1,b2:(-1)**b1,(3,5):lambda b1,b2:-(-1)**(b1+b2),(3,6):lambda b1,b2:(-1)**(b1+b2)}
def W(U1,U2):
    s1=k(U1,I2)@phip; s2=k(I2,U2)@phip; psi=np.kron(s1,s2).reshape(2,4,2)
    Tb={}
    for b,v in bell.items():
        w=np.einsum('abc,b->ac',psi,v.conj()).reshape(4)  # (bra v) on B
        rho=np.outer(w,w.conj())
        Tb[b]=np.array([[np.trace(rho@k(S[i],S[j])).real for j in range(3)] for i in range(3)])
    Wm=np.zeros((3,6,3,3))
    for (x,z),f in coefT.items():
        Wm[x-1,z-1]=sum(f(*b)*Tb[b] for b in Tb)
    return Wm
def opts(M):
    o=[[0,0,1],[0,0,-1],[0,0,0]]+[[np.cos(2*np.pi*q/M),np.sin(2*np.pi*q/M),0] for q in range(M)]
    return np.array(o)  # Pauli coords (x,y,z)
def Tmax(Wm,Aopts,Copts):
    K=len(Aopts)
    # g[a1,a2,a3,z,j]
    G=[np.einsum('ai,zij->azj',Aopts,Wm[x]) for x in range(3)]
    g=G[0][:,None,None]+G[1][None,:,None]+G[2][None,None,:]
    v=np.einsum('...zj,cj->...zc',g,Copts).max(-1).sum(-1)
    idx=np.unravel_index(np.argmax(v),v.shape)
    return v[idx],idx
r=np.exp(2j*np.pi/M)
Us=[]
for a in range(M):
    for b in range(M):
        A_,B_=r**a,r**b; Us.append((f'H{a},{b}',np.array([[1,A_],[B_,-A_*B_]])/np.sqrt(2)))
    Us.append((f'D{a}',np.diag([1,r**a]))); Us.append((f'P{a}',np.array([[0,1],[r**a,0]])))
q=sum(np.allclose(U@U.conj().T,I2) for _,U in Us); pr('M',M,'instances',len(Us),'unitary',q)
w24=np.exp(2j*np.pi/24); H=np.array([[1,1],[1,-1]])/np.sqrt(2); V=np.array([[1,w24**3],[1,w24**15]])/np.sqrt(2)
Wc=W(H,V); o24=opts(24); A=np.array([[1,0,0],[0,0,1],[0,1,0]],float)
gz=np.einsum('xi,xzij->zj',A,Wc); t=np.einsum('zj,cj->zc',gz,o24).max(-1).sum()
pr('F0',t,abs(t-np.sqrt(30+12*np.sqrt(6)))<1e-12 and 'PASS' or 'FAIL')
O=opts(M); best=(-9,None); Ws=[(n,W(U,np.eye(2))) for n,U in Us]
vals=[]
for (n1,U1) in Us:
    for (n2,U2) in Us:
        v,idx=Tmax(W(U1,U2),O,O); vals.append(v)
        if v>best[0]: best=(v,(n1,n2,idx))
vals=np.array(vals)
pr('F1 max',repr(best[0]),best[1],'bound 2+4sqrt2=',2+4*np.sqrt(2),'PASS' if best[0]<=7.656854+1e-9 else 'FAIL')
pr('pairs',len(vals),'count >7.6605:',int((vals>7.6605).sum()),'top distinct values',np.unique(np.round(vals,9))[-4:])
out.close()
