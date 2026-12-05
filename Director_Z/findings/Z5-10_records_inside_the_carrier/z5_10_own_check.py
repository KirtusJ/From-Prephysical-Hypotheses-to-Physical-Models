"""Z5-10: director's own check of Theorems 2 and 3 (the builder's program is separate).
Predicates fixed before the first run:
 T2 for theta in (0, pi/4, 0.7), from the vertex (0,+), t = 9: with the rail dephased after every tick
    (equivalently, by Theorem 1, a fresh bit ^= [a = -] after every tick) the position distribution equals the
    binomial count; total variation < 1e-12.
 T3 same fields and start: walker with ONE bit, COPY (m ^= [a = -]) after every tick; the position weights equal the
    square's; total variation < 1e-12.
Ring of 32 sites, potential cut opposite the origin (not reached in 9 ticks).
Usage: python3 z5_10_own_check.py OUT.json (refuses to overwrite)"""
import sys, os, json, numpy as np
from math import comb
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
N=32; t=9
def wi(x,a): return (x%N)*2+a
S=np.zeros((2*N,2*N))
for x in range(N): S[wi(x+1,0),wi(x,0)]=1; S[wi(x-1,1),wi(x,1)]=1
H=np.kron(np.eye(N),np.array([[1,1],[1,-1]])/np.sqrt(2))
xs=np.array([x if x<N//2 else x-N for x in range(N)])
Pp=np.diag(np.tile([1.,0.],N)); Pm=np.eye(2*N)-Pp
cnt=np.zeros(N)
for k in range(-t,t+1,2): cnt[k%N]=comb(t,(t+k)//2)/2**t
res={'cases':[]}
for th in (0.0,np.pi/4,0.7):
    W=S@H@np.diag(np.repeat(np.exp(-1j*th*xs),2))
    r=np.zeros((2*N,2*N),complex); r[wi(0,0),wi(0,0)]=1
    for _ in range(t): r=W@r@W.conj().T; r=Pp@r@Pp+Pm@r@Pm
    tv2=0.5*abs(np.real(np.diag(r)).reshape(N,2).sum(1)-cnt).sum()
    v=np.zeros((2*N,2),complex); v[wi(0,0),0]=1
    for _ in range(t):
        v=W@v; u=v.copy(); u[1::2,0]=v[1::2,1]; u[1::2,1]=v[1::2,0]; v=u
    w=np.zeros(2*N,complex); w[wi(0,0)]=1
    for _ in range(t): w=W@w
    tv3=0.5*abs((abs(v)**2).sum(1).reshape(N,2).sum(1)-(abs(w)**2).reshape(N,2).sum(1)).sum()
    res['cases'].append(dict(theta=float(th),tv_fresh_rail_vs_count=float(tv2),tv_reused_bit_vs_square=float(tv3)))
res['T2']=bool(all(c['tv_fresh_rail_vs_count']<1e-12 for c in res['cases']))
res['T3']=bool(all(c['tv_reused_bit_vs_square']<1e-12 for c in res['cases']))
json.dump(res,open(out,'x'),indent=1); print(res); sys.exit(0 if res['T2'] and res['T3'] else 1)
