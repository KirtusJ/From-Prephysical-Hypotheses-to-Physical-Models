"""Predicates fixed before first run (exact Gaussian-integer arithmetic, no tolerance):
P1: G8 body.tex:82 claim: for Q8 2-dim rep, Tr(X X^*) = 2|q|^2 for X = sum n_g rho(g), q the quaternion sum.
P2: QU1 Prop1(d): Tr(X Y^*) is real for all X,Y in Z-span of rho(Q8) (so D sees only Re<q,q'>), checked on all pairs of basis-combos with coeffs in {-1,0,1}^4.
P3: there exist X,Y on one quaternionic ray (Y = X*unit quaternion) with Tr(XY^*)=0 (p=0 though quaternionic overlap modulus 1).
"""
import itertools,sys
def mul(A,B):
    return [[sum((A[i][k][0]*B[k][j][0]-A[i][k][1]*B[k][j][1]) for k in range(2)),] for i in range(2) for j in range(2)]
# represent complex as (re,im) ints
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def ca(a,b): return (a[0]+b[0],a[1]+b[1])
def conj(a): return (a[0],-a[1])
def mm(A,B): return [[ca(cm(A[i][0],B[0][j]),cm(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def adj(A): return [[conj(A[j][i]) for j in range(2)] for i in range(2)]
def tr(A): return ca(A[0][0],A[1][1])
def lin(cs,Ms):
    R=[[(0,0)]*2 for _ in range(2)]
    R=[[ (0,0),(0,0)],[(0,0),(0,0)]]
    for c,M in zip(cs,Ms):
        R=[[ca(R[i][j],(c*M[i][j][0],c*M[i][j][1])) for j in range(2)] for i in range(2)]
    return R
O,I=(0,0),(1,0); i_=(0,1); m=(-1,0); mi=(0,-1)
one=[[I,O],[O,I]]; qi=[[i_,O],[O,mi]]; qj=[[O,I],[m,O]]; qk=[[O,i_],[i_,O]]
basis=[one,qi,qj,qk]
assert mm(qi,qj)==qk and mm(qi,qi)==[[m,O],[O,m]]
out=open(sys.argv[1],'x'); ok=True
P1=all(tr(mm(lin(c,basis),adj(lin(c,basis))))==(2*sum(x*x for x in c),0) for c in itertools.product(range(-2,3),repeat=4))
cs=list(itertools.product((-1,0,1),repeat=4))
P2=all(tr(mm(lin(a,basis),adj(lin(b,basis))))[1]==0 for a in cs for b in cs)
P3=tr(mm(one,adj(qi)))==(0,0)
out.write(f"P1 {P1}\nP2 {P2}\nP3 {P3}\n"); out.close(); print(P1,P2,P3)
