"""O1, the conditional premise: the M = 24 network written as ONE homogeneous class step on one carrier.
Director Z6, 11 December 2026. Map cell: composition row (independent sources inside the class).

Carrier vertices: (clock c in Z_7) x (Alice setting x in 0..2) x (Charlie setting z in 0..5) x (six qubits
A, B1, B2, C, a1, a2 as bits). |V| = 7*3*6*64 = 8064. The step is
    U = sum_c |c+1 mod 7><c| (x) sum_{x,z} |x,z><x,z| (x) G_{c,x,z},
each G_{c,x,z} a product of single-qubit class gates (H, I, phase gates, all gains 24th roots of unity) and
CNOT permutations, padded with Hadamards on the ancillas a1, a2 so that EVERY block has degree 4.
Blocks: c=0 H(A) H(B2); c=1 CNOT(A->B1) CNOT(B2->C) H(a1) H(a2); c=2 V_A=H on A, V_C on C;
c=3 CNOT(B1->B2) H(a1) H(a2); c=4 H(B1) H(a1); c=5 Alice read gate G_x (x: X->H, Z->I padded by H(a1), Y->H S^dag)
times H(a2); c=6 Charlie read gate G_z (equatorial k: H diag(1, w^-k); +Z: I padded by H(a1)) times H(a2).
Start: sharp vertex (c=0, x, z, all qubits 0). End read at tick 7 (clock back at 0). Outcomes: a = (-1)^A,
b = (B1, B2) (Bell read: phi+ -> 00, psi+ -> 01, phi- -> 10, psi- -> 11, the paper's labels), c = (-1)^C.
Settings: Alice (X, Z, Y); Charlie (k22, k2, k2, k22, +Z, k18), the maximizer from network_exact.py.
Arithmetic: amplitudes are integer count vectors over the 24 exponents of w = exp(2 pi i/24); zero tests reduce
modulo Phi_24 = x^8 - x^4 + 1 (exact). The final T is converted to sympy only at the end.

Predicates (written before the first run):
 K1  U is a class step: every column and every row has exactly 4 non-zero entries, each a single root of unity
     (times 1/2), and U*U = 4 I exactly (every off-diagonal entry reduces to 0 mod Phi_24; every diagonal is 4).
 K2  Homogeneity: the state after 7 applications of the one matrix U equals the block-by-block product (same object
     by construction; checked by computing both ways from the sparse U).
 K3  For every setting pair, the outcome probabilities sum to exactly 1.
 K4  T computed from the end read equals sqrt(30 + 12 sqrt6) exactly (T^2 - 30 - 12 sqrt6 simplifies to 0 and T > 0).
 K5  Control, forced to fail: a planted variant in which Alice's Z read is the identity WITHOUT padding (degree 2
     at c = 5 for x = Z, 4 elsewhere) violates K1's row/column count.
"""
import sys, itertools, numpy as np, sympy as sp
NQ=6; A,B1,B2,C,a1,a2=range(6); L=7
H=[[0,0],[0,12]]; I1=[[0,None],[None,0]]
def phasecol(k): return [[0,(-k)%24],[0,(12-k)%24]]   # H diag(1, w^-k)
HSd=[[0,18],[0,6]]
VC=[[0,3],[0,15]]
alice=['X','Z','Y']; charlie=[('k',22),('k',2),('k',2),('k',22),('Z',None),('k',18)]
def gates_for(c,x,z,planted=False):
    """returns (list of (qubit, 2x2 exponent gate)), list of CNOT (ctrl,tgt) applied BEFORE the single-qubit gates"""
    if c==0: return [(A,H),(B2,H)],[]
    if c==1: return [(a1,H),(a2,H)],[(A,B1),(B2,C)]
    if c==2: return [(A,H),(C,VC)],[]
    if c==3: return [(a1,H),(a2,H)],[(B1,B2)]
    if c==4: return [(B1,H),(a1,H)],[]
    if c==5:
        s=alice[x]
        if s=='X': return [(A,H),(a2,H)],[]
        if s=='Y': return [(A,HSd),(a2,H)],[]
        return ([(a2,H)] if planted else [(a1,H),(a2,H)]),[]
    if c==6:
        t,k=charlie[z]
        if t=='k': return [(C,phasecol(k)),(a2,H)],[]
        return [(a1,H),(a2,H)],[]
def block_col(c,x,z,q,planted=False):
    """image of basis q under G_{c,x,z}: list of (q', exponent)"""
    sg,cn=gates_for(c,x,z,planted)
    bits=[(q>>(NQ-1-i))&1 for i in range(NQ)]
    for (ct,tg) in cn:
        if bits[ct]: bits[tg]^=1
    out=[(bits,0)]
    for (qb,G) in sg:
        new=[]
        for b,e in out:
            for o in (0,1):
                g=G[o][b[qb]]
                if g is None: continue
                nb=list(b); nb[qb]=o; new.append((nb,(e+g)%24))
        out=new
    return [(sum(bt<<(NQ-1-i) for i,bt in enumerate(b)),e) for b,e in out]
def vid(c,x,z,q): return ((c*3+x)*6+z)*64+q
N=L*3*6*64
def buildU(planted=False):
    cols={}
    for c in range(L):
        for x in range(3):
            for z in range(6):
                for q in range(64):
                    cols[vid(c,x,z,q)]=[(vid((c+1)%L,x,z,q2),e) for q2,e in block_col(c,x,z,q,planted)]
    return cols
def red(v):
    v=list(v)+[0]*(48-len(v)); v=v[:48] if len(v)>48 else v
    # reduce sum v_e x^e modulo x^8 - x^4 + 1 (x^24 = 1 first)
    w=[0]*24
    for e,cf in enumerate(v): w[e%24]+=cf
    for e in range(23,7,-1):
        cf=w[e]
        if cf: w[e]=0; w[e-4]+=cf; w[e-8]-=cf
    return w[:8]
def checkK1(cols):
    rows={}
    for j,lst in cols.items():
        if len(lst)!=4: return False,"column count"
        for r,e in lst: rows.setdefault(r,[]).append((j,e))
    if len(rows)!=N or any(len(v)!=4 for v in rows.values()): return False,"row count"
    G={}
    for r,lst in rows.items():
        for (j,ej) in lst:
            for (k,ek) in lst:
                G.setdefault((j,k),[0]*24)[(ek-ej)%24]+=1
    for (j,k),v in G.items():
        rv=red(v)
        if j==k and rv!=[4,0,0,0,0,0,0,0]: return False,"diag"
        if j!=k and any(rv): return False,"offdiag"
    return True,"ok"
cols=buildU()
k1,why=checkK1(cols)
k5_bad,why5=checkK1(buildU(planted=True)); k5=not k5_bad
def evolve(start,steps):
    st={start:np.eye(1,24,0,dtype=object)[0]}
    for _ in range(steps):
        ns={}
        for j,a in st.items():
            for r,e in cols[j]:
                ns.setdefault(r,np.zeros(24,dtype=object))
                ns[r]+=np.roll(a,e)
        st=ns
    return st
def evolve_blocks(x,z):
    st={0:np.eye(1,24,0,dtype=object)[0]}
    for c in range(L):
        ns={}
        for q,a in st.items():
            for q2,e in block_col(c,x,z,q):
                ns.setdefault(q2,np.zeros(24,dtype=object)); ns[q2]+=np.roll(a,e)
        st=ns
    return st
w=sp.exp(2*sp.pi*sp.I/24)
def absq(a):   # |sum a_e w^e|^2 as count vector
    out=[0]*24
    for e in range(24):
        if a[e]:
            for f in range(24):
                if a[f]: out[(e-f)%24]+=a[e]*a[f]
    return out
k2=True; k3=True; Tvec=[0]*24
scale=sp.Rational(1,4**L)   # each tick 1/2 in amplitude -> 1/4 in probability
for x in range(3):
    for z in range(6):
        st=evolve(vid(0,x,z,0),L); sb=evolve_blocks(x,z)
        mapped={vid(0,x,z,q):a for q,a in sb.items()}
        if set(k for k,a in st.items() if any(a))!=set(k for k,a in mapped.items() if any(a)) or any(red(list(st[k]-mapped[k]))!=[0]*8 for k in mapped): k2=False
        tot=[0]*24; S={}
        for v,a in st.items():
            q=v%64; bits=[(q>>(NQ-1-i))&1 for i in range(NQ)]
            p=absq(a); tot=[t+pp for t,pp in zip(tot,p)]
            sgn=(-1)**bits[A]*(-1)**bits[C]; b=(bits[B1],bits[B2])
            S.setdefault(b,[0]*24); S[b]=[s+sgn*pp for s,pp in zip(S[b],p)]
        if red(tot)!=[4**L,0,0,0,0,0,0,0]: k3=False
        for (b1,b2),sv in S.items():
            sg=lambda e:(-1)**e
            X_,Z_=x+1,z+1
            coef=0
            # T_b terms with (x,z) one-indexed as in (E3)
            table={(1,1):sg(b2),(1,2):sg(b2),(2,1):sg(b1),(2,2):-sg(b1),(1,3):sg(b2),(1,4):sg(b2),(3,3):-sg(b1+b2),(3,4):sg(b1+b2),
                   (2,5):sg(b1),(2,6):sg(b1),(3,5):-sg(b1+b2),(3,6):sg(b1+b2)}
            coef=table.get((X_,Z_),0)
            if coef: Tvec=[t+coef*s for t,s in zip(Tvec,sv)]
T=sp.nsimplify(sp.expand_complex(sum(c*w**e for e,c in enumerate(Tvec) if c)*scale))
k4=sp.simplify(sp.expand(T**2)-30-12*sp.sqrt(6))==0 and T>0
f=open(sys.argv[1],'x')
f.write(f"vertices={N}\nK1 detail: {why}\nK5 planted variant detail: {why5}\nT = {T}  ~ {sp.N(T,15)}\n")
for n,o in (("K1",k1),("K2",k2),("K3",k3),("K4",k4),("K5",k5)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
