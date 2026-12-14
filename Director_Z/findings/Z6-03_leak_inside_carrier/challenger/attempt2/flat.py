"""Count ticks s<=N with P_stop(s)=0 (a_T flat at T=s), per (m,a), exact. Usage: python3 flat.py N
Predicate F1 (fixed first): report count; statement word 'increases' is strict only if count==0 (expected: count>0, reported as wording)."""
import sys, importlib.util
from fractions import Fraction
N=int(sys.argv[1])
def succ_F(v, m):
    _, x, a = v
    gr = -1 if (m == '++' and a == 1) else 1
    gl = -1 if (m == '--' and a == -1) else 1
    return [(('F', x + 1, 1), gr), (('F', x - 1, -1), gl)]
for m in ('--','++'):
  for a in (1,-1):
    u={('F',1,a):1}; zeros=0; zodd=0; firstodd=[]
    for t in range(1,N+1):
        nu={}
        for v,amp in u.items():
            for w,g in succ_F(v,m): nu[w]=nu.get(w,0)+g*amp
        stop=sum(z*z for w,z in nu.items() if w[1]==0)
        if stop==0:
            zeros+=1
            if t%2: zodd+=1; firstodd.append(t) if len(firstodd)<8 else None
        u={w:z for w,z in nu.items() if w[1]!=0 and z!=0}
    print(m,a,'ticks<=',N,'with P_stop=0:',zeros,'of',N,'odd ones:',zodd,'first odd zeros',firstodd)
