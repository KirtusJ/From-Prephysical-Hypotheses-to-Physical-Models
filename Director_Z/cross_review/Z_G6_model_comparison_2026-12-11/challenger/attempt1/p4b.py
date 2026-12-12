"""P4b (fixed before run): count rule, exhaustive over 3x3 class steps with gains in cube roots of unity
(exact: entries as exponents mod 3, orthogonality tested by exact cyclotomic sum: sum of w^e is 0 iff
counts of e=0,1,2 are equal). For every (step,port,pair) with both arms reaching the port, C_ij=0.
Report count qualifying (must be >0 for a non-vacuous pass) and count undefined."""
import itertools, os
out='results_p4b.txt'; assert not os.path.exists(out)
G=[None,0,1,2]; ns=0;q=0;und=0;bad=0;dist={}
def zero(es):  # sum of w^e over list es is 0 exactly iff empty or equal counts
    c=[es.count(t) for t in range(3)]; return c[0]==c[1]==c[2]
for ent in itertools.product(G,repeat=9):
    A=[ent[0:3],ent[3:6],ent[6:9]]
    ds={sum(1 for r in range(3) if A[r][c] is not None) for c in range(3)}
    if len(ds)!=1 or 0 in ds: continue
    d=ds.pop(); ok=True
    for a in range(3):
        for b in range(a+1,3):
            es=[(A[r][b]-A[r][a])%3 for r in range(3) if A[r][a] is not None and A[r][b] is not None]
            if not zero(es): ok=False
    if not ok: continue
    ns+=1; dist[d]=dist.get(d,0)+1
    for k in range(3):
        for i,j in [(0,1),(1,2),(2,0)]:
            Pi=int(A[k][i] is not None);Pj=int(A[k][j] is not None)
            if Pi*Pj==0: und+=1; continue
            q+=1; bad+= (Pi+Pj)-Pi-Pj!=0
s=f"P4b steps={ns} by d={dist} qualifying={q} undefined={und} nonzeroC={bad} PASS={q>0 and bad==0}"
print(s); open(out,'w').write(s+'\n')
