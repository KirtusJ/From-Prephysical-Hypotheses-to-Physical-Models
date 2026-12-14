"""Challenger attempt4: F7's example and the ANSWERS/MAP tallies. Exact (Z[zeta8] as int 4-tuples, zeta^4=-1; sympy for one minimal polynomial).

PREDICATES (fixed before the run):
 F7_CLASS  A = H.diag(1, zeta8) satisfies D1 with d = 2 (entries 8th roots, A*A = 2I).
 F7_NOPER  A^t is not a scalar multiple of I for t = 1..2000 (exact).  [finite prefix only]
 F7_ALG    2cos(phi) for the eigenvalue ratio e^{i phi} of U: (tr U)^2/det U - 2 has a non-monic integer minimal polynomial,
           hence is not an algebraic integer, hence phi is not a rational multiple of pi: no exact projective period for any t.
 F7_CTRL   control: the plain Hadamard H has A^2 scalar (must be detected).
 TALLY     ANSWERS.md: 23 table entries = 2 ADDED + 6 FOLLOWS (3 scoped, i.e. mark has text after FOLLOWS) + 15 SILENT.
 MAPROWS   MAP.md: 8 rows, 6 with a non-"none" first cell.
Usage: python3 f7_tally.py <result-file>
"""
import sys,re
out=open(sys.argv[1],'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
def mul(a,b):
    p=[0]*7
    for i in range(4):
        for j in range(4): p[i+j]+=a[i]*b[j]
    return tuple(p[i]-(p[i+4] if i<3 else 0) for i in range(4))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def conj(a): return (a[0],-a[3],-a[2],-a[1])
Z=(0,0,0,0);O=(1,0,0,0);z=(0,1,0,0);mz=(0,-1,0,0);mO=(-1,0,0,0)
def mm(A,B): return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
A=[[O,z],[O,mz]]
Ad=[[conj(A[j][i]) for j in range(2)] for i in range(2)]
P('F7_CLASS A*A =',mm(Ad,A),'->',mm(Ad,A)==[[(2,0,0,0),Z],[Z,(2,0,0,0)]])
def first_scalar(A,T):
    X=A
    for t in range(1,T+1):
        if X[0][1]==Z and X[1][0]==Z and X[0][0]==X[1][1]: return t
        X=mm(X,A)
    return None
P('F7_NOPER first t<=2000 with A^t scalar:',first_scalar(A,2000))
P('F7_CTRL Hadamard first scalar power:',first_scalar([[O,O],[O,mO]],10))
import sympy as sp
x=sp.Symbol('x'); zeta=sp.exp(sp.I*sp.pi/4)
tr=(1-zeta)/sp.sqrt(2); det=-zeta
val=sp.nsimplify(sp.simplify(sp.expand(tr**2/det)-2))
mp=sp.minimal_polynomial(sp.sqrt(2)*0+ sp.simplify(sp.expand_complex(tr**2/det))-2,x)
P('F7_ALG 2cos(phi) =',sp.simplify(sp.expand_complex(tr**2/det))-2,'minimal polynomial',mp,'monic:',sp.Poly(mp,x).LC()==1)
base='../../../'
rows=[l for l in open(base+'ANSWERS.md') if l.startswith('|') and not l.startswith('|---') and not re.match(r'\|\s*(Question|Problem)\s*\|',l)]
marks=[l.split('|')[2].strip() for l in rows]
P('TALLY entries',len(marks),'ADDED',sum(m.startswith('ADDED') for m in marks),'FOLLOWS',sum(m.startswith('FOLLOWS') for m in marks),'scoped',sum(m.startswith('FOLLOWS') and m!='FOLLOWS' for m in marks),'SILENT',sum(m.startswith('SILENT') for m in marks))
mrows=[l for l in open(base+'MAP.md') if l.startswith('|') and not l.startswith('|---') and not l.startswith('| Row')]
P('MAPROWS',len(mrows),'with a stipulation',sum(l.split('|')[2].strip()!='none' for l in mrows))
out.close()
