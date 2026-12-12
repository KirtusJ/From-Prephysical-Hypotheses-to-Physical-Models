#!/usr/bin/env python3
"""Follow-up exact certificate for item 3 (added after sdp_item3 run 1 failed on solver status; that run is kept).
Usage: python3 -I own_followup.py <result.json>   (refuses to overwrite).  Exact sympy rationals only.
PREDICATES (fixed before the first run)
  F.1 the ++ graph projector P++ = (I+XZ)(I+ZX)/4 has rank 1 and both one-coin reductions equal I/2
  F.2 the partial transpose of P++ has eigenvalues {1/2: 3, -1/2: 1}  (so tr(sigma P++) <= 1/2 for PPT sigma)
  F.3 operator identity  2(2 - D1 - D2) = 4(P1+P2) + 4(I/2 - P++_1) + 4(I/2 - P++_2),  P = -- projector
  F.4 4(P1+P2) -+ (C1C2 - (D1-I)(D2-I)) PSD (restated from own_check 3.4, recomputed here)
  => for any four-coin state with p++ <= 1/2 on each one-copy marginal:  B -+ (K-V) >= 0, hence |K| <= |V| + B.
  F.5 tightness: F(x)F has K=V=B=0; and a both-PPT state with |K| = |V| + B > 0 exists:
      rho = [P++(x)P-- + P--(x)P++]/2 gives K=1, V=-3, B=4 (|K| = 1 < 7; not tight) -- reported, and
      rho2 = (P++ + P+-)/2 (x) (P++ + P+-)/2 : report K, V, B and PPT of marginal.
"""
import sys, os, json
import sympy as sp
R=sp.Rational
I2=sp.eye(2); X=sp.Matrix([[0,1],[1,0]]); Z=sp.Matrix([[1,0],[0,-1]]); Y=sp.Matrix([[0,-sp.I],[sp.I,0]])
def kron(*ms):
    o=ms[0]
    for m in ms[1:]: o=sp.kronecker_product(o,m)
    return o
I4=sp.eye(4); I16=sp.eye(16)
XZ=kron(X,Z); ZX=kron(Z,X); C=kron(Y,Y); D=XZ+ZX
proj={(a,b):(I4+a*XZ)*(I4+b*ZX)/4 for a in (1,-1) for b in (1,-1)}
Ppp=proj[(1,1)]; Pmm=proj[(-1,-1)]
def ptrans(M):
    Rm=sp.zeros(4,4)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2): Rm[2*a+d,2*c+b]=M[2*a+b,2*c+d]
    return Rm
def psd(M):
    lam=sp.symbols('lam'); cs=sp.Matrix(M).charpoly(lam).all_coeffs()
    return M==M.H and all(c*(-1)**k>=0 for k,c in enumerate(cs))
res=[]
def pred(i,s,ok,d=None):
    res.append({'id':i,'statement':s,'pass':bool(ok),'detail':d}); print(('PASS ' if ok else 'FAIL ')+i+' '+s+('' if d is None else ' | '+str(d)))
outp=sys.argv[1]
if os.path.exists(outp): print('refusing to overwrite'); sys.exit(3)
redA=sp.Matrix(2,2,lambda i,j: sum(Ppp[2*i+k,2*j+k] for k in range(2))); redB=sp.Matrix(2,2,lambda i,j: sum(Ppp[2*k+i,2*k+j] for k in range(2)))
pred('F.1','P++ rank 1, reductions I/2',Ppp.rank()==1 and redA==I2/2 and redB==I2/2)
evs=ptrans(Ppp).eigenvals()
pred('F.2','PT(P++) eigenvalues {1/2:3, -1/2:1}',evs=={R(1,2):3,R(-1,2):1},str(evs))
D1=kron(D,I4); D2=kron(I4,D); P1=kron(Pmm,I4); P2=kron(I4,Pmm); Q1=kron(Ppp,I4); Q2=kron(I4,Ppp)
pred('F.3','2(2-D1-D2) = 4(P1+P2) + 4(I/2-P++_1) + 4(I/2-P++_2)', 2*(2*I16-D1-D2)==4*(P1+P2)+4*(I16/2-Q1)+4*(I16/2-Q2))
Delta=kron(C,C)-(D1-I16)*(D2-I16)
pred('F.4','4(P1+P2) -+ Delta PSD',psd(4*(P1+P2)-Delta) and psd(4*(P1+P2)+Delta))
def vals(rho):
    K=(rho*kron(C,C)).trace(); V=(rho*(D1-I16)*(D2-I16)).trace(); B=2*(2-(rho*D1).trace()-(rho*D2).trace()); return K,V,B
m=(Ppp+proj[(1,-1)])/2
rep={'F(x)F':str(vals(kron((I4+D/2)/4,(I4+D/2)/4))),'opposite':str(vals((kron(Ppp,Pmm)+kron(Pmm,Ppp))/2)),'(P++ + P+-)/2 squared':str(vals(kron(m,m)))+' PPT=%s'%psd(ptrans(m))}
K,V,B=vals(kron(m,m))
pred('F.5','tightness report: (P++ + P+-)/2 (x) same is both-PPT with |K| = |V| + B',psd(ptrans(m)) and abs(K)==abs(V)+B,str(rep))
nf=sum(1 for r in res if not r['pass'])
json.dump({'argv':sys.argv,'predicates':len(res),'failed':nf,'results':res},open(outp,'x'),indent=1)
print('predicates %d failed %d'%(len(res),nf)); sys.exit(1 if nf else 0)
