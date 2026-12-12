"""Z5 FUNCTION, prediction P4: no third-order interference under S3, records included (version 2).
Director Z6, 11 December 2026. Map cell: probability-rule row.
Version 1 (sorkin_v1_stopped.py) enumerated whole carriers, was sized wrongly (about 2 million carrier triples
times partitions) and was stopped by the director before it wrote anything; runs/sorkin_run1/result.txt was not
created or is empty and is kept as such. Its docstring's S2 line also carried working notes, not a clean predicate.

Reduction: under S3 the weight of an event at an end vertex depends only on the multiset of (register vertex,
gain) pairs of its histories; every history of a class carrier has a root-of-unity gain. So it suffices to enumerate
abstract lists of n histories, each with a register vertex r in {0,1} and a gain g in {1, i, -1, -i}, for n = 3..5,
and every assignment of the histories to three non-empty events A, B, C.
   I3 = w(ABC) - w(AB) - w(AC) - w(BC) + w(A) + w(B) + w(C),   w(S) = || sum_{h in S} g_h e_{r_h} ||^2.
Arithmetic: Gaussian integers (exact). S1 is an algebraic identity for any quadratic form; the program checks the
implementation and the reduction, not a new theorem.
Predicates (before the first run):
 S1  I3 = 0 for every n in 3..5, every list and every partition (count printed).
 S2  control, forced: with the quartic rule w4(S) = w(S)^2 some case has I3 != 0.
 S3  coverage: some case has every pairwise interference term non-zero, w(XY) != w(X) + w(Y) for all three pairs.
"""
import itertools, sys
G=[(1,0),(0,1),(-1,0),(0,-1)]
def w(S):
    v=[[0,0],[0,0]]
    for r,g in S: v[r][0]+=g[0]; v[r][1]+=g[1]
    return sum(a*a+b*b for a,b in v)
def I3(P,f):
    A,B,C=P
    return f(A+B+C)-f(A+B)-f(A+C)-f(B+C)+f(A)+f(B)+f(C)
w4=lambda S:w(S)**2
cases=0; s1=True; s2=False; s3=False
for n in (3,4,5):
    for H in itertools.product([(r,g) for r in (0,1) for g in G],repeat=n):
        for lab in itertools.product(range(3),repeat=n):
            if len(set(lab))<3: continue
            P=[[h for h,l in zip(H,lab) if l==k] for k in range(3)]
            cases+=1
            if I3(P,w)!=0: s1=False
            if not s2 and I3(P,w4)!=0: s2=True
            if not s3 and all(w(P[i]+P[j])!=w(P[i])+w(P[j]) for i,j in ((0,1),(0,2),(1,2))): s3=True
f=open(sys.argv[1],'x')
f.write(f"cases (n = 3..5, lists, partitions): {cases}\n")
for nm,o in (("S1",s1),("S2",s2),("S3",s3)): f.write(f"{nm} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
