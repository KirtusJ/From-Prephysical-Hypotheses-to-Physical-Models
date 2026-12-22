"""Micro-review of QU1 boundary cases. Predicates fixed before first run:
C0  control: Z4 triangle, gain i on one edge: H_e = {1,-1}.
B1  m=1 under (H): for every connected simple graph on 3..6 vertices with m=1 at some parity
    (from some base vertex), H_e is trivial for any gains (graph is a tree/star) -> (H) forces m>=2.
B2  S3 2-dim irrep rho, gains reflections on K4 4-cycle, H_e = A3: rho|H_e reducible, chi real on H_e,
    yet FS average nu = 0  -> 'nu=0 iff chi non-real' needs irreducibility; dim_R W < d^2.
B3  C4 x C4 (tensor product): disconnected; base component reaches V_k1 x V_k2 at each fixed parity (4 pairs).
B4  Prop 3 wording: complex factor with N=1, real factor N=2: K_AB vs K_A K_B.
B5  Prop 5 example: q(+)=4, q(-)=0, product tests agree (random real a,b, seed 20261222).
Exact integer arithmetic throughout. Failures are printed and kept.
"""
import itertools, random, sys
import networkx as nx
random.seed(20261222)
def mm(A,B):
    n=len(A); return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)) for i in range(n))
def inv_unitary_int(A):  # for permutation/orthogonal integer or Gaussian matrices: conj transpose
    n=len(A); return tuple(tuple(complex(A[j][i]).conjugate() if isinstance(A[j][i],complex) else A[j][i] for j in range(n)) for i in range(n))
def He(G, gain, x, mul, inv, one):
    # states (v, g, parity); closure by BFS over finite group
    seen={(x,one,0)}; st=[(x,one,0)]
    while st:
        v,g,p=st.pop()
        for u in G[v]:
            e=gain.get((v,u)); e = e if e is not None else inv(gain[(u,v)])
            s=(u,mul(g,e),1-p)
            if s not in seen: seen.add(s); st.append(s)
    return {g for (v,g,p) in seen if v==x and p==0}, seen
res={}
# C0
Zmul=lambda a,b:(a+b)%4; Zinv=lambda a:(-a)%4
T=nx.cycle_graph(3); gain={(u,v):0 for u,v in T.edges()}; gain[(0,1)]=1
h,_=He(T,gain,0,Zmul,Zinv,0); res['C0']=(sorted(h), sorted(h)==[0,2]); print('C0 H_e (Z4 exponents of i):',sorted(h),'PASS' if sorted(h)==[0,2] else 'FAIL')
# B1
bad=0; cnt=0
for n in range(3,7):
    for G in nx.graph_atlas_g():
        if G.number_of_nodes()!=n or not nx.is_connected(G): continue
        for x in G:
            for p in (0,1):
                reach={v for v in G if any(nx.has_path(G,x,v) for _ in [0])}
                # vertices reached at parity p for large k
                if nx.is_bipartite(G):
                    col=nx.bipartite.color(G); Vk=[v for v in G if (col[v]!=col[x])==bool(p)]
                else: Vk=list(G)
                if len(Vk)==1:
                    cnt+=1
                    if not nx.is_tree(G): bad+=1
print('B1 m=1 cases:',cnt,'non-tree among them:',bad,'PASS' if bad==0 else 'FAIL')
# B2
I2=((1,0),(0,1)); R=((0,-1),(1,-1)); s=((0,1),(1,0))
def minv(A):  # integer det +-1 2x2
    a,b=A[0];c,d=A[1];D=a*d-b*c; return ((d*D,-b*D),(-c*D,a*D))
s2=mm(R,s)
K4=nx.complete_graph(4); gain={}
for (u,v) in K4.edges(): gain[(u,v)]=s
gain[(0,1)]=s; gain[(1,2)]=s2; gain[(2,3)]=s; gain[(0,3)]=s2
h,_=He(K4,gain,0,mm,minv,I2)
chi=lambda A:A[0][0]+A[1][1]
nu_num=sum(chi(mm(g,g)) for g in h); vals=sorted(chi(g) for g in h)
W=[[g[0][0],g[0][1],g[1][0],g[1][1]] for g in h]
import sympy; rk=sympy.Matrix(W).rank()
print('B2 |H_e|=',len(h),'chi on H_e',vals,'sum chi(h^2)=',nu_num,'dim_R W=',rk,'d^2=4',
      'PASS(counterexample present)' if (nu_num==0 and all(isinstance(v,int) for v in vals) and rk<4) else 'FAIL')
# B3
C=nx.cycle_graph(4); P=nx.tensor_product(C,C)
comp=nx.node_connected_component(P,(0,0))
reach={0:set(),1:set()}
for k in (10,11):
    A=nx.to_numpy_array(P,nodelist=list(P)); import numpy as np
    Ak=np.linalg.matrix_power(A.astype(np.int64),k); i=list(P).index((0,0))
    reach[k%2]={list(P)[j] for j in range(len(P)) if Ak[i,j]>0}
print('B3 components:',nx.number_connected_components(P),'base comp size',len(comp),'even:',sorted(reach[0]),'odd:',sorted(reach[1]))
# B4
N1,N2=1,2; KAB=(N1*N2)**2; KA=N1**2; KB=N2*(N2+1)//2
print('B4 complex N=1 x real N=2: K_AB=',KAB,'K_A K_B=',KA*KB,'equal' if KAB==KA*KB else 'NOT equal (wording "one factor has N=1" false here)')
# B5
def vec(pairs):
    v=[0]*4
    for (i,j),c in pairs: v[2*i+j]+=c
    return v
for sg in (1,-1):
    u0=vec([((0,0),1),((1,1),sg)]); u1=vec([((0,1),1),((1,0),-sg)])
    q=lambda t:sum(sum(a*b for a,b in zip(t,u))**2 for u in (u0,u1))
    t=vec([((0,0),1),((1,1),1)])
    agree=[]; random.seed(20261222)
    for _ in range(200):
        a=[random.randint(-9,9) for _ in range(2)]; b=[random.randint(-9,9) for _ in range(2)]
        agree.append(q([a[i]*b[j] for i in range(2) for j in range(2)]))
    res[sg]=(q(t),agree)
print('B5 q(+;T)=',res[1][0],'q(-;T)=',res[-1][0],'product tests agree:',res[1][1]==res[-1][1])
