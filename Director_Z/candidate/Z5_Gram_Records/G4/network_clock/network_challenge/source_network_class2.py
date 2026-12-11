"""network_class2.py: follow-up to network_class.py (run cls_run1: C1 FAILED, kept; the checker required degree 4,
but V of degree 1 gives a source step of degree 2). Changes: (a) C1 now asks for SOME degree d in {2,4} with
sqrt(d) X unit-modulus-or-zero, every row and column with d non-zeros, and X*X = I; (b) M is the first argument;
(c) Alice and Charlie rotations are deduplicated by the effective observable SET {V^dag s V} = O^T.S (the value depends only on that
set), which is exact as a reduction; (d) control C2 unchanged. C3, C4 as before; C4 exact check is in a separate program.

O1 network form, third check: single class steps only. Director Z6, 11 December 2026. Map cell: composition row.
Setting (all class steps, sharp starts, M-th-root gains):
 - Source 1 on (A,B1) and source 2 on (B2,C): the class step X = (V (x) I)(B) with B = CNOT (H (x) I) a degree-2
   step whose columns are Bell states, and V a 2-vertex class step (degree 1 or 2). Its column from a sharp start
   is (V (x) I) Phi+-type. Source 2 likewise with V' on C. (Predicate C1 checks X is a class step.)
 - Bob: the Bell read, a class step then the end read (as in the paper).
 - Alice and Charlie: a 2-vertex class step then the end read: observables +-Z, cos(phi)X + sin(phi)Y, phi = 2 pi k/M,
   and the trivial observable 0 (coarse-graining).
T is computed from the conditional correlation matrices (V_A (x) V_C) applied, i.e. K_b -> O_A^T K_b O_C, which
the program does NOT assume: it recomputes K_b from the full 16-dimensional state for each (V_A, V_C).
Floats (numpy); the final best configuration is re-evaluated exactly in sympy (predicate C4).
Predicates (before the first run):
 C1  every source step X used is a class step: entries of modulus 1/2 (times 2: unit) or 0... i.e. 2X has unit-modulus
     entries and (2X)*(2X) = 4I, checked for each V used.
 C2  control: V_A = V_C = I reproduces network_T_v2's M=8 value 4 + 2 sqrt2 to 1e-9.
 C3  reported: max T over all V_A, V_C (degree 1 and 2, 8th roots) and all M=8 observables, and whether > 7.6605.
 C4  if C3 exceeds 7.6605, the maximizing configuration is re-evaluated in exact arithmetic (sympy, 8th roots)
     and the exact value is printed with its decimal; C4 passes if exact and float agree to 1e-9.
"""
import numpy as np, itertools, sys, sympy as sp
M=int(sys.argv[2]); w=np.exp(2j*np.pi/M)
I2=np.eye(2); Xp=np.array([[0,1],[1,0]],complex); Yp=np.array([[0,-1j],[1j,0]]); Zp=np.diag([1.,-1]).astype(complex)
def cls2():
    out=[]
    for e in itertools.product(range(M),repeat=4):
        V=np.array([[w**e[0],w**e[1]],[w**e[2],w**e[3]]])
        if np.allclose(V.conj().T@V,2*I2): out.append((('d2',e),V/np.sqrt(2)))
    for p in (0,1):
        for e in itertools.product(range(M),repeat=2):
            V=np.diag([w**e[0],w**e[1]]) if p==0 else np.array([[0,w**e[0]],[w**e[1],0]])
            out.append((('d1',p,e),V))
    return out
Vs=cls2()
# dedupe by the rotation they induce (Bloch action)
def bloch(V): return np.array([[0.5*np.trace(s@V@t@V.conj().T).real for t in (Xp,Yp,Zp)] for s in (Xp,Yp,Zp)])
rots={}
for lab,V in Vs:
    k=tuple(np.round(bloch(V),9).ravel())
    rots.setdefault(k,(lab,V))
rlist=list(rots.values())
CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex); H=np.array([[1,1],[1,-1]])/np.sqrt(2)
B=CNOT@np.kron(H,I2)
c1=True
for lab,V in rlist:
    X0=np.kron(V,I2)@B; ok=False
    for d in (2,4):
        Y=np.sqrt(d)*X0; nz=np.abs(Y)>1e-9
        if np.allclose(np.abs(Y[nz]),1) and all(nz.sum(0)==d) and all(nz.sum(1)==d) and np.allclose(X0.conj().T@X0,np.eye(4)): ok=True
    if not ok: c1=False
phip=B[:,0]  # B|00> = Phi+
k0=np.array([1,0]);k1=np.array([0,1])
def kt(*b):
    v=np.array([1.+0j])
    for x in b: v=np.kron(v,[k0,k1][x])
    return v
bell=[(kt(0,0)+kt(1,1))/np.sqrt(2),(kt(0,0)-kt(1,1))/np.sqrt(2),(kt(1,0)+kt(0,1))/np.sqrt(2),(kt(1,0)-kt(0,1))/np.sqrt(2)]
perm=(0,2,1,3)
def Tb_coeffs(b1,b2):
    C=np.zeros((3,6)); s=lambda e:(-1)**e
    C[0,0]+=s(b2);C[0,1]+=s(b2);C[1,0]+=s(b1);C[1,1]-=s(b1)
    C[0,2]+=s(b2);C[0,3]+=s(b2);C[2,2]-=s(b1+b2);C[2,3]+=s(b1+b2)
    C[1,4]+=s(b1);C[1,5]+=s(b1);C[2,4]-=s(b1+b2);C[2,5]+=s(b1+b2)
    return C
bs=[(0,0),(0,1),(1,0),(1,1)]; Wc=[Tb_coeffs(*b) for b in bs]
def Ks_for(VA,VC):
    Psi=np.kron(np.kron(VA,I2)@phip, np.kron(I2,VC)@phip)
    out=[]
    for beta in bell:
        P=np.kron(np.kron(I2,np.outer(beta,beta.conj())),I2); v=P@Psi
        Mv=v.reshape(2,2,2,2); rho=np.einsum('abcd,ebcf->adef',Mv,Mv.conj()).reshape(4,4)
        out.append(np.array([[np.trace(rho@np.kron(s,t)).real for t in (Xp,Yp,Zp)] for s in (Xp,Yp,Zp)]))
    return out
S=np.array([[0,0,1.],[0,0,-1.],[0,0,0]]+[[np.cos(2*np.pi*k/M),np.sin(2*np.pi*k/M),0] for k in range(M)])
m=len(S)
def Tmax_for(Ks):
    Cx=np.zeros((3,m,6,3))
    for x in range(3):
        for i in range(4):
            Cx[x]+=np.einsum('z,ak->azk',Wc[i][x],S@Ks[perm[i]])
    L=Cx[0][:,None,None]+Cx[1][None,:,None]+Cx[2][None,None,:]   # m,m,m,6,3
    sc=np.einsum('abczk,sk->abczs',L,S).max(axis=-1).sum(axis=-1)
    idx=np.unravel_index(sc.argmax(),sc.shape)
    return sc.max(), idx
f=open(sys.argv[1],'x')
f.write(f"class 2-vertex steps at M={M}: {len(Vs)}; distinct Bloch rotations: {len(rlist)}\nC1 {'PASS' if c1 else 'FAIL'}\n"); f.flush()
t0,_=Tmax_for(Ks_for(I2,I2)); c2=abs(t0-(4+2*np.sqrt(2)))<1e-9
f.write(f"identity value {t0:.12f}\nC2 {'PASS' if c2 else 'FAIL'}\n"); f.flush()
def setkey(V):
    O=bloch(V); return frozenset(tuple(np.round(O.T@v,9)+0.0) for v in S)
reps={}
for lab,V in rlist: reps.setdefault(setkey(V),(lab,V))
rlist=list(reps.values())
f.write(f"distinct rotated observable sets: {len(rlist)}\n"); f.flush()
best=(-1,None)
for ia,(la,VA) in enumerate(rlist):
    for ic,(lc,VC) in enumerate(rlist):
        t,idx=Tmax_for(Ks_for(VA,VC))
        if t>best[0]+1e-12: best=(t,(la,lc,idx))
f.write(f"pairs searched: {len(rlist)**2}\nbest T = {best[0]:.12f}  exceeds 7.6605: {best[0]>7.6605} margin {best[0]-7.6605:+.6f}\nconfig: VA={best[1][0]} VC={best[1][1]} alice idx={tuple(int(i) for i in best[1][2])}\n")
f.close(); print(open(sys.argv[1]).read())

