"""Additional nested regression checks for the 22-page SHA eb036c70 bundle.
Usage: python -O verify_extension.py path/to/results. Needs NumPy only.
"""
import sys,json,math,copy
from pathlib import Path
import numpy as np
def need(test,key):
    if not test:raise ValueError(key)
def equal(observed,expected,key):
    need(type(observed) in (int,float) and math.isfinite(observed)
         and abs(observed-expected)<1.e-12,key)
def check(folder):
    load=lambda i:json.loads((folder/f'replay_0{i}_results.json').read_text())
    r=load(5)
    blocks=r['fluctuation_work_certification']
    x=np.array([[0.,1],[1,0]])
    H=np.zeros((4,4));H[1:3,1:3]=[[2,1],[1,2]];H[3,3]=4
    Q=np.kron(np.diag([.5,1]),x)
    W=np.array([[0.,1],[1,1]])
    def fixture(H,Q):
        E,R=np.linalg.eigh(H)
        g=R[:,0]
        w=Q@g
        U=np.stack([g,w/np.linalg.norm(w)],axis=1)
        restricted=U.T@Q@U
        need(np.linalg.norm(Q@U-U@restricted)<1.e-13,'pair invariance')
        z,V=np.linalg.eigh(Q)
        norm=np.max(np.abs(z))
        chi=2*np.sum(np.square(R[:,1:].T@w)/(E[1:]-E[0]))
        work=V[:,-1]@H@V[:,-1]-E[0]
        return (w@w/norm**2,norm,np.linalg.norm(restricted,2),chi*work/norm**2,z)
    a=fixture(H,Q)
    b=fixture(np.diag([0.,1.]),W)
    need(np.isclose(a[4][0],-a[4][-1]) and a[2]<a[1] and a[0]<1,'global sign counterexample')
    need(abs(b[2]-b[1])<1.e-14 and b[4][0]>-b[1] and b[0]<1,'restricted norm counterexample')
    H[1:3,1:3]=[[3,1],[1,1]];H[3,3]=2
    Q=np.kron(np.eye(2),x)
    v=np.eye(4)[:,0]
    det=np.linalg.det(np.stack([v,Q@v,H@Q@v,Q@H@Q@v],axis=1))
    equal(float(det),1.,'joint rank')
    def check5(d):
        f=d['fluctuation_work_certification']
        for key,items in [('thm12a_invariance_counterexample',dict(V=a[0],q_star=a[1],restricted_norm=a[2])),
             ('thm12a_norm_counterexample',dict(V=b[0],q_star_phi=b[1],I_work=b[3])),
             ('d4_counterexample',dict(krylov_det=det))]:
            for k,expected in items.items():equal(f[key][k],expected,key+'/'+k)
        table=d['stability_sandwich_1000']
        need(table['n_parity']==table['n_general']==500,'trial counts')
        vs=table['violations']
        need(set(vs)=={'mu_le_kD','par_lo','par_hi','gen_lo','gen_hi'},'empty or wrong violation list')
        for key,val in vs.items():equal(val,0,key)
    check5(r)
    for path,value in [(('fluctuation_work_certification','d4_counterexample','krylov_det'),0),
              (('fluctuation_work_certification','thm12a_norm_counterexample','V'),1),
              (('stability_sandwich_1000','violations'),{})]:
        altered=copy.deepcopy(r)
        obj=altered
        for k in path[:-1]:obj=obj[k]
        obj[path[-1]]=value
        try:check5(altered)
        except ValueError:continue
        raise RuntimeError('failed adverse test '+str(path))
    ga=load(1)['trace_shift_gap_regression']
    equal(ga['w_gap'],math.sqrt(13),'shifted gap')
    need(ga['abs_err']==abs(ga['w_gap']-math.sqrt(13)),'reported error')
    print('PASS',folder,'matrix controls',a[0],b[0],det,'three nested mutations rejected')
if __name__=='__main__':check(Path(sys.argv[1]))
