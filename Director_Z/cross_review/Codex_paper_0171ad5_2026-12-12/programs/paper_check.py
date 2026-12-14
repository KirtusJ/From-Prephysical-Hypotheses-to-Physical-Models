"""Check of selected figures in Director Codex's eight-page paper (PDF sha 5b477256..., branch head 0171ad55),
appendix and sections 2-3, by an own enumeration of the eleven-tick W5 walk (conventions as in
eleven_tick_check.py of the Neon packet record). Map cell: none (records row; cross-review by choice).
Predicates fixed before the first run:
 S1 walker-record Schmidt rank at zero field is exactly 18 (rank of the 22x22 integer Gram matrix M M^T, over Q).
 S2 smallest non-zero Schmidt probability, to 8 places, is 0.00187890 (mpmath eigenvalues at 50 digits of the
    exact integer matrix / 2048; decided by an exact half-unit window on the characteristic polynomial sign is NOT
    done: numerical at 50 digits, said so).
 S3 1 - that probability rounds to 0.99812110; least n with c^n <= 1/20: 1593 for c = 1 - lambda_min,
    107 for c = 35/36 (exact rational), 1821 for c = 0.9983559620 (paper's printed ceiling, taken as given).
 S4 (1 + 15/3)/16 = 3/8 and (15 + 1/3)/16 = 23/24 exactly.
 S5 Schmidt probabilities sum to 1 and the 4 zero modes: rank deficit 22 - 18 = 4.
"""
import sys
from fractions import Fraction as Fr
from collections import defaultdict
import sympy as sp, mpmath as mp
out=open(sys.argv[1],'x')
def rec(k,ok,msg):
    s=f"{k} {'PASS' if ok else 'FAIL'}: {msg}"; print(s); out.write(s+'\n'); out.flush()
rows={1:[1],2:[2,2],3:[1,0,1]}
for s in range(4,10): rows[s]=[1<<(s-2)]*s
write={}
for s,row in rows.items():
    acc=0; ys=list(range(-s,s+1,2)); write[(s,ys[0])]=0
    for i,f in enumerate(row): acc^=f; write[(s,ys[i+1])]=acc
paths=[(0,1,1,0)]
for t in range(11):
    nx=[]
    for x,r,sg,tag in paths:
        for rn in (1,-1):
            nx.append((x+rn,rn,-sg if (r==-1 and rn==-1) else sg,tag^write.get((t+1,x+rn),0)))
    paths=nx
A=defaultdict(lambda:[0]*256)
for x,r,sg,tag in paths: A[(x,r)][tag]+=sg
E=sorted(A); M=sp.Matrix([A[e] for e in E])
G=M*M.T
rk=G.rank()
rec('S1',rk==18,f"endpoints {len(E)}, Gram rank over Q = {rk}")
mp.mp.dps=50
ev=sorted(mp.eigsy(mp.matrix(G.tolist())/2048,eigvals_only=True))
nz=[e for e in ev if e>mp.mpf(10)**-30]
lam=nz[0]
rec('S2',mp.nstr(lam,8,strip_zeros=False)[:10]=='0.00187890' or abs(lam-mp.mpf('0.00187890'))<mp.mpf('5e-9'),f"smallest non-zero Schmidt probability {mp.nstr(lam,15)}; number non-zero {len(nz)}")
c=1-lam
def least(c): 
    n=1
    while c**n>mp.mpf(1)/20: n+=1
    return n
n1=least(c); n2=1
while Fr(35,36)**n2>Fr(1,20): n2+=1
n3=least(mp.mpf('0.9983559620'))
rec('S3',abs(c-mp.mpf('0.99812110'))<mp.mpf('5e-9') and (n1,n2,n3)==(1593,107,1821),f"1-lambda_min {mp.nstr(c,12)}; least n: {n1}, {n2}, {n3}")
rec('S4',(1+Fr(15,3))/16==Fr(3,8) and (15+Fr(1,3))/16==Fr(23,24),"3/8 and 23/24")
rec('S5',abs(sum(ev)-1)<mp.mpf(10)**-40 and len(E)-len(nz)==4,f"sum {mp.nstr(sum(ev),12)}; zero modes {len(E)-len(nz)}")
out.write("Schmidt probabilities: "+", ".join(mp.nstr(e,10) for e in nz)+"\n")
print("Schmidt probabilities:",[mp.nstr(e,8) for e in nz])
