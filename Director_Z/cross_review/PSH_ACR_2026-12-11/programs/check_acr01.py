"""Independent recomputation of the finite controls of
"Susceptibility, relational circuits, and potential storage" (PSH-PRELIM-ACR-2026-12-10-01).
Written by Director Z6 from the report's text alone (its finite_controls.py was not supplied). Exact arithmetic.
Predicates fixed before the first run:
T1   derivative at 0 and value at 1/2 for (0,h^2),(h,h+h^3),(h,2h) as tabulated: (0,0;0,1/4), (1,1;1/2,5/8), (1,2;1/2,1).
T2   for the 2x2 relations [[1,1],[1,1]], [[1,0],[0,1]], [[1,1],[1,0]]: distinct labelled rows 1,2,2; number of (row perm, column perm) pairs preserving the matrix 4,2,1; row orbits 1,1,2.
T2x  EXTRA: all 16 binary 2x2 relations classified the same way (does the pattern "distinct rows but one orbit" occur elsewhere?).
T3   a=f(b), b=g(a) over all 16 pairs of unary Boolean functions: solution-count histogram {0:2, 1:12, 2:2}; (id,not)->0, (id,id)->(0,0),(1,1); (id,const0)->(0,0).
T4a  telescoping sum zero for all 125 integer triples in {-2..2}^3 and symbolically.
T4b  p=(0,1,3): oriented differences (1,2,-3); p-10 gives the same; p=(5,5,5) gives zeros; sign reversal negates; edge assignment (1,1,1) has cycle sum 3 (not exact).
T5   U=(1/2)C dV^2: (C=1,dV=1)->1/2; (100,1)->50; dV->-dV unchanged.
T6   edge lengths (1,1,1) and (1,1,3/2) on K3: symmetric, positive, all 27 ordered-triple triangle inequalities hold, not proportional.
T6x  EXTRA: (1,1,2) is the degenerate boundary (holds with equality), (1,1,5/2) fails.
T7   (2/3)*3=2; direct y=2x equals mediated z=3x,y=(2/3)z on five rationals and symbolically; y=3x differs.
N1   stationary resistive network (report 6.1, argued not executed): for the triangle graph and for K4 with symbolic positive conductances, D^T G D v = 0 implies D v = 0 (null space of the weighted Laplacian is the constants).
"""
import sys, os, json, itertools, sympy as sp
from fractions import Fraction as Fr
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
R={}
def rec(k,ok,val=None): R[k]={"result":"PASS" if ok else "FAIL","value":str(val)}
h=sp.symbols('h'); H=sp.Rational(1,2)
tab=[(sp.Integer(0),h**2,(0,0,0,sp.Rational(1,4))),(h,h+h**3,(1,1,H,sp.Rational(5,8))),(h,2*h,(1,2,H,1))]
rec("T1",all((sp.diff(f,h).subs(h,0),sp.diff(g,h).subs(h,0),f.subs(h,H),g.subs(h,H))==e for f,g,e in tab))
def cls(Mx):
    rows=len({tuple(r) for r in Mx}); perms=[(0,1),(1,0)]
    pres=[(rp,cp) for rp in perms for cp in perms if [[Mx[rp[i]][cp[j]] for j in range(2)] for i in range(2)]==Mx]
    orb=1 if any(rp==(1,0) for rp,cp in pres) else 2
    return rows,len(pres),orb
rec("T2",[cls(m) for m in ([[1,1],[1,1]],[[1,0],[0,1]],[[1,1],[1,0]])]==[(1,4,1),(2,2,1),(2,1,2)])
allc={str([[a,b],[c,d]]):cls([[a,b],[c,d]]) for a,b,c,d in itertools.product((0,1),repeat=4)}
rec("T2x",True,{k:v for k,v in allc.items() if v[0]==2 and v[2]==1})
fn={'c0':lambda v:0,'c1':lambda v:1,'id':lambda v:v,'not':lambda v:1-v}
hist={}; sols={}
for (nf,f),(ng,g) in itertools.product(fn.items(),repeat=2):
    s=[(a,b) for a in (0,1) for b in (0,1) if a==f(b) and b==g(a)]; sols[(nf,ng)]=s; hist[len(s)]=hist.get(len(s),0)+1
rec("T3",hist=={0:2,1:12,2:2} and sols[('id','not')]==[] and sols[('id','id')]==[(0,0),(1,1)] and sols[('c0','id')]==[(0,0)] and sols[('id','c0')]==[(0,0)],(hist,[k for k,v in sols.items() if len(v)!=1]))
a,b,c=sp.symbols('a b c')
rec("T4a",all((q-p)+(r-q)+(p-r)==0 for p,q,r in itertools.product(range(-2,3),repeat=3)) and sp.expand((b-a)+(c-b)+(a-c))==0)
d=lambda p:(p[1]-p[0],p[2]-p[1],p[0]-p[2])
rec("T4b",d((0,1,3))==(1,2,-3) and d((-10,-9,-7))==(1,2,-3) and d((5,5,5))==(0,0,0) and d((0,-1,-3))==(-1,-2,3) and sum((1,1,1))==3)
U=lambda C,dV: Fr(1,2)*C*dV*dV
rec("T5",U(1,1)==Fr(1,2) and U(100,1)==50 and U(100,-1)==50)
def metric_ok(l01,l02,l12):
    D=[[0,l01,l02],[l01,0,l12],[l02,l12,0]]
    return all(D[i][k]<=D[i][j]+D[j][k] for i,j,k in itertools.product(range(3),repeat=3)), sum(1 for _ in itertools.product(range(3),repeat=3))
rec("T6",metric_ok(1,1,1)==(True,27) and metric_ok(1,1,Fr(3,2))==(True,27) and Fr(3,2)/1!=1)
rec("T6x",metric_ok(1,1,2)[0] and not metric_ok(1,1,Fr(5,2))[0])
x=sp.symbols('x')
rec("T7",sp.Rational(2,3)*3==2 and all(2*v==Fr(2,3)*(3*v) for v in (Fr(0),Fr(1),Fr(-2),Fr(1,3),Fr(7,5))) and sp.expand(2*x-sp.Rational(2,3)*(3*x))==0 and sp.expand(3*x-2*x)!=0)
def net(edges,nv):
    gs=sp.symbols('g0:%d'%len(edges),positive=True); D=sp.zeros(len(edges),nv)
    for e,(i,j) in enumerate(edges): D[e,i]=-1; D[e,j]=1
    Lw=D.T*sp.diag(*gs)*D
    ns=Lw.nullspace()
    return len(ns)==1 and all(D*v==sp.zeros(len(edges),1) for v in ns)
rec("N1",net([(0,1),(1,2),(2,0)],3) and net([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],4))
json.dump(R,open(out,"x"),indent=1,sort_keys=True)
fails=[k_ for k_,v in R.items() if v["result"]!="PASS"]
print(len(R),"predicates;",len(R)-len(fails),"PASS;",len(fails),"FAIL",fails)
for k_ in sorted(R): print(k_,R[k_])
