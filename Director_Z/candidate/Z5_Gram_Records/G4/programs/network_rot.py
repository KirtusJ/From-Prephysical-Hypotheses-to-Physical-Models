"""O1 network form, second check. Director Z6, 11 December 2026. Map cell: composition row.
Over-approximation of what rotations of a two-vertex read could do. Each party's accessible
dichotomic observables are taken as a pole pair and a FULL great circle (every phase, not only roots
of unity), and Charlie's frame is rotated by ANY R in SO(3) relative to Alice's. A class step on two
vertices gives a subset of this, so the sup found here bounds the class two-vertex value from above
for these sources and Bob's measurement (Phi+ x Phi+, Bell basis), up to the search being a numerical
maximization (Nelder-Mead from 400 seeded random starts: a sampled lower estimate of the sup, NOT a proof).
Imports the correlation matrices and T_b coefficients from network_T_v2.py (same directory).
Predicates (before the first run):
 N1  Control: at R = identity with Alice on (z, x, y) and Charlie greedy, the value is >= 4 + 2 sqrt2 - 1e-9
     (it must reproduce at least network_T_v2's restricted maximum, since the circle contains all roots).
 N2  Reported: the best value found, its R and Alice angles, and whether it exceeds 7.6605 (margin printed).
 N3  The best value found is <= 6 sqrt2 + 1e-9.
"""
import numpy as np, sys, os
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'network_T_v2.py')).read().split("vals={perm")[0]
g={'__name__':'lib'}; exec(src,g)
Ks=g['Ks']; W=[g['Tb_coeffs'](*b) for b in g['bs']]; perm=(0,2,1,3)
ez=np.array([0,0,1.])
def alice(types,ang):
    return np.array([ez*np.sign(np.cos(a)) if t==0 else np.array([np.cos(a),np.sin(a),0]) for t,a in zip(types,ang)])
def val(types,params):
    R=Rot.from_rotvec(params[:3]).as_matrix(); A=alice(types,params[3:6])
    L=sum(np.einsum('xz,xk->zk',W[i],A@Ks[perm[i]]) for i in range(4))@R  # Charlie coords in rotated frame
    pole=np.abs(L[:,2]); circ=np.hypot(L[:,0],L[:,1])
    return np.maximum(pole,circ).sum()
best=(-1,None)
rng=np.random.default_rng(20261211)
import itertools
n1=val((0,1,1),np.array([0,0,0,0,0,np.pi/2]))>=4+2*np.sqrt(2)-1e-9
for types in itertools.product((0,1),repeat=3):
    for s in range(50):
        x0=np.concatenate([rng.normal(size=3),rng.uniform(0,2*np.pi,3)])
        r=minimize(lambda p:-val(types,p),x0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-10,'fatol':1e-12})
        if -r.fun>best[0]: best=(-r.fun,(types,r.x))
f=open(sys.argv[1],'x')
f.write(f"starts={8*50} seed=20261211\nbest={best[0]:.10f} types={best[1][0]} params={np.round(best[1][1],6).tolist()}\nexceeds 7.6605: {best[0]>7.6605} margin {best[0]-7.6605:+.6f}\n")
f.write(f"N1 {'PASS' if n1 else 'FAIL'}\nN3 {'PASS' if best[0]<=6*np.sqrt(2)+1e-9 else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
