#!/usr/bin/env python3
"""Item 3 search: is there a four-coin state, both one-copy marginals PPT (= separable for two qubits),
with |K| > |V| + B ?   FLOAT-DECIDED (cvxpy + CLARABEL); every other decision of this review is exact.

Usage: python3 -I sdp_item3.py <result.json>   (refuses to overwrite)

Copy order (A1,B1,A2,B2).  D=XZ+ZX, C=YY per copy; K=<C1C2>, V=<(D1-I)(D2-I)>, d_i=<D_i>, B=2(2-d1-d2).
|K|-|V|-B is not concave; it is the max over sigma=+-1 of  min(sigma K - V, sigma K + V) - B, each concave.
Variable: 16x16 complex Hermitian rho >= 0, tr rho = 1 (no reality assumption).

PREDICATES (fixed before the first run)
  S.0 control, known answer: with NO marginal constraint the optimum of sigma=+1 is >= 1/16 - TOL
      (G(x)G attains 1/16), i.e. the search can find a violation when one exists.
  S.1 hypothesis of the note ("both one-copy marginals separable" -> both PPT): optimum <= TOL for sigma=+1, -1.
  S.2 weaker hypothesis actually used by the proof (p++ <= 1/2 on each marginal, no PPT): optimum <= TOL, both sigma.
  S.3 one marginal PPT only (outside the hypothesis; reported, not a claim of the note): optimum reported.
  S.4 |K-V| <= B itself: max of +-(K-V) - B under both-PPT <= TOL.
  For each returned rho the hypothesis is re-tested with numpy (min eig of rho, trace, min eig of each marginal's
  partial transpose, p++ of each marginal) and the objective recomputed from rho.
TOL = 1e-6: basis = 100 x CLARABEL's default feasibility/gap tolerance (1e-8); the measured optimum is reported
so the reader can use another threshold.
"""
import sys, os, json, itertools
import numpy as np, cvxpy as cp
TOL = 1e-6
I2=np.eye(2); X=np.array([[0,1],[1,0]],dtype=complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.0,-1.0]).astype(complex)
k=np.kron
D=k(X,Z)+k(Z,X); C=k(Y,Y); I4=np.eye(4); I16=np.eye(16)
D1=k(D,I4); D2=k(I4,D); KOP=k(C,C); VOP=(D1-I16)@(D2-I16)
Ppp=(I4+k(X,Z))@(I4+k(Z,X))/4
def marg(rho,keep):
    r=rho.reshape(4,4,4,4)
    return np.einsum('ikjk->ij',r) if keep==0 else np.einsum('kikj->ij',r)
def pt(m):
    return m.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
def solve(sigma, mode, objective='abs'):
    rho=cp.Variable((16,16),hermitian=True)
    cons=[rho>>0, cp.real(cp.trace(rho))==1]
    m1=cp.partial_trace(rho,[4,4],axis=1); m2=cp.partial_trace(rho,[4,4],axis=0)
    if mode in ('bothPPT','onePPT'):
        cons.append(cp.partial_transpose(m1,[2,2],axis=1)>>0)
    if mode=='bothPPT':
        cons.append(cp.partial_transpose(m2,[2,2],axis=1)>>0)
    if mode=='fid':
        cons += [cp.real(cp.trace(m1@Ppp))<=0.5, cp.real(cp.trace(m2@Ppp))<=0.5]
    K=cp.real(cp.trace(rho@KOP)); V=cp.real(cp.trace(rho@VOP))
    B=2*(2-cp.real(cp.trace(rho@D1))-cp.real(cp.trace(rho@D2)))
    t=cp.Variable()
    if objective=='abs':
        cons += [t<=sigma*K-V-B, t<=sigma*K+V-B]
    else:
        cons += [t<=sigma*(K-V)-B]
    prob=cp.Problem(cp.Maximize(t),cons)
    prob.solve(solver=cp.CLARABEL)
    r=rho.value; r=(r+r.conj().T)/2
    Kv=np.trace(r@KOP).real; Vv=np.trace(r@VOP).real; d1=np.trace(r@D1).real; d2=np.trace(r@D2).real; Bv=2*(2-d1-d2)
    a,b=marg(r,0),marg(r,1)
    rec={'sigma':sigma,'mode':mode,'objective':objective,'status':prob.status,'optimum':float(prob.value),
         'K':Kv,'V':Vv,'d1':d1,'d2':d2,'B':Bv,'recomputed_|K|-|V|-B':abs(Kv)-abs(Vv)-Bv,
         'min_eig_rho':float(np.linalg.eigvalsh(r).min()),'trace':float(np.trace(r).real),
         'min_eig_PT_marg1':float(np.linalg.eigvalsh(pt(a)).min()),'min_eig_PT_marg2':float(np.linalg.eigvalsh(pt(b)).min()),
         'p++_marg1':float(np.trace(a@Ppp).real),'p++_marg2':float(np.trace(b@Ppp).real),
         'solver':'CLARABEL','cvxpy':cp.__version__,
         'solver_stats':{'iters':prob.solver_stats.num_iters,'solve_time':prob.solver_stats.solve_time}}
    return rec
def main():
    outp=sys.argv[1]
    if os.path.exists(outp): print('refusing to overwrite',outp); sys.exit(3)
    recs=[]; preds=[]
    def pred(pid,st,ok,detail):
        preds.append({'id':pid,'statement':st,'pass':bool(ok),'detail':detail}); print(('PASS ' if ok else 'FAIL ')+pid+' '+st+' | '+str(detail))
    r=solve(+1,'none'); recs.append(r)
    pred('S.0','control: unconstrained optimum >= 1/16 - TOL (search finds a violation)', r['status']=='optimal' and r['optimum']>=1/16-TOL, r)
    for s in (+1,-1):
        r=solve(s,'bothPPT'); recs.append(r)
        pred('S.1 sigma=%+d'%s,'both marginals PPT: optimum of |K|-|V|-B branch <= TOL', r['status']=='optimal' and r['optimum']<=TOL, r)
    for s in (+1,-1):
        r=solve(s,'fid'); recs.append(r)
        pred('S.2 sigma=%+d'%s,'p++<=1/2 on both marginals (no PPT): optimum <= TOL', r['status']=='optimal' and r['optimum']<=TOL, r)
    for s in (+1,-1):
        r=solve(s,'onePPT'); recs.append(r)
        pred('S.3 sigma=%+d'%s,'reported only: one marginal PPT; status optimal', r['status']=='optimal', r)
    for s in (+1,-1):
        r=solve(s,'bothPPT',objective='diff'); recs.append(r)
        pred('S.4 sigma=%+d'%s,'both PPT: max sigma(K-V)-B <= TOL', r['status']=='optimal' and r['optimum']<=TOL, r)
    nf=sum(1 for p in preds if not p['pass'])
    with open(outp,'x') as f: json.dump({'argv':sys.argv,'TOL':TOL,'predicates':len(preds),'failed':nf,'results':preds},f,indent=1)
    print('predicates %d failed %d'%(len(preds),nf)); sys.exit(1 if nf else 0)
main()
