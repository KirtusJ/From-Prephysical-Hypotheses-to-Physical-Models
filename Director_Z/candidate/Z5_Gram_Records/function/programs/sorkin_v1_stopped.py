"""Z5 FUNCTION, prediction P4: no third-order interference under S3, records included.
Director Z6, 11 December 2026. Map cell: probability-rule row (a consequence of S3 that could fail inside the model).
Setting: every 2x2 walker step of the class with fourth-root gains and degree 2, and every register coin pair
(C_0, C_1) of one degree, as in S2 (C_x acts on a 2-vertex register, controlled by the walker vertex x); a run of
t = 3 ticks: walk, write, walk; histories are walker paths of length 3 with the register vertex they leave.
For each end vertex y, the histories ending at y are split into every ordered partition into three non-empty
disjoint events A, B, C (all histories assigned), and
   I3 = w(ABC) - w(AB) - w(AC) - w(BC) + w(A) + w(B) + w(C),  w(S) = || sum_{h in S} amp(h) r(h) ||^2   (S3).
Arithmetic: Gaussian integers (exact).
Predicates (before the first run):
 S1  I3 = 0 for every carrier, register pair, start, end vertex and partition (count of cases printed).
 S2  control, forced to fail: with the count weight w_c(S) = |S| ... I3 is also 0 (the count is additive), so the
     forced control is instead the CUBIC weight w3(S) = |sum amp|^3-type? -- not integer; use w4(S) = (||.||^2)^2,
     a quartic rule: some case has I3 != 0.
 S3  coverage: at least one partition with every two-event term non-zero interference (w(AB) != w(A)+w(B)), so
     second-order interference is present where third-order vanishes.
"""
import itertools, sys
G=[(1,0),(0,1),(-1,0),(0,-1)]
mul=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
add=lambda a,b:(a[0]+b[0],a[1]+b[1])
def steps():
    out=[]
    for e in itertools.product(G,repeat=4):
        a,b,c,d=e
        # columns orthogonal: conj(a) b + conj(c) d = 0
        s=add(mul((a[0],-a[1]),b),mul((c[0],-c[1]),d))
        if s==(0,0): out.append(((a,b),(c,d)))
    return out
St=steps()
def hist(A,C0,C1,x0):
    # tick1: walk x0->x1 gain A[x1][x0]; tick2: register r0=0 -> r via C_{x1}; tick3: walk x1->x2
    H=[]
    for x1 in (0,1):
        for r in (0,1):
            for x2 in (0,1):
                g=mul(mul(A[x1][x0],(C0,C1)[x1][r][0]),A[x2][x1]); H.append((x2,r,g))
    return H
def w(S,quartic=False):
    v=[(0,0),(0,0)]
    for (_,r,g) in S: v[r]=add(v[r],g)
    n=sum(a*a+b*b for a,b in v)
    return n*n if quartic else n
def I3(A_,B_,C_,q=False):
    return w(A_+B_+C_,q)-w(A_+B_,q)-w(A_+C_,q)-w(B_+C_,q)+w(A_,q)+w(B_,q)+w(C_,q)
cases=0; s1=True; s2=False; s3=False
for A in St:
  for C0 in St:
    for C1 in St:
      for x0 in (0,1):
        H=hist(A,C0,C1,x0)
        for y in (0,1):
          Hy=[h for h in H if h[0]==y]
          n=len(Hy)
          for lab in itertools.product(range(3),repeat=n):
            if len(set(lab))<3: continue
            P=[[h for h,l in zip(Hy,lab) if l==k] for k in range(3)]
            cases+=1
            if I3(*P)!=0: s1=False
            if I3(*P,q=True)!=0: s2=True
            if all(w(P[i]+P[j])!=w(P[i])+w(P[j]) for i,j in ((0,1),(0,2),(1,2))): s3=True
f=open(sys.argv[1],'x')
f.write(f"class 2x2 steps (fourth roots, degree 2): {len(St)}\ncases (carrier, registers, start, end, partition): {cases}\n")
for n,o in (("S1",s1),("S2",s2),("S3",s3)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
