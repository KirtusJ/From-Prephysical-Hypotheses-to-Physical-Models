"""Time-independent program, scalar clock validation for a finite square and an infinite quadrant.
Amplitudes at distance d have common phase (-i)^d. Only signed real coefficients remain.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import numpy as np,json
from fork_scan import step
from evolve import check
K=10
N=208
UNIT=2**50
J=16
def ceilroot(n):
    r=isqrt(n)
    return r+int(r*r!=n)
def norm(a):
    # Exact Euclidean upper in lattice units. 22-bit limbs, sum within int64.
    shift=max(0,int(np.abs(a).max()).bit_length()-22)
    b=(np.abs(a)+(1<<shift)-1)>>shift
    check(b.size<=50000 and int(b.max())<=2**22,'square range')
    return ceilroot(int((b*b).sum()))<<shift
def size(a):return sum(int(x)**2 for x in a)
def advance(a):
    v=a
    s=a.copy()
    outer=0
    check(a.dtype==np.int64 and len(a)==K+N*N and int(np.abs(a).max())<=2*UNIT,'initial range')
    for j in range(1,J+1):
        w=v[K:].reshape(N,N)
        outer+=int(abs(w[-1,:]).sum()+abs(w[:,-1]).sum())
        v=(step(v,N)+2*j)//(4*j)
        check(int(np.abs(v).max())<=2*UNIT,'coefficient range')
        s+=v
    # Every rounded coefficient loses <= 1/2 in each coordinate, integrated
    # residual on the exterior <= boundary l1 / (4j), last term <= norm(v)/(J+1).
    # The deliberately looser bound below covers finite and infinite evolutions.
    err=J*ceilroot(len(a))+(outer+3)//4+(norm(v)+J)//(J+1)
    return s,err
def certify():
    a=np.zeros(K+N*N,dtype=np.int64);a[0]=UNIT
    total=0
    rows=[];samples=[]
    for j in range(321):
        if j:
            a,err=advance(a)
            total+=err
        q=a[K:].reshape(N,N)
        fail=np.concatenate([a[:K],q[:2].ravel(),q[2:,:2].ravel()])
        failnorm=ceilroot(size(fail))
        rows.append(dict(tick=j,error_units=total,unfinished_norm_units=failnorm))
        samples.append(a.copy())
    # Linear interpolation on a quarter time unit. ||H^2 start|| = sqrt(2) < 1.415.
    start=56*4
    worst=max(r['error_units']+r['unfinished_norm_units'] for r in rows[start:])
    bound=Q(worst,UNIT)+Q(1415,128000)
    check(bound<1,'failure norm')
    finish=1-bound**2
    # Uniform bound from the verified 32-level, 7-arm protocol.
    saved=json.loads(Path('banks.json').read_bytes())
    seed=next(r for r in saved['witnesses'] if r['size']==32)
    from flint import arb,ctx
    ctx.prec=160
    check(arb(seed['lower'])>arb('2.022508') and seed['rule']=='one or five' and
          not seed['signal_offset'] and arb(seed['phase'])==0,'base score')
    ramp=Q(121,32**2*12*16)
    lower=Q(2022508,10**6)-Q(51,10)*ramp
    result=finish*lower
    check(result>2,'not a certified window')
    print('state error',total/UNIT,'failed norm',float(bound),'done',float(finish),
           'ideal lower',float(lower),'all-trial lower',float(result),flush=True)
    conv=lambda x:dict(num=x.numerator,den=x.denominator,approx=float(x))
    data=dict(side=N,stem=K,unit=UNIT,step_den=4,degree=J,window=[56,80],
       ramp_error=conv(ramp),score_floor=conv(lower),failure_norm=conv(bound),
       ready=conv(finish),window_floor=conv(result),grid=rows)
    Path('fork.json').write_text(json.dumps(data,indent=2)+'\n')
    np.save('fork_states.npy',np.stack(samples))
if __name__=='__main__':certify()
