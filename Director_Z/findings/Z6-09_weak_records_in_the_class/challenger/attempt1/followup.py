"""Follow-up written AFTER run 1 (Pc2, Pc3 failed; kept). Predicate fixed before this run:
Pc4: for N in 2..7, k 0..6, j 0..k, the exponents of gains actually applied generate Z_M (gcd of exponents with M is 1),
     i.e. the gains generate mu_M. Expected failure: k=0 (only H, gains +-1) when M>2.
Gains applied: S-H gives 1,-1; branch S=1 Ri=0 under Wc column 0 gives 1,w; undo Wc* on Ri in states 0/1 gives all four of row entries used.
Usage: python3 followup.py OUT (refuses overwrite)"""
import sys, os
from math import gcd
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse")
L=[];fail=[]
for N in range(2,8):
    M=N*2//gcd(N,2); e=M//N; h=M//2
    for k in range(7):
        for j in range(k+1):
            ex={0,h}
            if k>=1: ex|={0,e%M}          # Wc col 0: 1, w
            if j>=1: ex|={0,(-e)%M,(-e+h)%M}  # Wc* on record value 1 (col1: conj w, -conj w) and value 0 (col0: 1,1)
            g=M
            for x in ex: g=gcd(g,x)
            if g!=1: fail.append((N,k,j,sorted(ex)))
L.append(f"Pc4: {'PASS' if not fail else 'FAIL'}; failing instances {len(fail)}: {fail}")
print(L[0]); open(out,'x').write("\n".join(L)+"\n")
