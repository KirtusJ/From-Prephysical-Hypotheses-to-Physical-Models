#!/usr/bin/env python3
"""a_exact.py -- exact check (arithmetic in Q(zeta_16), Fractions) of site-read and vertex-read ticks, ZG1.
Command line: python3 a_exact.py   (no arguments).  Seed 20261113.  Result file a_exact_result.txt opened 'x'.
Definitions (SPECIFICATION 1.1-1.5): tick rho'[(x+b,b),(x'+b',b')] = 1/2 sum_{a,a'} h(b,a)h(b',a') e^{-i theta (x-x')} rho[(x,a),(x',a')],
 theta = 2 pi k/16. Site read: keep entries with x == x'. Vertex read: keep diagonal.
 q_x = tr rho0_x ; r_x = 2 Re rho0((x,+),(x,-)) ; s_y = Re[ e^{2 i theta} sum_a ( rho0((y-1,a),(y+1,+)) - rho0((y-1,a),(y+1,-)) ) ].
 B_t = binomial C(t,(t+y)/2)/2^t ; * = convolution over sites.
PREDICATES (fixed before first run):
 A1 single start vertex (x0 in {-1,0,2}, a0 = +-1), k = 0..15, t = 1..16: site-read position weight == B_t shifted by x0, exactly.
 A2 same cases: site-read state == vertex-read state (all matrix entries) at every t = 1..16.
 A3 random rho0 (300 states: pure superpositions and mixtures, Gaussian-rational amplitudes on <= 5 vertices in sites -2..2), k random,
    site read, t = 1..7:  pi_1(y) = (q_{y-1}+r_{y-1})/2 + (q_{y+1}-r_{y+1})/2 ;
    pi_2(z) = (pi_1(z-1)+pi_1(z+1))/2 + (s_{z-1}-s_{z+1})/2 ; pi_t = B_{t-2} * pi_2 (t>=2) ; state vertex-diagonal for t >= 2.
 A4 same 300 + 300 structured states (built to have r==0 and s==0: imaginary rail coherence, coherence only between sites at distance != 0,2... see code):
    [site-read position weight == B_t * q for all t = 1..7]  iff  [r == 0 and s == 0].  Report number with hypothesis true / false.
 A5 (hint's claim, EXPECTED POSSIBLY FALSE; kept whatever happens): for every one of the 300 random rho0, tick 1 sends weight q_x/2 each way from every site x.
 C1 vertex read (p=1), same 600 states, t=1..7: u_1(x+b,b) = (q_x + b r_x)/2 ; u_t = Markov^{t-1} u_1 ;
    pi_t(y) = (B_t*q)(y) + [ (B_{t-1}*r)(y-1) - (B_{t-1}*r)(y+1) ]/2 ; and [pi_t == B_t*q for all t<=7] iff [r == 0].
"""
import random, sys
from fractions import Fraction as F
from math import comb
N=8  # Q(zeta_16) = Q[z]/(z^8+1)
Z=tuple([F(0)]*N)
def add(u,v): return tuple(a+b for a,b in zip(u,v))
def neg(u): return tuple(-a for a in u)
def scal(c,u): return tuple(c*a for a in u)
def zpow(u,k):  # multiply by zeta^k
    k%=16; out=[F(0)]*N
    for j,a in enumerate(u):
        if a==0: continue
        e=(j+k)%16
        if e>=8: out[e-8]-=a
        else: out[e]+=a
    return tuple(out)
def conj(u):
    out=[F(0)]*N
    for j,a in enumerate(u):
        if a==0: continue
        e=(-j)%16
        if e>=8: out[e-8]-=a
        else: out[e]+=a
    return tuple(out)
def re2(u): return add(u,conj(u))   # 2 Re
def rat(c): return (F(c),)+tuple([F(0)]*(N-1))
def h(b,a): return -1 if (a==-1 and b==-1) else 1
def tick(rho,k):
    out={}
    for ((x,a),(xp,ap)),val in rho.items():
        ph=zpow(val,-k*(x-xp))
        for b in (1,-1):
            for bp in (1,-1):
                key=((x+b,b),(xp+bp,bp))
                c=F(h(b,a)*h(bp,ap),2)
                out[key]=add(out.get(key,Z),scal(c,ph))
    return {kk:v for kk,v in out.items() if v!=Z}
def site_read(rho): return {kk:v for kk,v in rho.items() if kk[0][0]==kk[1][0]}
def vert_read(rho): return {kk:v for kk,v in rho.items() if kk[0]==kk[1]}
def pos(rho):
    d={}
    for (u,v),val in rho.items():
        if u==v: d[u[0]]=add(d.get(u[0],Z),val)
    return {x:v for x,v in d.items() if v!=Z}
def conv_binom(d,t):
    out={}
    for x,v in d.items():
        for j in range(t+1):
            y=x+2*j-t
            out[y]=add(out.get(y,Z),scal(F(comb(t,j),2**t),v))
    return {x:v for x,v in out.items() if v!=Z}
def clean(d): return {x:v for x,v in d.items() if v!=Z}
def rand_state(rng,kind):
    # returns rho0 dict (trace one), exact
    def gz(): return (rng.randint(-3,3),rng.randint(-3,3))
    comps=[]
    nmix = 1 if kind=='pure' else rng.randint(2,3)
    rho={}
    for _ in range(nmix):
        verts=rng.sample([(x,a) for x in range(-2,3) for a in (1,-1)], rng.randint(1,5))
        amp={v:gz() for v in verts}
        for u,(p,q) in amp.items():
            for v,(p2,q2) in amp.items():
                # amp_u * conj(amp_v) = (p+iq)(p2-iq2); i = zeta^4
                reP=p*p2+q*q2; imP=q*p2-p*q2
                val=add(rat(reP), zpow(rat(imP),4))
                rho[(u,v)]=add(rho.get((u,v),Z),val)
    rho={kk:v for kk,v in rho.items() if v!=Z}
    tr=sum((v[0] for (u,w),v in rho.items() if u==w),F(0))
    if tr==0: return None
    return {kk:scal(1/tr,v) for kk,v in rho.items()}
def struct_state(rng):
    # mixtures of: single vertices; (|x,+> + i c|x,->) (imaginary rail coherence, theta-independent r=0);
    # superpositions of two sites at odd distance or distance 4 (no distance-0/2 coherence).
    rho={}
    for _ in range(rng.randint(1,3)):
        typ=rng.choice(['vertex','imag','far'])
        if typ=='vertex': amp={(rng.randint(-2,2),rng.choice((1,-1))):(1,0)}
        elif typ=='imag':
            x=rng.randint(-2,2); amp={(x,1):(rng.randint(1,3),0),(x,-1):(0,rng.randint(-3,3))}
        else:
            x=rng.randint(-2,1); d=rng.choice((1,3,4)); 
            if x+d>2: d=1
            amp={(x,rng.choice((1,-1))):(rng.randint(1,3),rng.randint(-3,3)),(x+d,rng.choice((1,-1))):(rng.randint(-3,3),rng.randint(1,3))}
        for u,(p,q) in amp.items():
            for v,(p2,q2) in amp.items():
                val=add(rat(p*p2+q*q2), zpow(rat(q*p2-p*q2),4))
                rho[(u,v)]=add(rho.get((u,v),Z),val)
    rho={kk:v for kk,v in rho.items() if v!=Z}
    tr=sum((v[0] for (u,w),v in rho.items() if u==w),F(0))
    return {kk:scal(1/tr,v) for kk,v in rho.items()}
def qrs(rho0,k):
    q={};r={};s={}
    for (u,v),val in rho0.items():
        if u==v: q[u[0]]=add(q.get(u[0],Z),val)
        if u[0]==v[0] and u[1]==1 and v[1]==-1: r[u[0]]=re2(val)
        if v[0]==u[0]+2:
            y=u[0]+1; sg = 1 if v[1]==1 else -1
            s[y]=add(s.get(y,Z),scal(F(sg,2),re2(zpow(val,2*k))))
    return clean(q),clean(r),clean(s)
def shift_half_diff(base,corr):
    # base(y) + [corr(y-1) - corr(y+1)]/2
    out=dict(base)
    for x,v in corr.items():
        out[x+1]=add(out.get(x+1,Z),scal(F(1,2),v))
        out[x-1]=add(out.get(x-1,Z),scal(F(-1,2),v))
    return clean(out)
def main():
    out=open('a_exact_result.txt','x')
    def P(*a):
        s=' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
    P('command: python3 a_exact.py ; seed 20261113 ; python', sys.version.split()[0])
    rng=random.Random(20261113)
    # A1, A2
    nA=0; a1=True; a2=True; a1w=None; a2w=None
    for x0 in (-1,0,2):
        for a0 in (1,-1):
            for k in range(16):
                rs={((x0,a0),(x0,a0)):rat(1)}; rv=dict(rs)
                for t in range(1,17):
                    rs=site_read(tick(rs,k)); rv=vert_read(tick(rv,k)); nA+=1
                    if pos(rs)!=conv_binom({x0:rat(1)},t):
                        a1=False; a1w=a1w or (x0,a0,k,t)
                    if rs!=rv:
                        a2=False; a2w=a2w or (x0,a0,k,t)
    P('A1',('HOLDS' if a1 else 'FAILS'),'cases(start,k,t)=',nA,'witness',a1w)
    P('A2',('HOLDS' if a2 else 'FAILS'),'cases=',nA,'witness',a2w)
    states=[]
    for i in range(300):
        while True:
            st=rand_state(rng,'pure' if i%2==0 else 'mixed')
            if st: break
        states.append(('rand',st,rng.randint(0,15)))
    for i in range(300): states.append(('struct',struct_state(rng),rng.randint(0,15)))
    a3=True;a3w=None;a4=True;a4w=None;a5=True;a5w=None;c1=True;c1w=None;c1iff=True;c1iffw=None
    n3=0;hyp_true=0;hyp_false=0;eq_true=0;r0=0;r0rand=0;a5fail=0;hyp_true_rand=0
    for idx,(kind,rho0,k) in enumerate(states):
        q,r,s=qrs(rho0,k)
        hyp=(not r) and (not s)
        hyp_true+=hyp; hyp_false+=(not hyp)
        if kind=='rand': hyp_true_rand+=hyp
        # site read
        rs=dict(rho0); allcount=True; pis={}
        for t in range(1,8):
            rs=site_read(tick(rs,k)); pis[t]=pos(rs)
            if pis[t]!=conv_binom(q,t): allcount=False
            if t>=2 and any(u!=v for (u,v) in rs):
                if kind=='rand' or True: a3=False; a3w=a3w or (idx,'notdiag',t)
        pi1=shift_half_diff(conv_binom(q,1),r)
        pi2=shift_half_diff(conv_binom(pi1,1),s)
        if kind=='rand':
            n3+=1
            if pis[1]!=pi1 or pis[2]!=pi2 or any(pis[t]!=conv_binom(pi2,t-2) for t in range(2,8)):
                a3=False; a3w=a3w or (idx,'formula')
            if pis[1]!=conv_binom(q,1):
                a5fail+=1
                if a5: a5=False; a5w=(idx,k,{kk:[str(c) for c in v] for kk,v in rho0.items()})
        else:
            if pis[1]!=pi1 or pis[2]!=pi2 or any(pis[t]!=conv_binom(pi2,t-2) for t in range(2,8)):
                a3=False; a3w=a3w or (idx,'formula-struct')
        eq_true+=allcount
        if allcount!=hyp: a4=False; a4w=a4w or (idx,kind,k)
        # vertex read
        rv=dict(rho0); allc=True
        u={}
        for x,v in q.items():
            for b in (1,-1):
                val=scal(F(1,2),add(v,scal(b,r.get(x,Z))))
                if val!=Z: u[(x+b,b)]=add(u.get((x+b,b),Z),val)
        for x,v in r.items():
            if x not in q: c1=False; c1w=c1w or (idx,'r without q')
        for t in range(1,8):
            rv=vert_read(tick(rv,k))
            if t>1:
                nu={}
                for (x,a),v in u.items():
                    for b in (1,-1): nu[(x+b,b)]=add(nu.get((x+b,b),Z),scal(F(1,2),v))
                u=nu
            if {kk[0]:v for kk,v in rv.items()}!=clean(u): c1=False; c1w=c1w or (idx,'u',t)
            form=shift_half_diff(conv_binom(q,t),conv_binom(r,t-1))
            if pos(rv)!=form: c1=False; c1w=c1w or (idx,'pi',t)
            if pos(rv)!=conv_binom(q,t): allc=False
        r0+=(not r)
        if allc!=(not r): c1iff=False; c1iffw=c1iffw or (idx,kind,k)
    P('A3',('HOLDS' if a3 else 'FAILS'),'states with formula tested=',len(states),'(random',n3,') witness',a3w)
    P('A4',('HOLDS' if a4 else 'FAILS'),'states=',len(states),'hypothesis r==0&s==0 true:',hyp_true,'(of which random:',hyp_true_rand,') false:',hyp_false,'; equal-to-count:',eq_true,'witness',a4w)
    P('A5',('HOLDS' if a5 else 'FAILS'),'random states failing 1/2-1/2 split at tick 1:',a5fail,'of 300; first witness (index,k,rho0 entries in basis 1,z,..,z^7 of Q(zeta16)):',a5w)
    P('C1 formula',('HOLDS' if c1 else 'FAILS'),'witness',c1w)
    P('C1 iff',('HOLDS' if c1iff else 'FAILS'),'states with r==0:',r0,'of',len(states),'witness',c1iffw)
    out.close()
main()
