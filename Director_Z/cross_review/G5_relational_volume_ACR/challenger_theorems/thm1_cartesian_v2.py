"""Theorem 1 attack on a discretization that is NOT identical by construction.
Model: x on an 11-site ring (k_j=2*pi*j/11, j=-5..5), shear s on a CARTESIAN midpoint grid of spacing h
(flat state) and an independent Cartesian grid in s' (weighted state). J is applied to the *function*:
a_mu(k,s') = a(k, s'*sqrt(|s'|^2-mu^2)/|s'|) for |s'|>|mu|, 0 inside; the cone indicator, omega and the
compressed effects are computed from f_mu(k,s') directly. Radial map is only approximately measure preserving
on the Cartesian grid, so agreement is not built in.
Instrument: K=sqrt(Pi M_B Pi) via eigh, multi-cell bins (effects are not projectors; min/max nontrivial eigenvalues reported).
Protocol: 3 sequential adaptive binary reads; bins and lapses depend on earlier outcomes; lapses include negative
and zero; one branch uses the partition {whole ring, empty}.
State: mixed, rho = 0.3|a1><a1| + 0.7|a2><a2|, not normalised numerically (raw quadrature) so isometry is tested too.
Predicates (fixed before run):
T1a  norm discrepancy | ||J psi||^2_h - ||psi||^2_h | decreases as h is halved, for mu in {2,-2,0.7}.
T1b  max_h |p_mu(h) - p_0(h)| over the 8 histories decreases as h is halved (report the sequence; no threshold).
T1c  results for mu=2 and mu=-2 are bit-identical or equal to rounding.
T1d  CONTROL (must FAIL to agree): weighted model with unchanged radii (a_mu=a, zero-filled) keeps an O(1e-2) discrepancy not shrinking with h.
T1e  fiberwise exact: for 20000 random r and r'=sqrt(r^2+mu^2) in floating point, allowed sets coincide, and
     ||sqrt(E_mu)-sqrt(E_0)||, max|omega_mu-omega_0| are at rounding level; count mismatches (boundary rounding).
T1f  effects really are non-projectors: report eigenvalues strictly inside (0,1).
Command (v2: batch 3000, h list and output name as args): python3 thm1_cartesian_v2.py 0.4,0.2,0.1,0.05,0.025 thm1_result_v2.json
"""
import numpy as np, json
N=11; js=np.arange(-5,6); kv=2*np.pi*js/N; zs=np.arange(N)
def Mbin(cells):
    ph=np.exp(-1j*np.outer(kv,cells))/np.sqrt(N)   # <k|z>
    return ph@ph.conj().T
FULL=list(range(N))
def sqrt_eff(allowed,cells):
    """allowed: (F,N) bool. returns K=(F,N,N)=sqrt(D M D)"""
    M=Mbin(cells); D=allowed.astype(float)
    E=D[:,:,None]*M[None]*D[:,None,:]
    w,V=np.linalg.eigh(E); w=np.clip(w,0,None)
    return (V*np.sqrt(w)[:,None,:])@V.conj().transpose(0,2,1), w
def omega(mu,s2):
    f=kv[None,:]**2+mu*mu-s2[:,None]
    al=f>0
    return np.sqrt(np.where(al,f,0)),al
# adaptive protocol: tree of (lapse, bin) depending on outcome string
def setting(hist):
    if hist==():   return 1.0,[2,3,4]
    if hist==(0,): return -0.4,[4,5,6,7]
    if hist==(1,): return 0.0,[0,1,9]
    if hist==(0,0):return 0.7,[1]
    if hist==(0,1):return 2.3,FULL          # whole ring / empty complement
    if hist==(1,0):return -1.1,[5,6]
    if hist==(1,1):return 0.25,[0,2,4,6,8,10]
def hist_probs(mu,s2,amp):
    """amp (F,N) complex already zero off cone. returns (8,) sums over fibers (no weights) and eig stats"""
    om,al=omega(mu,s2); amp=np.where(al,amp,0)
    cache={}; stats=[1.0,0.0]
    def Kpair(cells):
        key=tuple(cells)
        if key not in cache:
            K1,w=sqrt_eff(al,cells); comp=[z for z in FULL if z not in cells]
            if comp: K0,w0=sqrt_eff(al,comp)
            else: K0=np.zeros_like(K1)
            inner=w[(w>1e-9)&(w<1-1e-9)]
            if inner.size: stats[0]=min(stats[0],inner.min()); stats[1]=max(stats[1],inner.max())
            cache[key]=(K1,K0)   # outcome 0 = hit, 1 = miss
        return cache[key]
    res={}
    def rec(hist,v):
        if len(hist)==3: res[hist]=np.sum(np.abs(v)**2,axis=1); return
        t,cells=setting(hist); K1,K0=Kpair(cells)
        ve=np.exp(-1j*t*om)*v
        rec(hist+(0,),np.einsum('fij,fj->fi',K1,ve)); rec(hist+(1,),np.einsum('fij,fj->fi',K0,ve))
    rec((),amp)
    keys=sorted(res); return np.array([res[k] for k in keys]),stats
ck1=(1+1j*js)/(1+np.abs(js)); ck2=np.exp(-0.3*np.abs(js))*np.exp(0.9j*js**2)
def a_flat(sx,sy,which):
    if which==1: c,s0,sg,dv=ck1,(0.9,0.3),0.5,(0.7,-0.4)
    else:        c,s0,sg,dv=ck2,(-0.4,1.1),0.7,(-0.2,1.3)
    env=np.exp(-((sx-s0[0])**2+(sy-s0[1])**2)/(2*sg*sg))
    ph=np.exp(1j*np.outer(sx*dv[0]+sy*dv[1],js))
    return env[:,None]*c[None,:]*ph
def grid(h,L):
    n=int(np.ceil(L/h)); g=(np.arange(-n,n)+0.5)*h
    X,Y=np.meshgrid(g,g); return X.ravel(),Y.ravel()
def run(mu,h,mode):
    """mode 'flat','J','unchanged'"""
    L=np.sqrt(kv.max()**2+mu*mu)+0.2
    sx,sy=grid(h,L); r2=sx*sx+sy*sy
    tot=np.zeros(8); nrm=0.0; st=[1.0,0.0]
    for which,wt in ((1,0.3),(2,0.7)):
        if mode=='J':
            keep=r2>mu*mu; fac=np.sqrt(np.where(keep,r2-mu*mu,0)/np.where(keep,r2,1))
            amp=a_flat(sx*fac,sy*fac,which)*keep[:,None]
        else: amp=a_flat(sx,sy,which)
        if mode=='unchanged':
            _,al0=omega(0.0,r2); amp=np.where(al0,amp,0)   # zero-fill newly allowed modes
        om,al=omega(mu,r2); amp=np.where(al,amp,0)
        B=3000
        for i in range(0,len(sx),B):
            p,s_=hist_probs(mu,r2[i:i+B],amp[i:i+B]); tot+=wt*h*h*p.sum(1)
            st=[min(st[0],s_[0]),max(st[1],s_[1])]
        nrm+=wt*h*h*np.sum(np.abs(amp)**2)
    return tot,nrm,st
out={'h':[], 'rows':[]}
import sys; hs=[float(x) for x in sys.argv[1].split(',')]
for h in hs:
    p0,n0,st0=run(0.0,h,'flat'); row={'h':h,'flat_p':p0.tolist(),'flat_norm':n0,'flat_sum':float(p0.sum()),'eig_inner_minmax':st0}
    for mu in (2.0,-2.0,0.7):
        pJ,nJ,_=run(mu,h,'J'); pU,nU,_=run(mu,h,'unchanged')
        row['mu=%g'%mu]={'norm_J':nJ,'norm_disc':abs(nJ-n0),'maxdisc_J':float(np.abs(pJ-p0).max()),
                         'sum_J':float(pJ.sum()),'maxdisc_unchanged_radii':float(np.abs(pU-p0).max()),'pJ':pJ.tolist()}
    out['rows'].append(row); print(json.dumps({k:(v if k!='flat_p' else None) for k,v in row.items()},default=str)[:900],flush=True)
# T1e exact fiberwise
rng=np.random.default_rng(20261204); r=np.concatenate([rng.uniform(0,3.2,20000),np.abs(kv),np.nextafter(np.abs(kv),0),np.nextafter(np.abs(kv),9)])
e={}
for mu in (2.0,-2.0,0.7):
    rp=np.sqrt(r*r+mu*mu); om0,al0=omega(0.0,r*r); om1,al1=omega(mu,rp*rp)
    mism=np.any(al0!=al1,axis=1); ok=~mism
    K0,_=sqrt_eff(al0[ok],[2,3,4]); K1,_=sqrt_eff(al1[ok],[2,3,4])
    e['mu=%g'%mu]={'fibers':len(r),'allowed_set_mismatch':int(mism.sum()),'mismatch_r_values':r[mism].tolist()[:20],
       'max_sqrtE_diff':float(np.abs(K0-K1).max()),'max_omega_diff':float(np.abs(om0[ok]-om1[ok]).max()),
       'max_rel_omega_diff':float((np.abs(om0[ok]-om1[ok])/np.where(om0[ok]>0,om0[ok],1)).max())}
out['T1e']=e; print(json.dumps(e,indent=1))
with open(''+sys.argv[2]+'','x') as f: json.dump(out,f,indent=1)
