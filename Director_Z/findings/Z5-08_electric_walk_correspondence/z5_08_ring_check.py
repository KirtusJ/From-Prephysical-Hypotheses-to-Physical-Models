"""Z5-08 boundary case: rings.  Predicate fixed first: at zero field, from (0, component 0), the position
distributions of the G9 step and of S C on a ring of N sites agree to 1e-12 for all t <= 40 when 4 | N
(N = 8, 12), and differ by more than 1e-3 at some t <= 40 when 4 does not divide N (N = 6, 7, 10).
Usage: python3 ring_check.py OUT"""
import sys,os,json,numpy as np
out=sys.argv[1]; assert not os.path.exists(out); s2=np.sqrt(2); res={}; ok=True
for N in (8,12,6,7,10):
    p=np.zeros((2,N),complex); p[0,0]=1; q=p.copy(); d=0
    for t in range(40):
        p=np.stack([(np.roll(p[0],1)+np.roll(p[1],1))/s2,(np.roll(p[0],-1)-np.roll(p[1],-1))/s2])
        c0=(q[0]-q[1])/s2; c1=(q[0]+q[1])/s2; q=np.stack([np.roll(c0,1),np.roll(c1,-1)])
        d=max(d,float(abs((abs(p)**2).sum(0)-(abs(q)**2).sum(0)).max()))
    res[str(N)]=d; ok&=(d<1e-12) if N%4==0 else (d>1e-3)
json.dump({"argv":sys.argv,"holds":bool(ok),"max_diff_by_N":res},open(out,"x"),indent=1); print(ok,res)
