"""Vacuum and single-photon record tests. No downloaded inputs."""
import itertools as it
import json
import math
from pathlib import Path
import numpy as np
from flint import arb, ctx
from scipy.integrate import quad
from scipy.optimize import linprog

BITS = (-1, 1)
# +1 for even (no click), -1 for odd. A table leaf lists S_M,N_M,S_R,N_R.
LEAVES = list(it.product(BITS, repeat=4))
PAIRS = [(i,j) for i in (0,1) for j in (2,3)]
RECORDS = [(i,j,x,y) for i,j in PAIRS for x,y in it.product(BITS,repeat=2)]
MARG = np.array([[int(l[i]==x and l[j]==y) for l in LEAVES] for i,j,x,y in RECORDS])
R = [None, 0, 1, -1, 16, -16]


def check(x, message):
    if not x:
        raise RuntimeError(message)


def optical(A, B):
    # Split the one-quantum sector by two passive rotations. In the
    # momentum-real basis, compute the sign off-diagonal by quadrature.
    c = 2*quad(lambda x: math.sqrt(2/math.pi)*x*math.exp(-x*x), 0, np.inf,
               epsabs=1e-13,epsrel=1e-13)[0]
    S, N = np.array([[0,c],[c,0]]),np.diag([1.,-1.])
    eye = np.eye(2)
    ops = [np.kron(np.kron((eye+x*(S if i==0 else N))/2,
                           (eye+y*(S if j==2 else N))/2),eye)
           for i,j,x,y in RECORDS]
    u, v = np.eye(8)[0],np.zeros(8)
    ang = math.acos(math.sqrt(A))
    rot = math.acos(math.sqrt(B/(1-A)))
    v[4],v[2],v[1] = math.cos(ang), math.sin(ang)*math.cos(rot), math.sin(ang)*math.sin(rot)
    iso = np.array([u,v]).T
    effects = np.array([iso.T @ E @ iso for E in ops])
    src = np.array([[1.,0.] if r is None else np.array([r,1])/math.hypot(r,1) for r in R])
    rows = np.einsum('li,kij,lj->lk',src,effects,src)
    check(np.min(rows)>-1e-13 and np.max(abs(rows.reshape(6,4,4).sum(axis=2)-1))<1e-13,
          'observation probabilities')
    return rows, effects


def joint(A,B):
    # Candidate positive operator table on the two-dimensional input.
    a,b = math.sqrt(2*A/math.pi),math.sqrt(2*B/math.pi)
    parent = []
    for s,n,t,m in LEAVES:
        if n==m==1:
            g = np.array([[1,a*s+b*t],[a*s+b*t,1-A-B+2*a*b*s*t]])/4
        else:
            mass = A if (n,m)==(-1,1) else B if (n,m)==(1,-1) else 0
            g = np.diag([0,mass/4])
        parent.append(g)
    g = np.array(parent)
    err = np.max(abs(np.einsum('ji,ikl->jkl',MARG,g)-optical(A,B)[1]))
    check(err<1e-13,'parent aggregation')
    return float(np.linalg.eigvalsh(g).min())


def counterfeit():
    # Context-independent answers for each source separately.
    # No consistency constraint on alternative mixtures of those sources.
    k = math.sqrt(2/(3*math.pi))
    plans = []
    for r in R:
        q = 0 if r is None else 1/(1+r*r)
        p = q/3
        n = 1-2*p
        m = 0 if r is None else 2*r*k*q
        corr = 2*k*k*q
        row = []
        for s,first,t,second in LEAVES:
            if first==second==-1:
                value = 0
            elif r in (None,0):
                value = (n if first==second==1 else p)*(1+corr*s*t)/4
            elif first==second==1:
                value = (n+(m-math.copysign(p,r))*(s+t)+corr*s*t)/4
            else:
                local = s if first==-1 else t
                value = p/2 if local==math.copysign(1,r) else 0
            row.append(value)
        plans.append(row)
    return np.array(plans)


MIX = np.array([[-1,-1,1,1,0,0],[-256,-1,-16,16,257,0],[-256,-1,16,-16,0,257]])
DEN = np.array([2,273,273])


def lp(rows, mixed, same=False):
    mask = [i%2 == j%2 or not same for i,j,_,_ in RECORDS]
    A = np.kron(np.eye(6),MARG[mask])
    b = rows[:,mask].ravel()
    if mixed:
        A = np.vstack([A, np.kron(MIX/DEN[:,None],np.eye(16))])
        b = np.r_[b,np.zeros(48)]
    sol = linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    if sol.success:
        check(abs(A@sol.x-b).max()<1e-10, 'LP primal')
    return int(sol.status)


def stats(rows):
    def w(i,j,x,y):
        return (x+y)/2 if (i,j)==(0,2) else 0
    L = (rows[2]-rows[3]) @ np.array([w(*r) for r in RECORDS])
    S = sum(rows[0,i] for i,(j,k,x,y) in enumerate(RECORDS) if (j,k)==(0,2) and x==y)
    Q = rows[1,RECORDS.index((1,3,1,1))]
    V = 1-rows[0,RECORDS.index((1,3,1,1))]
    return dict(L=L,S=S,Q=Q,V=V,excess=L-S-Q-(1-Q)/16-15*V)


def run():
    ctx.prec=160
    pi=arb.pi()
    k=(2/(3*pi)).sqrt()
    margin=2*k-arb(7)/8
    check(margin>arb('.0463'),'finite gap')
    ideal,ops=optical(1/3,1/3)
    plan=counterfeit()
    err=float(abs(plan @ MARG.T - ideal).max())
    check(err<1e-13 and plan.min()>=0,'classical control')
    check(abs(MIX @ ideal).max()<1e-12,'operational mixtures')
    tv=abs(MIX @ plan).sum(axis=1)/(2*DEN)
    check(max(tv)>float(margin)/36.125,'mixtures conflict')
    data=stats(ideal)
    check(abs(data['excess']-float(margin))<1e-13,'finite test')
    # Paired perturbations of one rule only. Numerical LP is secondary.
    ctrl,_=optical(.3,.3)
    trials=[lp(ideal,True),lp(ideal,False),lp(ideal,True),lp(ctrl,True)]
    check(trials==[2,0,2,0], 'LP adverse and recovery')
    same_only=[lp(ideal,True,True),lp(ideal,False,True),lp(ctrl,True,True)]
    check(same_only==[2,0,0],'two contexts')
    # A different counterfeit uses independent response draws on SS and NN.
    keep = [i%2 == j%2 for i,j,_,_ in RECORDS]
    factor = np.array([[row[RECORDS.index((0,2,s,t))]*row[RECORDS.index((1,3,n,m))]
                        for s,n,t,m in LEAVES] for row in ideal])
    check(abs((factor @ MARG.T - ideal)[:,keep]).max()<1e-13,'pair coupling')
    check(abs(MIX @ factor).max()>1e-3,'alternative coupling fails equivalences')
    boundary=math.pi/(math.pi+2)
    eig=[joint(.3,.3),joint(boundary/2,boundary/2),joint(1/3,1/3),joint(.2,.4)]
    check(eig[0]>-1e-13 and abs(eig[1])<1e-13 and eig[2]<-.005 and eig[3]>-1e-13,'effects')
    # Each triple is obtained by assigning its three distinct requests
    # to the three physical outputs. Check pair effects regardless of state.
    for subset in it.combinations(range(4),3):
        for j,k0 in PAIRS:
            if j in subset and k0 in subset:
                # Any permutation of three output ports fixes both columns.
                order=[subset.index(j),subset.index(k0)]
                order += [i for i in range(3) if i not in order]
                v=np.zeros(8)
                v[[1,2,4]]=1/math.sqrt(3)
                check(np.array_equal(v.reshape(2,2,2).transpose(order).ravel(),v),'symmetry')
    # Spin-state tests from the simulated optical effects, without conditioning.
    def corr(F,q):
        X=np.array([[0,1],[1,0]])
        psi=np.array([math.sqrt(1-q),0,0,math.sqrt(q)])
        return psi @ np.kron(X,F) @ psi
    q=1/8
    retained_sign=sum(y*op for op,(i,j,x,y) in zip(ops,RECORDS) if (i,j)==(0,2))
    memory=corr(retained_sign,q)
    check(abs(memory-float(k)*math.sqrt(7)/4)<1e-13 and memory-q>.17,'memory')
    _,op=optical(.5,.25)
    sign=sum(x*e for e,(i,j,x,y) in zip(op,RECORDS) if (i,j)==(0,2))
    a=corr(sign,q)
    def zpar(corrected):
        F=sum(x*(y if corrected else 1)*e for e,(i,j,x,y) in zip(op,RECORDS) if (i,j)==(1,3))
        return (1-q)*F[0,0]-q*F[1,1]
    scores=[2*(5*a+12*zpar(v))/13 for v in [False,True]]
    ref=2*(5*arb(7).sqrt()/(4*pi.sqrt())+12*arb(15)/16)/13
    check(scores[0]<2<scores[1] and ref>arb('2.017') and abs(float(ref)-scores[1])<1e-13,'all runs')
    out=dict(equal_thirds=data,margin=str(margin),tv_lower_bound=str(margin/arb('36.125')),
             table_threshold=str(pi/(pi+2)),spectrum_minima=eig,
             trials=trials,two_context_trials=same_only,counterfeit_max_error=err,counterfeit_mixture_tv=tv.tolist(),
             memory=dict(correlation=memory,limit=q),all_runs=scores,
             preparation_order=['vacuum','one','plus','minus','up','down'],
             observation_order=RECORDS,observations=ideal.tolist(),leaf_order=LEAVES,
             counterfeit=plan.tolist())
    print(json.dumps({k:v for k,v in out.items() if k not in
                     ['observation_order','observations','leaf_order','counterfeit']},indent=2))
    Path('table.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    run()
