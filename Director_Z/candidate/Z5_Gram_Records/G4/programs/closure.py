"""G3 objection O5 (closure of S2), Director Z6, 11 December 2026.

Map cell: records row (whether S2's records are made inside the class).

Space: walker steps A on 2 vertices and register steps C_0, C_1 on 2 vertices,
every entry in {0, 1, i, -1, -i}, with A*A = dA I and C_x*C_x = dC I, dA, dC in {1, 2}.
Arithmetic: Gaussian integers as Python int pairs; no float decides anything.

Predicates (written before the first run):
 P1  For every admissible A and every pair (C_0, C_1) of class steps of ONE degree dC,
     W = sum_x |x><x| (x) C_x has entries 0 or unit modulus and W*W = dC I.
 P2  For the same, X = (A (x) I) W has entries 0 or unit modulus, X*X = dA dC I,
     and every row and every column of X has exactly dA*dC non-zero entries.
 P3  Control, forced to fail: C_0 of degree 2 and C_1 of degree 1 gives W*W != scalar * I
     for every such pair (W*W is diag(2,2,1,1) up to order).
 P4  Coverage is printed: the number of admissible A, of C of each degree, and of triples tested.
"""
import itertools, sys
G=[(0,0),(1,0),(0,1),(-1,0),(0,-1)]
mul=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
conj=lambda a:(a[0],-a[1])
add=lambda a,b:(a[0]+b[0],a[1]+b[1])
def mm(X,Y):
    n=len(X);m=len(Y[0]);k=len(Y)
    out=[[(0,0)]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            s=(0,0)
            for l in range(k): s=add(s,mul(X[i][l],Y[l][j]))
            out[i][j]=s
    return out
def adj(X): return [[conj(X[j][i]) for j in range(len(X))] for i in range(len(X[0]))]
def scalar(X,c): return all(X[i][j]==((c,0) if i==j else (0,0)) for i in range(len(X)) for j in range(len(X)))
def mats(n):
    for e in itertools.product(G,repeat=n*n): yield [list(e[i*n:(i+1)*n]) for i in range(n)]
steps={1:[],2:[]}
for M in mats(2):
    P=mm(adj(M),M)
    for d in (1,2):
        if scalar(P,d): steps[d].append(M)
def W_of(C0,C1):
    W=[[(0,0)]*4 for _ in range(4)]
    for x,C in ((0,C0),(1,C1)):
        for r in range(2):
            for s in range(2): W[2*x+r][2*x+s]=C[r][s]
    return W
def kronI(A):
    X=[[(0,0)]*4 for _ in range(4)]
    for x in range(2):
        for y in range(2):
            for r in range(2): X[2*x+r][2*y+r]=A[x][y]
    return X
unit=lambda a:a==(0,0) or a[0]*a[0]+a[1]*a[1]==1
out=sys.argv[1]; f=open(out,'x')
p1=p2=True; n=0
for dA in (1,2):
  for A in steps[dA]:
    for dC in (1,2):
      for C0 in steps[dC]:
        for C1 in steps[dC]:
          n+=1
          W=W_of(C0,C1)
          if not(all(unit(e) for r in W for e in r) and scalar(mm(adj(W),W),dC)): p1=False
          X=mm(kronI(A),W)
          ok=all(unit(e) for r in X for e in r) and scalar(mm(adj(X),X),dA*dC)
          ok=ok and all(sum(e!=(0,0) for e in X[i])==dA*dC for i in range(4))
          ok=ok and all(sum(X[i][j]!=(0,0) for i in range(4))==dA*dC for j in range(4))
          if not ok: p2=False
p3=True; nc=0
for C0 in steps[2]:
  for C1 in steps[1]:
    nc+=1; P=mm(adj(W_of(C0,C1)),W_of(C0,C1))
    if any(scalar(P,c) for c in range(0,5)): p3=False
f.write(f"steps degree1={len(steps[1])} degree2={len(steps[2])}\ntriples tested={n}\ncontrol pairs={nc}\n")
f.write(f"P1 {'PASS' if p1 else 'FAIL'}\nP2 {'PASS' if p2 else 'FAIL'}\nP3 {'PASS' if p3 else 'FAIL'}\nP4 PASS (coverage printed)\n")
f.close(); print(open(out).read())
