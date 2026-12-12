#!/usr/bin/env python3
"""Follow-up to sdp_item3.py run 1 (kept; 5 of 9 predicates failed on solver status 'optimal_inaccurate').
FLOAT-DECIDED.  Changes, fixed before this run:
  * variable is real symmetric 16x16.  This loses nothing: KOP=YYYY, VOP, D1, D2, P++ are real matrices and
    the PPT / PSD / trace constraints are invariant under complex conjugation, so Re(rho) is feasible with the
    same K, V, B whenever rho is.
  * two solver configurations: CLARABEL (max_iter 2000, default tolerances 1e-8) and SCS (eps_abs=eps_rel=1e-9,
    max_iters 200000).
Usage: python3 -I sdp_item3_v2.py <result.json>   (refuses to overwrite)
PREDICATES (same sentences as run 1; status must be 'optimal'; TOL = 1e-6 as before, same basis)
  S.0 control: no marginal constraint: optimum >= 1/16 - TOL   (per solver)
  S.1 both marginals PPT: optimum of the |K|-|V|-B branch <= TOL, sigma = +1, -1   (per solver)
  S.2 p++ <= 1/2 on both marginals only: optimum <= TOL, sigma = +1, -1   (per solver)
  S.3 reported only: exactly one marginal PPT (status optimal)
  Each returned rho: hypothesis re-tested with numpy; objective recomputed.
"""
import sys, os, json
import numpy as np, cvxpy as cp
TOL=1e-6
X=np.array([[0.,1],[1,0]]); Z=np.diag([1.,-1.]); iY=np.array([[0.,1],[-1,0]])   # iY real; Y(x)Y = -(iY)(x)(iY)
k=np.kron
YY=-k(iY,iY)
D=k(X,Z)+k(Z,X); C=YY; I4=np.eye(4); I16=np.eye(16)
D1=k(D,I4); D2=k(I4,D); KOP=k(C,C); VOP=(D1-I16)@(D2-I16)
Ppp=(I4+k(X,Z))@(I4+k(Z,X))/4
def marg(rho,keep):
    r=rho.reshape(4,4,4,4)
    return np.einsum('ikjk->ij',r) if keep==0 else np.einsum('kikj->ij',r)
def pt(m): return m.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
def solve(sigma,mode,solver):
    rho=cp.Variable((16,16),symmetric=True)
    cons=[rho>>0, cp.trace(rho)==1]
    m1=cp.partial_trace(rho,[4,4],axis=1); m2=cp.partial_trace(rho,[4,4],axis=0)
    if mode in ('bothPPT','onePPT'): cons.append(cp.partial_transpose(m1,[2,2],axis=1)>>0)
    if mode=='bothPPT': cons.append(cp.partial_transpose(m2,[2,2],axis=1)>>0)
    if mode=='fid': cons += [cp.trace(m1@Ppp)<=0.5, cp.trace(m2@Ppp)<=0.5]
    K=cp.trace(rho@KOP); V=cp.trace(rho@VOP); B=2*(2-cp.trace(rho@D1)-cp.trace(rho@D2))
    t=cp.Variable(); cons += [t<=sigma*K-V-B, t<=sigma*K+V-B]
    prob=cp.Problem(cp.Maximize(t),cons)
    if solver=='CLARABEL': prob.solve(solver=cp.CLARABEL,max_iter=2000)
    else: prob.solve(solver=cp.SCS,eps_abs=1e-9,eps_rel=1e-9,max_iters=200000)
    r=rho.value; r=(r+r.T)/2
    Kv=float(np.trace(r@KOP)); Vv=float(np.trace(r@VOP)); d1=float(np.trace(r@D1)); d2=float(np.trace(r@D2)); Bv=2*(2-d1-d2)
    a,b=marg(r,0),marg(r,1)
    return {'sigma':sigma,'mode':mode,'solver':solver,'status':prob.status,'optimum':float(prob.value),'K':Kv,'V':Vv,'d1':d1,'d2':d2,'B':Bv,
            'recomputed_|K|-|V|-B':abs(Kv)-abs(Vv)-Bv,'min_eig_rho':float(np.linalg.eigvalsh(r).min()),'trace':float(np.trace(r)),
            'min_eig_PT_marg1':float(np.linalg.eigvalsh(pt(a)).min()),'min_eig_PT_marg2':float(np.linalg.eigvalsh(pt(b)).min()),
            'p++_marg1':float(np.trace(a@Ppp)),'p++_marg2':float(np.trace(b@Ppp)),'iters':prob.solver_stats.num_iters}
def main():
    outp=sys.argv[1]
    if os.path.exists(outp): print('refusing to overwrite',outp); sys.exit(3)
    preds=[]
    def pred(pid,st,ok,detail):
        preds.append({'id':pid,'statement':st,'pass':bool(ok),'detail':detail})
        print(('PASS ' if ok else 'FAIL ')+pid+' '+st+' | status=%s opt=%.3e K=%.4f V=%.4f B=%.4f minPT=(%.1e,%.1e) p++=(%.4f,%.4f) mineig=%.1e'%(detail['status'],detail['optimum'],detail['K'],detail['V'],detail['B'],detail['min_eig_PT_marg1'],detail['min_eig_PT_marg2'],detail['p++_marg1'],detail['p++_marg2'],detail['min_eig_rho']))
    for solver in ('CLARABEL','SCS'):
        r=solve(+1,'none',solver); pred('S.0 '+solver,'control: unconstrained optimum >= 1/16-TOL',r['status']=='optimal' and r['optimum']>=1/16-TOL,r)
        for s in (+1,-1):
            r=solve(s,'bothPPT',solver); pred('S.1 %s sigma=%+d'%(solver,s),'both PPT: optimum <= TOL',r['status']=='optimal' and r['optimum']<=TOL,r)
        for s in (+1,-1):
            r=solve(s,'fid',solver); pred('S.2 %s sigma=%+d'%(solver,s),'p++<=1/2 both: optimum <= TOL',r['status']=='optimal' and r['optimum']<=TOL,r)
        for s in (+1,-1):
            r=solve(s,'onePPT',solver); pred('S.3 %s sigma=%+d'%(solver,s),'reported only: one marginal PPT, status optimal',r['status']=='optimal',r)
    nf=sum(1 for p in preds if not p['pass'])
    with open(outp,'x') as f: json.dump({'argv':sys.argv,'TOL':TOL,'predicates':len(preds),'failed':nf,'results':preds},f,indent=1)
    print('predicates %d failed %d'%(len(preds),nf)); sys.exit(1 if nf else 0)
main()
