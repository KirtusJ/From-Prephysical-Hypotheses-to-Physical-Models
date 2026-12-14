"""p2_aperture.py  Appendix A "Aperture quadrature". numpy double + mpmath 30-digit cross-check. No randomness.
Setup from text: mu=1, 64 midpoint nodes k_n=1+(n+1/2)/64, weights 1/64, g=sqrt2 sin(pi(k-1)), d=0.7,
 P(c,t)=(d/pi) sum_{n,m} w w g g sinc(d(k-l)) cos((k-l)c - t(om(k)-om(l))).
Predicates fixed before first run (printed digits = 10 decimals; PASS iff round(value,10)==printed):
 B1 P(0,0) == 0.1792553539
 B2 flat P(15,15) == P(0,0) to 1e-14
 B3 weighted scan c=15(0.6+0.005i), i=0..80: P(0,0)-max == 0.0008493029 ; report argmax and whether argmax is interior to the scan
 B4 weighted P(12.2,15) == 0.1780172418
 B5 j-variable physical kernel: nodes j_n=sqrt(k^2+1)-1, weights w*dj/dk, source (Wg)(j)=sqrt(dk/dj) g, kernel sinc(d(k(j)-k(j'))),
    phase (k-l)c - t(|j|+m - |j'|-m)  ==> equals B4 value to 1e-14 (expected: identity of the inputs)
 B6 canonical j-aperture: kernel sinc(d(j-j')) cos((j-j')c - t(j-j')) with the transformed source and weights, at c=12.2,t=15 == 0.1148782398
    (interpretation a). Alternatives recorded if (a) fails: (b) c=0,t=0; (c) max over c scan; (d) c=t=15; (e) untransformed weights.
 B7 d(k2-k1)=0.7<pi and g>0 at all nodes (hypothesis of Sec 5.2 holds for this instance).
 B8 fine scan (c in [0,30], step 1e-3) max of weighted capture at t=15 is < P(0,0) (strictness check, not printed in paper).
Result file p2_result.txt (refuses to overwrite).
"""
import sys, os, numpy as np
from mpmath import mp, mpf
out="p2_result.txt"
if os.path.exists(out): sys.exit("refuse to overwrite")
L=[]
def rec(n,ok,v): L.append(f"{n}\t{'PASS' if ok else 'FAIL'}\t{v}"); print(L[-1])
n=64; k=1+(np.arange(n)+0.5)/n; w=np.full(n,1/n); g=np.sqrt(2)*np.sin(np.pi*(k-1)); d=0.7; mu=1.0
om=np.sqrt(k*k+mu*mu)
def sinc(z): return np.sinc(z/np.pi)
def P(c,t,omega,kk=k,ww=w,gg=g,kern=None):
    D=kk[:,None]-kk[None,:]
    K=sinc(d*D) if kern is None else kern
    return d/np.pi*np.sum((ww*gg)[:,None]*(ww*gg)[None,:]*K*np.cos(D*c-t*(omega[:,None]-omega[None,:])))
P0=P(0,0,k); rec("B1",round(P0,10)==0.1792553539,repr(P0))
rec("B2",abs(P(15,15,k)-P0)<1e-14,repr(P(15,15,k)))
cs=15*(0.6+0.005*np.arange(81)); vals=np.array([P(c,15,om) for c in cs]); i=int(vals.argmax())
rec("B3",round(P0-vals.max(),10)==0.0008493029,(repr(P0-vals.max()),"argmax i",i,"c",cs[i],"interior",0<i<80))
p122=P(12.2,15,om); rec("B4",round(p122,10)==0.1780172418,repr(p122))
j=np.sqrt(k*k+1)-1; djdk=k/np.sqrt(k*k+1); wj=w*djdk; gj=g/np.sqrt(djdk)
D=k[:,None]-k[None,:]
def Pj(c,t,kern,ph,ww=wj,gg=gj):
    return d/np.pi*np.sum((ww*gg)[:,None]*(ww*gg)[None,:]*kern*np.cos(ph))
omj=np.abs(j)+1
b5=Pj(12.2,15,sinc(d*D),D*12.2-15*(omj[:,None]-omj[None,:])); rec("B5",abs(b5-p122)<1e-14,repr(b5))
Dj=j[:,None]-j[None,:]
def can(c,t,ww=wj,gg=gj): return Pj(c,t,sinc(d*Dj),Dj*c-t*Dj,ww,gg)
a=can(12.2,15); rec("B6a c=12.2,t=15",round(a,10)==0.1148782398,repr(a))
alts={"b c=0,t=0":can(0,0),"d c=t=15":can(15,15),"c max scan t=15":max(can(c,15) for c in cs),
      "e untransformed weights/source c=12.2,t=15":can(12.2,15,w,g),"e2 untransformed c=t":can(0,0,w,g),
      "f wj with g untransformed":can(0,0,wj,g), "g w with gj":can(0,0,w,gj)}
for nm,v in alts.items(): rec("B6"+nm,round(v,10)==0.1148782398,repr(v))
rec("B7",d*(2-1)<np.pi and bool((g>0).all()),(d,g.min()))
cf=np.arange(0,30.0005,1e-3); vf=np.array([P(c,15,om) for c in cf]); rec("B8",vf.max()<P0,(repr(vf.max()),cf[vf.argmax()],repr(P0-vf.max())))
# mp cross-check of B1,B4
mp.dps=30
import mpmath as M
kk=[1+(mpf(i)+mpf(1)/2)/64 for i in range(64)]; gg=[M.sqrt(2)*M.sin(M.pi*(x-1)) for x in kk]; oo=[M.sqrt(x*x+1) for x in kk]
def Pm(c,t,o):
    s=mpf(0)
    for a_ in range(64):
        for b_ in range(64):
            z=mpf('0.7')*(kk[a_]-kk[b_]); sc=1 if z==0 else M.sin(z)/z
            s+=gg[a_]*gg[b_]*sc*M.cos((kk[a_]-kk[b_])*c-t*(o[a_]-o[b_]))
    return mpf('0.7')/M.pi*s/64**2
m0=Pm(0,0,kk); m1=Pm(mpf('12.2'),15,oo)
rec("B1mp",abs(m0-P0)<1e-13,M.nstr(m0,20)); rec("B4mp",abs(m1-p122)<1e-13,M.nstr(m1,20))
open(out,"x").write("\n".join(L)+"\n")
