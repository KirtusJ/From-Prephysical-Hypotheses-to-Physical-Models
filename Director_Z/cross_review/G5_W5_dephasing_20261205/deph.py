"""deph.py OUT -- Z5 challenge of G5's W5_DEPHASING.md (99cf9ab). No randomness.
Model: state = dict over (x, a, reg) basis; tick = phase e^{-iV(x)} on site, Hadamard coin (negative at (-,-)),
shift x += a, then W5 write after ticks 1..3; density matrix kept as dict of pairs.
Dephasing after tick t with prob q_t: rho -> (1-q) rho + q sum_P P rho P, P over the measured sectors.
Placement A: after shift and write (G5's stipulation). Placement B: after coin, before shift.
Predicates fixed before the first run:
 D0 control: all q = 0 reproduces Prop 11 at p=1/2: excess +C/16 at (1,+,mask1).
 D1 placement A, site observable: residual/ideal = (1-q3) for (q3,q4) on a grid.
 D2 placement A, site+rail: residual/ideal = (1-q3)(1-q4).
 D3 (challenge) placement B: report the factors for both observables (no prediction fixed; outlier report).
 D4 position marginal binomial in all cases (|dev| < 1e-12).
Tolerance 1e-12: double rounding on <= 2^10 terms.
"""
import sys, os, json, cmath, math
from collections import defaultdict
out=sys.argv[1]; assert not os.path.exists(out)
s2=1/math.sqrt(2)
def coin(a):  # returns list of (new rail, amplitude) for basis rail a
    return [(1,s2),(-1,s2)] if a==1 else [(1,s2),(-1,-s2)]
def write(t,x,a,reg):
    if t<=2 and a==-1: reg^=1<<(t-1)
    if t==3 and a==-1 and x!=-1: reg^=4
    return reg
def step_ops(t,V,ket):
    # returns list of (stage, function) applied to a basis ket -> list of (ket, amp)
    pass
def evolve(V,q,obs,place):
    rho={((0,1,0),(0,1,0)):1+0j}
    def apply_unitary(rho,f):
        new=defaultdict(complex)
        for (k,l),v in rho.items():
            for k2,ak in f(k):
                for l2,al in f(l):
                    new[(k2,l2)]+=ak*al.conjugate()*v
        return new
    def deph(rho,qq,key):
        if qq==0: return rho
        return {(k,l):(v if key(k)==key(l) else (1-qq)*v) for (k,l),v in rho.items()}
    for t in range(1,6):
        rho=apply_unitary(rho,lambda k:[((k[0],k[1],k[2]),cmath.exp(-1j*V.get(k[0],0)))])
        rho=apply_unitary(rho,lambda k:[((k[0],b,k[2]),c) for b,c in coin(k[1])])
        key=(lambda k:k[0]) if obs=='site' else (lambda k:(k[0],k[1]))
        if place=='B': rho=deph(rho,q.get(t,0),key)
        rho=apply_unitary(rho,lambda k:[((k[0]+k[1],k[1],k[2]),1)])
        rho=apply_unitary(rho,lambda k:[((k[0],k[1],write(t,k[0],k[1],k[2])),1)])
        if place=='A': rho=deph(rho,q.get(t,0),key)
    return {k:v.real for (k,l),v in rho.items() if k==l}
rec={'argv':sys.argv}
V={1:0.7,-1:-0.4}; C=math.cos(V[1]-V[-1])
P0=evolve(V,{},'site','A'); ideal=P0[(1,1,1)]-1/16
rec['D0']=abs(ideal-C/16)<1e-12
grid=[0,0.25,0.5,1]
rows=[]; D1=D2=D4=True
for place in ('A','B'):
    for obs in ('site','siterail'):
        for q3 in grid:
            for q4 in grid:
                for q2 in (0,0.5):
                    for q5 in (0,0.5):
                        P=evolve(V,{2:q2,3:q3,4:q4,5:q5},obs,place)
                        f=(P[(1,1,1)]-1/16)/ideal
                        pos=defaultdict(float)
                        for (x,a,r),v in P.items(): pos[x]+=v
                        D4&=all(abs(pos[x]-math.comb(5,(x+5)//2)/32)<1e-12 for x in range(-5,6,2))
                        if place=='A' and obs=='site': D1&=abs(f-(1-q3))<1e-12
                        if place=='A' and obs=='siterail': D2&=abs(f-(1-q3)*(1-q4))<1e-12
                        rows.append((place,obs,q2,q3,q4,q5,round(f,12)))
rec.update(D1=D1,D2=D2,D4=D4)
# D3: fit placement B factors
def fB(obs,q):
    P=evolve(V,q,obs,'B'); return (P[(1,1,1)]-1/16)/ideal
rec['D3_B_site']={f'q{t}=0.5':round(fB('site',{t:0.5}),12) for t in range(1,6)}
rec['D3_B_siterail']={f'q{t}=0.5':round(fB('siterail',{t:0.5}),12) for t in range(1,6)}
rec['D3_A_site']={f'q{t}=0.5':round((evolve(V,{t:0.5},'site','A')[(1,1,1)]-1/16)/ideal,12) for t in range(1,6)}
rec['D3_A_siterail']={f'q{t}=0.5':round((evolve(V,{t:0.5},'siterail','A')[(1,1,1)]-1/16)/ideal,12) for t in range(1,6)}
open(out,'x').write(json.dumps(rec,indent=1)+'\n'); print(json.dumps(rec,indent=1))
