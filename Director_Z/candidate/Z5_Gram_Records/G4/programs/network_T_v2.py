"""network_T_v2.py: corrected copy of network_T.py. Run 1 of network_T.py FAILED R1 (kept):
the unnormalised conditional state rho already has trace p(b), and corr() multiplied by p(b) again,
so every T was 1/4 of its value. The only change here is corr(): p*trace -> trace. Predicates unchanged.

G3 objection O1, network form. Director Z6, 11 December 2026.
Map cell: composition row (independent sources) and rule row first face (S4 against real rivals).

Source read: Renou et al., arXiv:2101.10873 (v-latest PDF fetched 11 Dec 2026), Supplementary
Section E: sources Phi+ x Phi+, Bob's Bell measurement phi+-, psi+- with psi+- = (|10> +- |01>)/sqrt2,
Alice Z, X, Y; Charlie D_ij=(s_i+s_j)/sqrt2, E_ij=(s_i-s_j)/sqrt2 for ij = zx, zy, xy in the order
D_zx, E_zx, D_zy, E_zy, D_xy, E_xy; functional T_b of (E3); T = sum_b T_b; ideal 6 sqrt2; real bound 7.6605 (Theorem 3, SDP, as reported by the paper).

Question: with the SAME sources and Bob's measurement (both are class steps from sharp starts),
but Alice's and Charlie's dichotomic observables restricted to what a class step on TWO vertices
followed by the end read gives (the computational basis, or an equatorial basis
cos(phi) X + sin(phi) Y with phi = 2 pi k / M; and the coarse-grained trivial observable 0), what is max T?
This does not cover reads on larger carriers (qubit plus ancilla vertices); that is left open.

Floats are used (numpy complex128); the comparison with 7.6605 is reported with the margin printed.
Predicates (written before the first run):
 R1  Control: with the paper's ideal observables, some bijection of Bob's four outcomes onto (b1,b2)
     gives T = 6 sqrt2 to 1e-12 (a numerical tolerance on an identity; the checker's formula agrees with the paper).
 R2  The restricted maximum T_M is non-decreasing along M = 4, 8, 16, 48 (nested sets).
 R3  T_M <= 6 sqrt2 + 1e-12 for every M (cannot beat the quantum maximum).
 R4  Reported, not predicated: T_M for M = 4, 6, 8, 12, 16, 24, 48, and whether each exceeds 7.6605, with margin.
"""
import numpy as np, itertools, sys
I=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.,-1]).astype(complex)
k0=np.array([1,0]); k1=np.array([0,1])
def ket(*b): 
    v=np.array([1.+0j])
    for x in b: v=np.kron(v,[k0,k1][x])
    return v
phip=(ket(0,0)+ket(1,1))/np.sqrt(2); phim=(ket(0,0)-ket(1,1))/np.sqrt(2)
psip=(ket(1,0)+ket(0,1))/np.sqrt(2); psim=(ket(1,0)-ket(0,1))/np.sqrt(2)
bell=[phip,phim,psip,psim]
# order A, B1, B2, C
Psi=np.kron(phip,phip)
def cond_AC(beta):
    P=np.kron(np.kron(I,np.outer(beta,beta.conj())),I)
    v=P@Psi; p=np.vdot(v,v).real
    M=v.reshape(2,2,2,2)  # A,B1,B2,C
    rho=np.einsum('abcd,ebcf->adef',M,M.conj()).reshape(4,4)
    return p, rho
conds=[cond_AC(b) for b in bell]
def corr(p_rho):
    p,rho=p_rho
    return np.array([[np.trace(rho@np.kron(s,t)).real for t in (X,Y,Z)] for s in (X,Y,Z)])  # vectors in (x,y,z) coords
Ks=[corr(c) for c in conds]
def Tb_coeffs(b1,b2):
    C=np.zeros((3,6)); s=lambda e:(-1)**e
    C[0,0]+=s(b2);C[0,1]+=s(b2);C[1,0]+=s(b1);C[1,1]-=s(b1)
    C[0,2]+=s(b2);C[0,3]+=s(b2);C[2,2]-=s(b1+b2);C[2,3]+=s(b1+b2)
    C[1,4]+=s(b1);C[1,5]+=s(b1);C[2,4]-=s(b1+b2);C[2,5]+=s(b1+b2)
    return C
bs=[(0,0),(0,1),(1,0),(1,1)]
def T_of(Avec,Cvec,perm):  # Avec 3x3 (rows: x, Bloch vectors), Cvec 6x3
    return sum(np.sum(Tb_coeffs(*bs[i])*(Avec@Ks[perm[i]]@Cvec.T)) for i in range(4))
ex,ey,ez=np.eye(3)  # Bloch coordinates (x,y,z)
Aid=np.array([ez,ex,ey]); r=1/np.sqrt(2)
Cid=np.array([(ez+ex)*r,(ez-ex)*r,(ez+ey)*r,(ez-ey)*r,(ex+ey)*r,(ex-ey)*r])
vals={perm:T_of(Aid,Cid,perm) for perm in itertools.permutations(range(4))}
best=max(vals,key=vals.get); R1=abs(vals[best]-6*np.sqrt(2))<1e-12
def acc(M):
    S=[ez,-ez,np.zeros(3)]+[np.array([np.cos(2*np.pi*k/M),np.sin(2*np.pi*k/M),0]) for k in range(M)]
    return np.array(S)
def Tmax(M):
    S=acc(M); top=-1e9; arg=None
    for perm in [best]:
      W=[Tb_coeffs(*bs[i]) for i in range(4)]
      for a in itertools.product(range(len(S)),repeat=3):
        A=S[list(a)]
        # linear coefficient vector for each Charlie setting z: sum_i sum_x W_i[x,z] A[x] @ K_perm(i)
        L=sum(np.einsum('xz,xk->zk',W[i],A@Ks[perm[i]]) for i in range(4))  # 6x3
        sc=L@S.T  # 6 x |S|
        t=sc.max(axis=1).sum()
        if t>top: top=t; arg=(a,sc.argmax(axis=1))
    return top,arg
f=open(sys.argv[1],'x')
f.write(f"bob bijection used (index into phi+,phi-,psi+,psi- for b=00,01,10,11): {best}  T_ideal={vals[best]!r}\n")
res={}
for M in (4,6,8,12,16,24,48):
    t,arg=Tmax(M); res[M]=t
    f.write(f"M={M:3d} Tmax={t:.12f} exceeds 7.6605: {t>7.6605} margin {t-7.6605:+.6f}  alice idx {arg[0]} charlie idx {list(arg[1])}\n"); f.flush()
R2=res[4]<=res[8]+1e-12<=res[16]+2e-12<=res[48]+3e-12
R3=all(v<=6*np.sqrt(2)+1e-12 for v in res.values())
for n,o in (("R1",R1),("R2",R2),("R3",R3)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
