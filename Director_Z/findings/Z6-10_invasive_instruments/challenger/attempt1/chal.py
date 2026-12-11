"""Challenger for Theorems A (count) and B (square). Exact arithmetic (sympy, Gaussian gains).
Predicates (fixed before first run; failures kept):
P0 control: H*H == 2I for H=[[1,1],[1,-1]].
P6 every square matrix (n=2,3) with entries in {0,1,-1,i,-i} and A*A = dI (some d>=1)
   has exactly d nonzeros in every column and every row. Count qualifying matrices.
P1 joint path count ending at walker vertex v (register summed) = prod of instrument degrees
   x walker path count, for walkers d=2 on Z_4,Z_5, d=3 on Z_4, d=4 on Z_5, instruments between ticks,
   instruments with per-x random class coins of degree 2 (register size 2 or 4), including two
   instruments at the same tick on two registers, and (x,c)-controlled instruments.
P2 count law of register R1 with another walker-controlled instrument on a distinct register R2
   = deg(R2) x law without it (uniform factor).
P3 (scope probe) a second walker-controlled instrument acting on the SAME register leaves R1's count
   law unchanged up to a uniform factor. Expected to FAIL; a failure shows a needed hypothesis.
P4 Theorem B formula rho' = sum <C_y r0|C_x r0> P_x rho P_y equals partial trace of W(rho x |r0><r0|)W*.
P5 Theorem B iff: rho' == d_r rho  <=>  C_x r0 == C_y r0 for all x,y with P_x rho P_y != 0;
   over all degree-2 Gaussian-gain class coins on a 2-state register (enumerated, hypothesis tested).
P7 P5 with a normalised superposed start r0=(1,1)/sqrt2 (outside the stated sharp start).
P8 (scope probe) instrument controlled on (x,c): the x-only formula of P4 equals the true rho'. Expected FAIL.
P9 (scope probe) rho taken as the walker's reduced state when walker is entangled with an earlier register:
   formula of P4 applied to reduced rho equals reduced state of the full computation.
"""
import itertools, random, sys, os
import sympy as sp
from sympy import I, Matrix, eye, zeros, sqrt, simplify
OUT='result_chal.txt'
if os.path.exists(OUT): sys.exit('refuse to overwrite '+OUT)
random.seed(20261211)
res=[]
def rec(name,ok,info=''):
    res.append(f"{name}: {'PASS' if ok else 'FAIL'} {info}"); print(res[-1])
G=[1,-1,I,-I]
# P0
H=Matrix([[1,1],[1,-1]]); rec('P0',H.H*H==2*eye(2),str(H.H*H))
# P6 (Gaussian ints as integer pairs, exact)
U=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
q=0;bad=0
for n in (2,3):
    for ent in itertools.product(U,repeat=n*n):
        A=[ent[i*n:(i+1)*n] for i in range(n)]
        M=[[ (sum(cm(cj(A[k][i]),A[k][j])[0] for k in range(n)), sum(cm(cj(A[k][i]),A[k][j])[1] for k in range(n))) for j in range(n)] for i in range(n)]
        d=M[0][0][0]
        if d==0 or any(M[i][j]!=((d,0) if i==j else (0,0)) for i in range(n) for j in range(n)): continue
        q+=1
        if any(sum(1 for i in range(n) if A[i][j]!=(0,0))!=d for j in range(n)) or any(sum(1 for j in range(n) if A[i][j]!=(0,0))!=d for i in range(n)): bad+=1
rec('P6',bad==0,f'qualifying={q} bad={bad}')
# class coins of degree 2, register size 2
coins2=[]
for a,b,c,e in itertools.product(G+[0],repeat=4):
    C=Matrix([[a,b],[c,e]])
    if sp.expand(C.H*C)==2*eye(2): coins2.append(C)
print('degree-2 Gaussian coins on 2 states:',len(coins2))
def isclass(A):
    M=sp.expand(A.H*A); d=M[0,0]; return d!=0 and M==d*eye(A.shape[0])
def walker(N,d,coin,shifts):
    n=N*d; A=zeros(n,n)
    for x in range(N):
        for c in range(d):
            for c2 in range(d):
                A[((x+shifts[c2])%N)*d+c2, x*d+c]=coin[c2,c]
    return A
w3=sp.exp(2*sp.pi*I/3)
F3=Matrix(3,3,lambda i,j:w3**(i*j))
H4=sp.kronecker_product(H,Matrix([[1,I],[I,1]]))
walkers=[('d2Z4',walker(4,2,H,[1,-1]),4,2),('d2Z5',walker(5,2,H,[1,-1]),5,2),
         ('d3Z4',walker(4,3,F3,[1,0,-1]),4,3),('d4Z5',walker(5,4,H4,[1,-1,2,0]),5,4)]
for nm,A,N,d in walkers: rec('hyp walker '+nm,isclass(A))
supp=lambda M: Matrix(M.shape[0],M.shape[1],lambda i,j:1 if M[i,j]!=0 else 0)
def instr(N,d,Cs,ctrl='x'):  # Cs: list per x (or per (x,c))
    r=Cs[0].shape[0]; W=zeros(N*d*r,N*d*r)
    for x in range(N):
        for c in range(d):
            C=Cs[x] if ctrl=='x' else Cs[x*d+c]; v=x*d+c
            W[v*r:(v+1)*r, v*r:(v+1)*r]=C
    return W
def coin4():  # degree-2 class coin on 4 states: random block forms
    a,b=random.choice(coins2),random.choice(coins2)
    P=sp.zeros(4,4)
    perm=random.sample(range(4),4)
    for i,p in enumerate(perm): P[p,i]=1
    return P*sp.diag(a,b)
# P1,P2,P3
p1=p2=p3fail=0;p1n=p2n=p3n=0
for nm,A,N,d in walkers:
    n=N*d; SA=supp(A)
    for trial in range(3):
        rs=random.choice([2,4]); mk=(lambda: random.choice(coins2)) if rs==2 else coin4
        ctrl=random.choice(['x','xc'])
        C1=[mk() for _ in range(N*d if ctrl=='xc' else N)]
        C2=[random.choice(coins2) for _ in range(N)]
        # joint space walker x R1(rs) x R2(2); R2 instrument acts at same tick as R1 instrument
        I1=eye(rs); I2=eye(2)
        W1=supp(instr(N,d,C1,ctrl)); W1=sp.kronecker_product(W1,I2)
        W2=supp(instr(N,d,C2)); # walker x R2, need walker x R1 x R2 : permute
        # build W2 on walker x R1 x R2 directly
        W2f=zeros(n*rs*2,n*rs*2)
        for v in range(n):
            x=v//d
            for r1 in range(rs):
                base=(v*rs+r1)*2
                W2f[base:base+2,base:base+2]=supp(C2[x])
        Wk=sp.kronecker_product(SA,eye(rs*2))
        start=zeros(n*rs*2,1); start[(0*rs+0)*2+0]=1
        # walker-only
        sw=zeros(n,1); sw[0]=1
        seq_w=[SA,SA,SA]; vw=sw
        for M in seq_w: vw=M*vw
        vj=W1*W2f*Wk*W1*Wk*W2f*Wk*start  # m=4 instruments (two on R1, two on R2)
        vj0=W1*Wk*W1*Wk*Wk*start          # without R2 instruments
        degs=2*2*2*2
        mar=[sum(vj[(v*rs+r1)*2+r2] for r1 in range(rs) for r2 in range(2)) for v in range(n)]
        p1n+=1; p1+= all(mar[v]==degs*vw[v] for v in range(n))
        L=[sum(vj[(v*rs+r1)*2+r2] for v in range(n) for r2 in range(2)) for r1 in range(rs)]
        L0=[sum(vj0[(v*rs+r1)*2+r2] for v in range(n) for r2 in range(2)) for r1 in range(rs)]
        p2n+=1; p2+= all(L[r]==4*L0[r] for r in range(rs))
        # P3: second instrument on same register R1 (permutation-type class coin of degree 1 is not
        # degree 2; use degree-2 coin X*H-type)
        if rs==2:
            C3=[Matrix([[0,0],[1,1]])*0+random.choice(coins2) for _ in range(N)]
            W3=sp.kronecker_product(supp(instr(N,d,C3)),I2)
            # R1 law after one instrument vs after it and a further one on R1
            va=W1*Wk*start; vb=W3*va
            La=[sum(va[(v*rs+r1)*2+r2] for v in range(n) for r2 in range(2)) for r1 in range(rs)]
            Lb=[sum(vb[(v*rs+r1)*2+r2] for v in range(n) for r2 in range(2)) for r1 in range(rs)]
            p3n+=1
            if not all(Lb[r]*La[0]==La[r]*Lb[0] for r in range(rs)): p3fail+=1
rec('P1',p1==p1n,f'{p1}/{p1n}')
rec('P2',p2==p2n,f'{p2}/{p2n}')
# deterministic P3 probe on a 4-state register: write into {0,1}, then a degree-2 coin moving {0,1}->{2,3}
Hb=sp.diag(H,H); Mv=Matrix([[0,0,1,1],[0,0,1,-1],[1,1,0,0],[1,-1,0,0]])
r0=Matrix([1,0,0,0]); a=supp(Hb)*r0; b=supp(Mv)*a
rec('P3',p3fail==0 and list(b)==[2*t for t in a],f'random 2-state: {p3fail}/{p3n} changed shape; 4-state probe law {list(a)} -> {list(b)}')
# P4,P5,P7,P8,P9 on walker d2Z4 after 2 steps, sharp start, and d3Z4
def ptrace_reg(Rho,n,r):
    out=zeros(n,n)
    for i in range(n):
        for j in range(n):
            out[i,j]=sum(Rho[i*r+k,j*r+k] for k in range(r))
    return sp.expand(out)
def Px(N,d,x):
    P=zeros(N*d,N*d)
    for c in range(d): P[x*d+c,x*d+c]=1
    return P
p4=p5=p7=0;n4=0; iffstats={'eq':0,'cond':0}
for nm,A,N,d in walkers[:3]:
    n=N*d; psi=zeros(n,1); psi[0]=1
    for s in range(2): psi=A*psi
    psi=sp.expand(psi); rho=sp.expand(psi*psi.H)
    for trial in range(40):
        Cs=[random.choice(coins2) for _ in range(N)]
        if trial%4==0:  # force noninvasive on support sometimes
            C0=random.choice(coins2); Cs=[C0]*N
        if trial%4==1:
            C0=random.choice(coins2); Cs=[C0 if random.random()<0.7 else random.choice(coins2) for _ in range(N)]
        for sup,r0 in (('sharp',Matrix([1,0])),('super',Matrix([1,1])/sqrt(2))):
            W=instr(N,d,Cs)
            full=sp.expand(W*sp.kronecker_product(rho,r0*r0.H)*W.H)
            true=ptrace_reg(full,n,2)
            form=zeros(n,n)
            for x in range(N):
                for y in range(N):
                    g=sp.expand(((Cs[y]*r0).H*(Cs[x]*r0))[0])
                    form+=g*Px(N,d,x)*rho*Px(N,d,y)
            form=sp.expand(form)
            ok4=sp.simplify(true-form)==zeros(n,n)
            lhs=sp.simplify(true-2*rho)==zeros(n,n)
            cond=all(sp.simplify(Cs[x]*r0-Cs[y]*r0)==zeros(2,1) for x in range(N) for y in range(N)
                     if sp.expand(Px(N,d,x)*rho*Px(N,d,y))!=zeros(n,n))
            if sup=='sharp':
                n4+=1; p4+=ok4; p5+=(lhs==cond); iffstats['eq']+=lhs; iffstats['cond']+=cond
            else: p7+=(ok4 and lhs==cond)
rec('P4',p4==n4,f'{p4}/{n4}')
rec('P5',p5==n4,f'{p5}/{n4} (instances with rho\'=2rho: {iffstats["eq"]}, with condition: {iffstats["cond"]})')
rec('P7',p7==n4,f'{p7}/{n4} superposed normalised start')
# P8: (x,c) control on d2Z4
nm,A,N,d=walkers[0]; n=N*d; psi=zeros(n,1); psi[0]=1; psi=A*A*psi; rho=sp.expand(psi*psi.H)
Cs=[coins2[0] if c==0 else coins2[5] for x in range(N) for c in range(d)]
assert coins2[0]*Matrix([1,0])!=coins2[5]*Matrix([1,0])
W=instr(N,d,Cs,'xc'); r0=Matrix([1,0])
true=ptrace_reg(sp.expand(W*sp.kronecker_product(rho,r0*r0.H)*W.H),n,2)
form=zeros(n,n)
for x in range(N):
    for y in range(N):
        g=sp.expand(((Cs[y*d]*r0).H*(Cs[x*d]*r0))[0]); form+=g*Px(N,d,x)*rho*Px(N,d,y)
rec('P8',sp.simplify(true-form)==zeros(n,n),'x-only formula vs (x,c)-controlled truth')
# P9: walker entangled with earlier register R1, new instrument on R2
C1=[random.choice(coins2) for _ in range(N)]; C2=[random.choice(coins2) for _ in range(N)]
W1=instr(N,d,C1); e0=Matrix([1,0])
v=W1*sp.kronecker_product(psi,e0); v=sp.expand(sp.kronecker_product(A,eye(2))*v)  # walker x R1
rho_red=ptrace_reg(sp.expand(v*v.H),n,2)
# apply W2 on walker x R2, with R1 alongside: order walker,R1,R2
W2f=zeros(n*4,n*4)
for vv in range(n):
    for r1 in range(2):
        base=(vv*2+r1)*2; W2f[base:base+2,base:base+2]=C2[vv//d]
vf=sp.expand(W2f*sp.kronecker_product(v,e0))
true=ptrace_reg(sp.expand(vf*vf.H),n,4)
form=zeros(n,n)
for x in range(N):
    for y in range(N):
        g=sp.expand(((C2[y]*e0).H*(C2[x]*e0))[0]); form+=g*Px(N,d,x)*rho_red*Px(N,d,y)
rec('P9',sp.simplify(true-form)==zeros(n,n),'reduced-state formula with prior entanglement')
open(OUT,'x').write('\n'.join(res)+'\n')
