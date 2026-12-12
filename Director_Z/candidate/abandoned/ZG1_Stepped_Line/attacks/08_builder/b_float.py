#!/usr/bin/env python3
"""b_float.py -- read rate p (vertex read, SPECIFICATION 1.5): is the total variation distance from the count monotone in p?
Command line: python3 b_float.py   (no arguments). No randomness (seed 20261113 set but unused). Result file b_float_result.txt opened 'x'.
Floating point (numpy complex128). Sites -21..21 (no wraparound possible in 20 ticks from site 0).
Tick: rho -> (1-p) W rho W* + p diag(W rho W*).  Start: delta at (0,+1) and at (0,-1).
theta = 2 pi k/64, k = 0..63.  p grid: j/200, j = 0..200.  t = 1..20.
TVpos(t,theta,p) = 1/2 sum_y |pos weight(y) - C(t,(t+y)/2)/2^t| ; TVvert = 1/2 sum_v |rho(v,v) - c_t(v)|, c_t(x,b) = C(t-1,(t-1+x-b)/2)/2^t.
PREDICATES (fixed before first run):
 B0 sanity: trace = 1 to 1e-12 at all (t,theta,p); TV at p = 1 below 1e-12 (Proposition 3).
 B1 for every start, t, theta: TVpos non-increasing along the p grid; a violation is an increase > 1e-9
    (basis: accumulated roundoff of 20 ticks on 86x86 arrays is ~1e-14; anything between 1e-12 and 1e-9 is reported separately as 'grey').
 B2 the same for TVvert.
 Reported whatever happens: largest increase found and where, for both; number of (start,t,theta) triples tested.
"""
import numpy as np, sys
from math import comb, pi
X=43; off=21
xs=np.arange(X)-off
ps=np.arange(201)/200.0
Hm=np.array([[1,1],[1,-1]])/np.sqrt(2)   # rows b=+,-; cols a=+,-  (index 0 = +1, 1 = -1)
def tick(rho,theta,p):
    # rho[P,x,a,x',a']
    ph=np.exp(-1j*theta*xs)
    r=rho*ph[None,:,None,None,None]*np.conj(ph)[None,None,None,:,None]
    r=np.einsum('ba,pxayc,dc->pxbyd',Hm,r,Hm)
    # S: (x,b)->(x+b,b)
    out=np.empty_like(r)
    for b,sb in ((0,1),(1,-1)):
        for d,sd in ((0,1),(1,-1)):
            out[:,:,b,:,d]=np.roll(np.roll(r[:,:,b,:,d],sb,axis=1),sd,axis=2)
    flat=out.reshape(len(ps),2*X,2*X)
    dg=np.einsum('pii->pi',flat).copy()
    flat=flat*(1-p)[:,None,None]
    idx=np.arange(2*X)
    flat[:,idx,idx]+=p[:,None]*dg
    return flat.reshape(out.shape)
def main():
    out=open('b_float_result.txt','x')
    def P(*a):
        s=' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
    P('command: python3 b_float.py ; numpy',np.__version__,'python',sys.version.split()[0])
    worst={'pos':(0,None),'vert':(0,None)}; viol={'pos':[], 'vert':[]}; grey={'pos':0,'vert':0}
    maxtr=0; maxp1=0; ntri=0
    for a0 in (0,1):
        for k in range(64):
            theta=2*pi*k/64
            rho=np.zeros((len(ps),X,2,X,2),complex); rho[:,off,a0,off,a0]=1
            for t in range(1,21):
                rho=tick(rho,theta,ps); ntri+=1
                d=np.einsum('pxaxa->pxa',rho).real
                maxtr=max(maxtr,np.abs(d.sum(axis=(1,2))-1).max())
                cpos=np.array([comb(t,(t+y)//2)/2**t if (t+y)%2==0 and abs(y)<=t else 0 for y in xs])
                cv=np.zeros((X,2))
                for i,y in enumerate(xs):
                    for bi,b in ((0,1),(1,-1)):
                        m=t-1+y-b
                        if m%2==0 and 0<=m//2<=t-1: cv[i,bi]=comb(t-1,m//2)/2**t
                tvp=0.5*np.abs(d.sum(axis=2)-cpos).sum(axis=1)
                tvv=0.5*np.abs(d-cv).sum(axis=(1,2))
                maxp1=max(maxp1,tvp[-1],tvv[-1])
                for name,tv in (('pos',tvp),('vert',tvv)):
                    inc=np.diff(tv); j=int(inc.argmax()); m=float(inc[j])
                    if m>worst[name][0]: worst[name]=(m,(a0,k,t,j,float(tv[j]),float(tv[j+1])))
                    if m>1e-9: viol[name].append((a0,k,t,j,float(ps[j]),float(tv[j]),float(ps[j+1]),float(tv[j+1])))
                    elif m>1e-12: grey[name]+=1
    P('triples (start,theta,t) tested:',ntri,'; p grid 201 points')
    P('B0 max |trace-1| =',maxtr,'; max TV at p=1 =',maxp1, 'HOLDS' if maxtr<1e-12 and maxp1<1e-12 else 'FAILS')
    for name,lab in (('pos','B1 TVpos'),('vert','B2 TVvert')):
        P(lab,'HOLDS' if not viol[name] else 'FAILS','violations(>1e-9):',len(viol[name]),'grey(1e-12..1e-9):',grey[name],
          'largest increase (value,(start a0 index [0:+1,1:-1],k,t,j,TV(p_j),TV(p_j+1))):',worst[name])
        v=sorted(viol[name],key=lambda z:-(z[7]-z[5]))
        for z in v[:12]: P('   witness a0idx,k,t,j,p_j,TV_j,p_j+1,TV_j+1:',z)
        if v:
            ts=sorted(set(z[2] for z in v)); P('   t values with violations:',ts,'; min t:',ts[0])
            P('   smallest-t witnesses:',[z for z in v if z[2]==ts[0]][:4])
    out.close()
main()
