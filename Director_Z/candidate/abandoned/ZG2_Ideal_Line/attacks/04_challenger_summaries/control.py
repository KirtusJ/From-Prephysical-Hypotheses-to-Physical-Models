"""Control (known answer asked by parent). Predicates fixed before first run:
 C1: square position weight at site 0 after 8 ticks, V=pi x/4, start (0,+1), W=SHM, as n/256 (exact, Z[zeta8]).
 C2: count's weight at site 0 after 8 ticks as n/256.
 No expected value is hard-coded; values are printed. Result file refuses overwrite. No randomness."""
import os,sys
from fractions import Fraction
def mulz(a,k):
    k%=8; a=list(a)
    for _ in range(k): a=[-a[3],a[0],a[1],a[2]]
    return tuple(a)
def add(a,b,s=1): return tuple(x+s*y for x,y in zip(a,b))
def norm(a): # returns (rational, coeff of sqrt2)
    return (sum(x*x for x in a), a[0]*a[1]+a[1]*a[2]+a[2]*a[3]-a[0]*a[3])
def run(T,start=(0,1)):
    A={start:(1,0,0,0)}; N={start:1}; out=[]
    for t in range(1,T+1):
        B={};M={}
        for (x,a),amp in A.items():
            g=mulz(amp,x)   # e^{-i pi x/4} = zeta^x
            for b in (1,-1):
                h=-1 if (b==-1 and a==-1) else 1
                v=(x+b,b); B[v]=add(B.get(v,(0,0,0,0)),g,h); M[v]=M.get(v,0)+N[(x,a)]
        A,N=B,M; out.append((dict(A),dict(N)))
    return out
if __name__=="__main__":
    f="control_result.txt"
    if os.path.exists(f): sys.exit("refuse to overwrite "+f)
    A,N=run(8)[-1]
    r=sum(norm(A.get((0,a),(0,0,0,0)))[0] for a in(1,-1)); s=sum(norm(A.get((0,a),(0,0,0,0)))[1] for a in(1,-1))
    c=sum(N.get((0,a),0) for a in(1,-1))
    txt=f"C1 square site0 t=8: ({r} + {s}*sqrt2)/256\nC2 count site0 t=8: {c}/256\n"
    open(f,"x").write(txt); print(txt)
