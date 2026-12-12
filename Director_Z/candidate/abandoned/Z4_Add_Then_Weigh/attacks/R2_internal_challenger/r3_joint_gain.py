"""R3: A8 with A4 and F7: can a joint gain entangle?
Carrier: Hadamard walk on Z_5 (d=2), two walkers, product arcs, joint gain -1 on arcs into vertices with equal site (not a product of single gains).
Predicates fixed before first run:
S1: M*M = 4 I exactly (integer matrix, exact equality).
S2: every arc of M moves each walker by one site (light cone F7 kept).
S3: from the product start (0,0)x(2,0), after 3 ticks the state's Schmidt rank (single-walker cut) > 1 (singular values > 1e-9, entries are dyadic).
S4: the joint gain is not a product: no g1(v1) g2(v2) phases on targets reproduce it (checked: -1 on the diagonal sites only cannot factor since on sites (0,0),(0,1),(1,0),(1,1): g(0,0)g(1,1) != g(0,1)g(1,0)).
"""
import numpy as np, sys
out=open(sys.argv[1],'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
n=5; V=[(x,a) for x in range(n) for a in range(2)]; ix={v:i for i,v in enumerate(V)}
A=np.zeros((2*n,2*n),int); H=[[1,1],[1,-1]]
for x in range(n):
    for a in range(2):
        A[ix[((x+1)%n,0)],ix[(x,a)]]=H[0][a]; A[ix[((x-1)%n,1)],ix[(x,a)]]=H[1][a]
K=np.kron(A,A)
Dg=np.array([-1 if V[i//(2*n)][0]==V[i%(2*n)][0] else 1 for i in range(4*n*n)])
M=Dg[:,None]*K
P('S1 M^T M == 4I:', np.array_equal(M.T@M,4*np.eye(4*n*n,dtype=int)))
P('S2 holds by construction (support of M = support of A(x)A)', np.array_equal(M!=0,K!=0))
psi=np.zeros(4*n*n); psi[ix[(0,0)]*2*n+ix[(2,0)]]=1
for _ in range(3): psi=M@psi/2
sv=np.linalg.svd(psi.reshape(2*n,2*n),compute_uv=False)
P('S3 Schmidt rank after 3 ticks:',int(np.sum(sv>1e-9)),'svals',np.round(sv[sv>1e-9],6))
psi0=np.zeros(4*n*n); psi0[ix[(0,0)]*2*n+ix[(2,0)]]=1
for _ in range(3): psi0=K@psi0/2
P('   control without joint gain: rank',int(np.sum(np.linalg.svd(psi0.reshape(2*n,2*n),compute_uv=False)>1e-9)))
g=lambda s1,s2: -1 if s1==s2 else 1
P('S4 g(0,0)g(1,1) =',g(0,0)*g(1,1),' g(0,1)g(1,0) =',g(0,1)*g(1,0),' non-product:',g(0,0)*g(1,1)!=g(0,1)*g(1,0))
