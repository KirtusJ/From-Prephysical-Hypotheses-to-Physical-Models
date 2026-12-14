"""Follow-up to failed P2 (kept). Command: python3 chalE2.py. Predicate fixed first:
Q1: of the 1152 qualifying n=4,d=2 sign carriers, exactly 960 have D strongly connected. [TRUE expected]
Q2: report how many have the derived digraph (gains {+1,-1}) strongly connected (no verdict fixed)."""
import numpy as np, os, sys
sys.argv=['x']; import importlib.util
src=open('chalE.py').read().split("# P0")[0]; exec(src)
def sc(adj):
    N=len(adj)
    def r(a):
        s={0}; st=[0]
        while st:
            u=st.pop()
            for v in a[u]:
                if v not in s: s.add(v); st.append(v)
        return len(s)==N
    pred=[[] for _ in range(N)]
    for u in range(N):
        for v in adj[u]: pred[v].append(u)
    return r(adj) and r(pred)
tot,it=enum_signs(4,2); q=c=dc=0
for U in it:
    q+=1
    c+=sc([[y for y in range(4) if U[y,x]] for x in range(4)])
    idx=lambda x,g:2*x+(g<0)
    dc+=sc([[idx(y,g*U[y,x]) for y in range(4) if U[y,x]] for x in range(4) for g in (1,-1)])
res=f"qualify {q}; D strongly connected {c}; derived strongly connected {dc}; Q1 {c==960}\n"
print(res)
if os.path.exists("chalE2_result.txt"): sys.exit("refuse")
open("chalE2_result.txt","w").write(res)
