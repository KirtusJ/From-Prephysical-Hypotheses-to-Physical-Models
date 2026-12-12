"""p3_eight.py  Appendix A "Eight outcomes of three successive reads". numpy double and mpmath (50 digits). No randomness.
Interpretive choices (text ambiguous), fixed before first run:
 I1 mode k allowed on shell r^2 iff f=k^2+mu^2-r^2 > 0; omega=sqrt(f); propagation exp(-i t omega) on allowed modes.
 I2 amplitudes a_k=(1+ik)/(1+|k|) on FLAT-allowed modes of the shell, zero elsewhere; each shell normalised to sum|a|^2=1/2.
 I3 v_k=exp(-2 pi i k z/9)/3 on the comparator's allowed modes (0 elsewhere), c=||v||; K_hit=vv^+/c, K_miss=I-vv^+/(1+sqrt(1-c^2)).
 I4 order: propagate by lapse, then apply K; lapses 1,0.4,0.7 with cells z=2,4,1; outcome prob = sum over shells of squared norm.
 I5 if 1-c^2 is negative by rounding (c=1: all nine modes allowed) clamp to 0; record whether clamping was needed in double.
 I6 "unchanged radii": mu=2 with r^2=1.25,6.25, same a_k (zero on newly allowed modes).
 Alternatives if I-choices fail to give 0.0711480464: sign of v phase (+), order apply-then-propagate, allowed iff f>=0.
Predicates:
 C1 flat: 8 probabilities sum to 1 (|err|<1e-13).
 C2 mu=2, r'^2=r^2+4: 8 probabilities equal flat ones; report max abs diff AND whether allowed sets and omega arrays are bitwise identical
    (if bitwise identical inputs, the agreement is an identity of the inputs and tests nothing).
 C3 mu=2 unchanged radii: sums to 1; max abs discrepancy rounds to 0.0711480464.
 C4 double vs mpmath agreement <1e-12 for all 24 numbers; report min(1-c^2) in double for each (shell,cell) and whether NaN arises without clamp.
 C5 K_hit^2+K_miss^2 = I on allowed subspace (completeness), and vv^+ is not a projector when c<1 (||E^2-E||>0); list c values.
Result p3_result.txt (no overwrite)."""
import os,sys,itertools,numpy as np, mpmath as M
out="p3_result.txt"
if os.path.exists(out): sys.exit("refuse")
L=[]
def rec(n,ok,v): L.append(f"{n}\t{'PASS' if ok else 'FAIL'}\t{v}"); print(L[-1])
ks=np.arange(-4,5); laps=[1,0.4,0.7]; cells=[2,4,1]
def run(mu, r2s, clamp=True, sign=-1, order="prop-first", ge=False, info=None):
    probs=np.zeros(8)
    for r2,r2flat in r2s:
        f=ks**2+mu**2-r2; al=(f>=0) if ge else (f>0); fl=(ks**2-r2flat)>0
        om=np.sqrt(np.where(al,f,0.0))
        a=np.where(fl,(1+1j*ks)/(1+np.abs(ks)),0); a=a/np.sqrt((abs(a)**2).sum())/np.sqrt(2)
        a=np.where(al,a,0)
        for idx,h in enumerate(itertools.product([0,1],repeat=3)):
            s=a.astype(complex).copy()
            for t,z,o in zip(laps,cells,h):
                v=np.where(al,np.exp(sign*2j*np.pi*ks*z/9)/3,0); c2=(abs(v)**2).sum(); c=np.sqrt(c2)
                if info is not None: info.append((mu,r2,z,int(al.sum()),1-c2))
                if order=="prop-first": s=np.exp(-1j*t*om)*s
                ov=np.vdot(v,s)
                rad=1-c2
                if clamp: rad=max(rad,0.0)
                s = v*ov/c if o==0 else s - v*ov/(1+np.sqrt(rad))
                if order!="prop-first": s=np.exp(-1j*t*om)*s
            probs[idx]+=(abs(s)**2).sum()
    return probs
info=[]
flat=run(0,[(1.25,1.25),(6.25,6.25)],info=info)
rec("C1",abs(flat.sum()-1)<1e-13,(repr(flat.sum()),flat.tolist()))
emb=run(2,[(5.25,1.25),(10.25,6.25)])
same=all(np.array_equal(ks**2+4-(r+4), ks**2-r) for r in (1.25,6.25))
rec("C2",np.abs(emb-flat).max()<1e-14,(repr(np.abs(emb-flat).max()),"f arrays bitwise identical to flat:",same))
unc=run(2,[(1.25,1.25),(6.25,6.25)],info=info)
rec("C3 sum",abs(unc.sum()-1)<1e-13,(repr(unc.sum()),unc.tolist()))
dmax=np.abs(unc-flat).max(); rec("C3 disc",round(dmax,10)==0.0711480464,repr(dmax))
alts={"sign+":dict(sign=1),"apply-then-propagate":dict(order="x"),"f>=0":dict(ge=True)}
for nm,kw in alts.items():
    fa=run(0,[(1.25,1.25),(6.25,6.25)],**kw); ua=run(2,[(1.25,1.25),(6.25,6.25)],**kw)
    rec("C3alt "+nm,round(np.abs(ua-fa).max(),10)==0.0711480464,(repr(np.abs(ua-fa).max()),"sums",repr(fa.sum()),repr(ua.sum())))
mins=sorted(set((m,r,z,n,d) for m,r,z,n,d in info),key=lambda x:x[4])
with np.errstate(invalid="ignore"):
    noclamp=run(2,[(1.25,1.25),(6.25,6.25)],clamp=False)
rec("C4 radicand",True,("min 1-c^2 entries",mins[:4],"NaN without clamp:",bool(np.isnan(noclamp).any()),"noclamp maxdiff vs clamp",repr(np.nanmax(np.abs(noclamp-unc)))))
# mpmath replicate
M.mp.dps=50
def runm(mu,r2s):
    P=[M.mpf(0)]*8
    for r2,r2f in r2s:
        r2=M.mpf(r2); r2f=M.mpf(r2f)
        K=list(range(-4,5)); f=[k*k+mu*mu-r2 for k in K]; al=[x>0 for x in f]; fl=[k*k-r2f>0 for k in K]
        om=[M.sqrt(x) if x>0 else M.mpf(0) for x in f]
        a=[M.mpc(1,k)/(1+abs(k)) if fl[i] else M.mpc(0) for i,k in enumerate(K)]
        nn=M.sqrt(2*sum(abs(x)**2 for x in a)); a=[x/nn if al[i] else M.mpc(0) for i,x in enumerate(a)]
        for idx,h in enumerate(itertools.product([0,1],repeat=3)):
            s=list(a)
            for t,z,o in zip([M.mpf(1),M.mpf('0.4'),M.mpf('0.7')],cells,h):
                v=[M.expj(-2*M.pi*k*z/9)/3 if al[i] else M.mpc(0) for i,k in enumerate(K)]
                c2=sum(abs(x)**2 for x in v); c=M.sqrt(c2)
                s=[M.expj(-t*om[i])*s[i] for i in range(9)]
                ov=sum(M.conj(v[i])*s[i] for i in range(9))
                rad=max(1-c2,M.mpf(0)) if abs(1-c2)<M.mpf(10)**-40 else 1-c2
                s=[v[i]*ov/c for i in range(9)] if o==0 else [s[i]-v[i]*ov/(1+M.sqrt(rad)) for i in range(9)]
            P[idx]+=sum(abs(x)**2 for x in s)
    return P
fm=runm(0,[('1.25','1.25'),('6.25','6.25')]); um=runm(2,[('1.25','1.25'),('6.25','6.25')])
d1=max(abs(fm[i]-flat[i]) for i in range(8)); d2=max(abs(um[i]-unc[i]) for i in range(8))
rec("C4 mp",d1<1e-12 and d2<1e-12,(M.nstr(d1,5),M.nstr(d2,5),"mp disc",M.nstr(max(abs(fm[i]-um[i]) for i in range(8)),15),"mp sums",M.nstr(sum(fm),20),M.nstr(sum(um),20)))
# C5
res=[]
for mu,r2 in [(0,1.25),(0,6.25),(2,1.25),(2,6.25)]:
    al=(ks**2+mu**2-r2)>0
    for z in cells:
        v=np.where(al,np.exp(-2j*np.pi*ks*z/9)/3,0); c2=(abs(v)**2).sum(); c=np.sqrt(c2)
        E=np.outer(v,v.conj()); I=np.diag(al.astype(float)); Kh=E/c; Km=I-E/(1+np.sqrt(max(1-c2,0)))
        res.append((mu,r2,z,round(float(c),6),float(np.abs(Kh@Kh+Km@Km-I).max()),float(np.abs(E@E-E).max())))
rec("C5",all(x[4]<1e-14 for x in res) and all((x[5]>1e-3) for x in res if x[3]<0.999),res)
open(out,"x").write("\n".join(L)+"\n")
