"""Follow-up to chal.py P1/P2 (failed predicates of run1 kept in run1.json). Command: python3 chal2.py <out.json>
Change: q = qc + eps*x with qc fixed (run1 had qc=0, so the centre window collapsed onto q=0 as eps->0 and F on the window varied with eps).
PREDICATES (fixed before run): on eps=1/64..1/4096, for each (symbol,potential):
 F1 ||W*BW-B||_centre/eps^2 at eps=1/4096 <= 1.5*max over larger eps (non-growth tripwire);  F2 same for Q increment;
 F3 wrong-sign B increment/eps at 1/4096 >= 0.5*value at 1/64 (does not decay: true first order); F4 same for wrong-sign Q.
"""
import sys,os,json,numpy as np
sys.argv_keep=sys.argv[:]; out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"chal.py")).read().split("# C0")[0].replace("out=sys.argv[1]","out='/nonexistent'")
exec(src)
def incr2(theta,eps,V,F,qc,N=256):
    S=build(theta,N); x=np.arange(N)-N//2
    Fm=np.exp(-1j*np.outer(S["k"],x))/np.sqrt(N)
    op=lambda A: np.einsum('kx,kab,ky->xayb',np.conj(Fm),A,Fm,optimize=True).reshape(2*N,2*N)
    q=qc+eps*x; rep=lambda d: np.diag(np.repeat(d,2).astype(complex))
    W=op(S["U"])@rep(np.exp(-1j*V(q))); cen=np.repeat(np.abs(x)<N//4,2); r={}
    for sg,tag in ((1,""),(-1,"w")):
        B=op(S["P"])+sg*eps*rep(F(q))@op(S["Z"]); Q=rep(q)-sg*eps*op(S["Y"])
        r["B"+tag]=float(np.linalg.norm((dag(W)@B@W-B)[:,cen],2)); r["Q"+tag]=float(np.linalg.norm((dag(W)@Q@W-Q-eps*op(S["D"]))[:,cen],2))
    return r
E=[1/64,1/256,1/1024,1/4096]; R={"cmd":" ".join(sys.argv),"rows":{}}
for sn in ("hadamard","smallgap_theta0.15"):
    for pn,qc in (("ref_q+(1-cos q)/4",0.9),("bigL_q+0.05cos40q",0.9),("signchange_cos3q",0.9),("kink_F=|sin2q|",np.pi/2)):
        V,F,f,L=POT[pn]; rows=[incr2(SYM[sn],e,V,F,qc) for e in E]
        b=[r["B"]/e**2 for r,e in zip(rows,E)]; q_=[r["Q"]/e**2 for r,e in zip(rows,E)]; bw=[r["Bw"]/e for r,e in zip(rows,E)]; qw=[r["Qw"]/e for r,e in zip(rows,E)]
        ok=dict(F1=bool(b[-1]<=1.5*max(b[:-1])),F2=bool(q_[-1]<=1.5*max(q_[:-1])),F3=bool(bw[-1]>=.5*bw[0]),F4=bool(qw[-1]>=.5*qw[0]))
        R["rows"][sn+"|"+pn]=dict(B_e2=b,Q_e2=q_,Bw_e=bw,Qw_e=qw,ok=ok)
        print(sn,pn,ok,"\n  B/e2",np.round(b,3),"Q/e2",np.round(q_,3),"\n  Bw/e",np.round(bw,3),"Qw/e",np.round(qw,3),flush=True)
json.dump(R,open(out,"x"),indent=1)
