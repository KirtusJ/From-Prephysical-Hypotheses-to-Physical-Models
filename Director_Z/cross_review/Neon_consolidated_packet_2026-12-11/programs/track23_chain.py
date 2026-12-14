"""Track 23 concession figures, own check (numerical). Uniform N=15 XX chain, hopping 1 (Neon's H_xx).
P(t)=|<N|exp(-iHt)|1>|^2. Predicates fixed first:
 T1 first-arrival maximum for t in [0,4N] is 0.704642 to 6 places (fine grid + golden refinement).
 T2 P at the best t within 2972 +- 1 is 0.855425 to 6 places.
 T3 max of P over [0,3000] on a grid of step 0.01 is attained within 2972 +- 1 (i.e. the largest recurrence up to 3000)."""
import numpy as np,sys
o=open(sys.argv[1],'x')
N=15;H=np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1);e,v=np.linalg.eigh(H);c=v[0]*v[-1]
P=lambda t: np.abs(np.exp(-1j*np.outer(np.atleast_1d(t),e))@c)**2
def refine(t0,w):
    ts=np.linspace(t0-w,t0+w,200001);p=P(ts);i=p.argmax();return ts[i],p[i]
ts=np.arange(0,4*N,0.001);p=P(ts);t1,p1=refine(ts[p.argmax()],0.01)
t2,p2=refine(2972,1.0)
tg=np.arange(0,3000,0.01);pg=np.concatenate([P(tg[i:i+50000]) for i in range(0,len(tg),50000)]);tm=tg[pg.argmax()]
for s in (f"T1 first-arrival max {p1:.8f} at t={t1:.4f} -> {abs(p1-0.704642)<5e-7}",
          f"T2 max near 2972: {p2:.8f} at t={t2:.4f} -> {abs(p2-0.855425)<5e-7}",
          f"T3 global max on [0,3000): {pg.max():.8f} at t={tm:.2f} -> {abs(tm-2972)<=1}"):
    print(s);o.write(s+'\n')
