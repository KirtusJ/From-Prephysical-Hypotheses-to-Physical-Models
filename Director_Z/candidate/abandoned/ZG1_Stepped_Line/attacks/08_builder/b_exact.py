#!/usr/bin/env python3
"""b_exact.py -- exact confirmation (Q(zeta_16), Fractions, rational p) of non-monotonicity of TV distance from the count in the read rate p.
Command line: python3 b_exact.py   (no arguments). No randomness. Result file b_exact_result.txt opened 'x'.
Step 1 (float, numpy): scan theta = 2 pi k/16 (k=0..15), start (0,+1), t=1..20, p=j/200; take the largest single-grid-step increase of TVpos and of TVvert.
Step 2 (exact): for each of the two witnesses (k,t,p_j,p_j+1) evolve rho exactly with rho -> (1-p) W rho W* + p diag(W rho W*), p rational;
 diagonal entries are exact elements of Q(zeta_16) (checked self-conjugate); TV is evaluated from them with mpmath at 40 digits.
PREDICATES (fixed before first run):
 E1 exact TVpos(p_j+1) - TVpos(p_j) > 0 at the pos witness, and agrees with the float difference to 1e-10.
 E2 the same for TVvert at the vert witness.
 E3 (the SPECIFICATION's computed instance) at theta = 2 pi/8 (k=2 of 16), t = 8: TVpos and TVvert non-increasing on the p grid (float; increase > 1e-9 is a violation).
 Also reported: for theta = 2 pi/8, the list of t <= 20 at which a violation occurs, for pos and vert.
"""
import sys, numpy as np
from fractions import Fraction as F
from math import comb, pi
import mpmath as mp
sys.argv=[sys.argv[0]]
src=open('b_float.py').read().replace('\nmain()\n','\n')
ns={}; exec(compile(src,'b_float.py','exec'),ns)
tick_f=ns['tick']; X=ns['X']; off=ns['off']; xs=ns['xs']; ps=ns['ps']
import importlib.util
spec=open('a_exact.py').read().replace('\nmain()\n','\n'); na={}; exec(compile(spec,'a_exact.py','exec'),na)
tick_e=na['tick']; add=na['add']; scal=na['scal']; conj=na['conj']; rat=na['rat']; Z=na['Z']
def count_pos(t): return {y:F(comb(t,(t+y)//2),2**t) for y in range(-t,t+1,2)}
def count_vert(t):
    d={}
    for y in range(-t,t+1):
        for b in (1,-1):
            m=t-1+y-b
            if m%2==0 and 0<=m//2<=t-1: d[(y,b)]=F(comb(t-1,m//2),2**t)
    return d
def val(u):
    assert u==conj(u)
    return sum(mp.mpf(c.numerator)/mp.mpf(c.denominator)*mp.cos(2*mp.pi*j/16) for j,c in enumerate(u))
def exact_tv(k,t,p):
    rho={((0,1),(0,1)):rat(1)}
    for _ in range(t):
        r=tick_e(rho,k)
        rho={kk:(v if kk[0]==kk[1] else scal(1-p,v)) for kk,v in r.items()}
        rho={kk:v for kk,v in rho.items() if v!=Z}
    dv={kk[0]:val(v) for kk,v in rho.items() if kk[0]==kk[1]}
    tr=sum(dv.values())
    cv=count_vert(t); cp=count_pos(t)
    keys=set(dv)|set(cv)
    tvv=sum(abs(dv.get(v,0)-mp.mpf(cv.get(v,F(0)).numerator)/cv.get(v,F(1)).denominator) for v in keys)/2
    dp={}
    for (x,a),w in dv.items(): dp[x]=dp.get(x,0)+w
    keys=set(dp)|set(cp)
    tvp=sum(abs(dp.get(x,0)-mp.mpf(cp.get(x,F(0)).numerator)/cp.get(x,F(1)).denominator) for x in keys)/2
    return tvp,tvv,tr
def main():
    mp.mp.dps=40
    out=open('b_exact_result.txt','x')
    def P(*a):
        s=' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
    P('command: python3 b_exact.py ; numpy',np.__version__,'mpmath',mp.__version__)
    best={'pos':(0,None),'vert':(0,None)}; v8={'pos':[], 'vert':[]}; e3=True
    for k in range(16):
        theta=2*pi*k/16
        rho=np.zeros((len(ps),X,2,X,2),complex); rho[:,off,0,off,0]=1
        for t in range(1,21):
            rho=tick_f(rho,theta,ps)
            d=np.einsum('pxaxa->pxa',rho).real
            cpos=np.array([comb(t,(t+y)//2)/2**t if (t+y)%2==0 and abs(y)<=t else 0 for y in xs])
            cvd=count_vert(t); cv=np.array([[float(cvd.get((int(y),b),0)) for b in (1,-1)] for y in xs])
            tvp=0.5*np.abs(d.sum(axis=2)-cpos).sum(axis=1); tvv=0.5*np.abs(d-cv).sum(axis=(1,2))
            for name,tv in (('pos',tvp),('vert',tvv)):
                inc=np.diff(tv); j=int(inc.argmax()); m=float(inc[j])
                if m>best[name][0]: best[name]=(m,(k,t,j))
                if k==2 and m>1e-9:
                    v8[name].append((t,j,m))
                    if t==8: e3=False
    P('float scan theta=2 pi k/16: largest one-step increase pos:',best['pos'],' vert:',best['vert'])
    P('E3 (theta=2pi/8, t=8 monotone on grid):','HOLDS' if e3 else 'FAILS')
    P('theta=2pi/8: (t, j, increase) with violation, pos:',v8['pos'])
    P('theta=2pi/8: (t, j, increase) with violation, vert:',v8['vert'])
    for name,lab,ix in (('pos','E1',0),('vert','E2',1)):
        m,(k,t,j)=best[name]
        p0=F(j,200); p1=F(j+1,200)
        a=exact_tv(k,t,p0); b=exact_tv(k,t,p1)
        diff=b[ix]-a[ix]
        ok = diff>0 and abs(diff-m)<1e-10
        P(lab,'HOLDS' if ok else 'FAILS','witness: start (0,+1), theta = 2 pi *',k,'/16, t =',t,', p =',p0,'->',p1,
          '; exact TV',name,':',mp.nstr(a[ix],25),'->',mp.nstr(b[ix],25),'; difference',mp.nstr(diff,20),'; float difference',m,'; exact traces',mp.nstr(a[2],30),mp.nstr(b[2],30))
    out.close()
main()
