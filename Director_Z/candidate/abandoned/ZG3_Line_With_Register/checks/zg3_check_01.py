"""ZG3 "Line with Register": director's check of the draft-0 consequences, written before the Form is posted.

Joint vertices (x, a, m, c): site x on a ring of N sites (N = 32, cut opposite the origin, runs of at most 10 ticks
from near the origin never reach it), rail a (0 = +, 1 = -), memory bit m, record bit c. Index ((x*2+a)*2+m)*2+c.
Elementary operations: M_V (phase e^{-iV(x)}), H (Hadamard on the rail), S (shift), all acting as identity on the
bits; COPY (m ^= a); FLIP (a ^= m); REC (c ^= [x = 0]). TICK = S H M_V. Rule: square on joint end vertices.

Predicates, fixed before the first run (seed 20261205):
 Q1 every elementary operation is unitary on the joint space (max |U*U - 1| < 1e-12), for 3 potentials.
 Q2 idle regression: from (0,+;0,0), V = pi x/4, TICK^8 then REC: weight of c = 1 equals 226/256 to 1e-12, and the
    position weights before REC equal those of the walker alone.
 Q3 record at the end, 40 random cases (random V, random walker state on sites -2..2, t in 1..8): after TICK^t REC,
    (a) position weights unchanged by REC, (b) weight(c = 1) = position weight at 0, (c) weight(c = 1 and x != 0) = 0
    and weight(c = 0 and x = 0) = 0, (d) REC REC = identity.
 Q4 back-action, 40 random cases (random V, state, 1 <= s < t <= 9): position weights after TICK^s REC TICK^(t-s),
    summed over rail and bits, equal those of the walker alone with the non-selective two-outcome read
    rho -> P0 rho P0 + (1-P0) rho (1-P0) inserted after tick s (max difference < 1e-12).
 Q5 the back-action is not zero: from (0,+), V = pi x/4, s = 4, t = 8, the origin weight differs from 226/256
    by more than 1e-6. The value is reported.
 Q6 memory control (two ticks, V = 0, mixed start rho0 = W*(P0/2)W realised as two pure starts with weight 1/2):
    word [H, S, COPY, FLIP, S] gives position weights (+1: 1); the ideal [H, S, H, S] gives (+1: 1/2, -1: 1/2);
    total variation 1/2; the word without COPY, [H, S, FLIP, S], gives total variation 0 from the ideal.
Usage: python3 zg3_check_01.py OUT.json   (refuses to overwrite OUT.json)"""
import sys, os, json, numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
rng=np.random.default_rng(20261205)
N=32; D=N*8
xs=np.array([x if x<N//2 else x-N for x in range(N)])
def ix(x,a,m,c): return (((x%N)*2+a)*2+m)*2+c
def perm(f):
    U=np.zeros((D,D))
    for x in range(N):
        for a in (0,1):
            for m in (0,1):
                for c in (0,1): U[ix(*f(x,a,m,c)),ix(x,a,m,c)]=1
    return U
S=perm(lambda x,a,m,c:(x+1 if a==0 else x-1,a,m,c))
COPY=perm(lambda x,a,m,c:(x,a,m^a,c)); FLIP=perm(lambda x,a,m,c:(x,a^m,m,c)); REC=perm(lambda x,a,m,c:(x,a,m,c^(1 if x==0 else 0)))
H=np.kron(np.kron(np.eye(N),np.array([[1,1],[1,-1]])/np.sqrt(2)),np.eye(4))
def M(V): return np.diag(np.repeat(np.exp(-1j*V),8))
def tick(V): return S@H@M(V)
def pos(v): return (abs(v)**2).reshape(N,8).sum(1)
def start(x,a):
    v=np.zeros(D,complex); v[ix(x,a,0,0)]=1; return v
def randstate():
    v=np.zeros(D,complex)
    for x in range(-2,3):
        for a in (0,1): v[ix(x,a,0,0)]=rng.normal()+1j*rng.normal()
    return v/np.linalg.norm(v)
# walker alone (density matrix on 2N)
def w_ix(x,a): return (x%N)*2+a
Sw=np.zeros((2*N,2*N))
for x in range(N):
    Sw[w_ix(x+1,0),w_ix(x,0)]=1; Sw[w_ix(x-1,1),w_ix(x,1)]=1
Hw=np.kron(np.eye(N),np.array([[1,1],[1,-1]])/np.sqrt(2))
def Ww(V): return Sw@Hw@np.diag(np.repeat(np.exp(-1j*V),2))
def wpos(r): return np.real(np.diag(r)).reshape(N,2).sum(1)
def wstate(v): return v.reshape(N,2,4)[:,:,0].reshape(2*N)
res={}
Vq=np.pi*xs/4
# Q1
worst=0
for V in (np.zeros(N),Vq,rng.normal(size=N)):
    for U in (S,COPY,FLIP,REC,H,M(V)): worst=max(worst,abs(U.conj().T@U-np.eye(D)).max())
res['Q1']=bool(worst<1e-12)
# Q2
v=start(0,0); T=tick(Vq)
for _ in range(8): v=T@v
pw=np.zeros(2*N,complex); pw[w_ix(0,0)]=1; Wq=Ww(Vq)
for _ in range(8): pw=Wq@pw
same=abs(pos(v)-(abs(pw)**2).reshape(N,2).sum(1)).max()
v2=REC@v; wc1=float((abs(v2)**2).reshape(N,2,2,2)[:,:,:,1].sum())
res['Q2']=bool(abs(wc1-226/256)<1e-12 and same<1e-12); res['Q2_weight_c1']=wc1
# Q3
ok=True; 
for _ in range(40):
    V=rng.normal(size=N)*rng.choice([0.3,1,3]); v=randstate(); t=int(rng.integers(1,9)); T=tick(V)
    for _ in range(t): v=T@v
    u=REC@v; w=(abs(u)**2).reshape(N,2,2,2)
    a_=abs(pos(u)-pos(v)).max()<1e-12
    b_=abs(w[:,:,:,1].sum()-pos(v)[0])<1e-12
    c_=(w[1:,:,:,1].sum()<1e-24) and (w[0,:,:,0].sum()<1e-24)
    ok=ok and a_ and b_ and c_
res['Q3']=bool(ok and abs(REC@REC-np.eye(D)).max()==0)
# Q4
worst=0
P0=np.zeros((2*N,2*N)); P0[0,0]=P0[1,1]=1; Q0=np.eye(2*N)-P0
for _ in range(40):
    V=rng.normal(size=N)*rng.choice([0.3,1,3]); v=randstate(); t=int(rng.integers(2,10)); s=int(rng.integers(1,t)); T=tick(V); Wv=Ww(V)
    r=np.outer(wstate(v),wstate(v).conj())
    for _ in range(s): v=T@v; r=Wv@r@Wv.conj().T
    v=REC@v; r=P0@r@P0+Q0@r@Q0
    for _ in range(t-s): v=T@v; r=Wv@r@Wv.conj().T
    worst=max(worst,abs(pos(v)-wpos(r)).max())
res['Q4']=bool(worst<1e-12); res['Q4_worst']=float(worst)
# Q5
v=start(0,0); T=tick(Vq)
for _ in range(4): v=T@v
v=REC@v
for _ in range(4): v=T@v
o=float(pos(v)[0]); res['Q5']=bool(abs(o-226/256)>1e-6); res['Q5_origin_weight_tick8_record_at_4']=o
# Q6
Wd=S@H
def run(word):
    tot=np.zeros(N)
    for a in (0,1):
        v=Wd.conj().T@start(0,a)          # W* applied to each origin rail: the two pure parts of rho0
        for U in word: v=U@v
        tot+=0.5*pos(v)
    return tot
ideal=run([H,S,H,S]); act=run([H,S,COPY,FLIP,S]); noc=run([H,S,FLIP,S])
tv=0.5*abs(act-ideal).sum(); tv0=0.5*abs(noc-ideal).sum()
res['Q6']=bool(abs(tv-0.5)<1e-12 and tv0<1e-12 and abs(act[1]-1)<1e-12 and abs(ideal[1]-.5)<1e-12 and abs(ideal[N-1]-.5)<1e-12)
res['Q6_tv']=float(tv); res['Q6_tv_without_copy']=float(tv0)
res['all']=bool(all(res[k] for k in ('Q1','Q2','Q3','Q4','Q5','Q6')))
json.dump(res,open(out,'x'),indent=1); print(json.dumps(res,indent=1)); sys.exit(0 if res['all'] else 1)
