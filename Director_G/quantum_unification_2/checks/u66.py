"""Short replay. The separate fit66.py tests the differential inclusions."""
from math import pi, log, sqrt
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from evidence import formal, need, payload
from fit66 import CENTERS, model

Q=100000000


def center(case):
    """RK4 at the stated centers. Compare original couplings, not projections."""
    m,G,t,u,y,a,b,c,Y,s,g5,d,rho=CENTERS[case]
    h,ell=(.48 if case=="D" else .68),1.08
    z=(.805,d,1.1,1.19) if case=="D" else (.85,d,1.,1.19)
    M=m*1.e6
    X=s*1.e16
    W=2800.
    n=100
    v=model["weak"](as5=.11705 if case=="D" else .118)
    low,wr,gr=model["below"](v,W,G*1.e4,M,n,3,True)
    up,E,F,R=model["middle"]((a,b,c,Y),M,X,n,2)
    I,hs,Z,ZS,drift=model["supergut"](X,g5,up[3],h,ell,z,n,case=="E")
    need(drift<1.e-8 and max(I)<2,"dimensionless controls")
    # Supersymmetric beta contributions, order and normalization explicit.
    B=(199*a/25+27*b/5+88*c/5-26*Y/5,
       9*a/5+25*b+24*c-6*Y,
       11*a/5+9*b+14*c-4*Y)
    k=(6.6,1.,-3.)
    if case in ("C","D"):
        k=tuple(x+y/(16*pi*pi) for x,y in zip(k,B))
    H=-y*y*t/(1+t*t)
    if case=="E":
        for _ in range(4):
            state=model["soft_init"](up,hs)
            v=model["evolve"](state,log(M/X)/(8*pi*pi),
                              lambda p:model["mssm_soft"](p,k,2),2*n)
            T,D,sf,A,db=model["soft_data"](v,hs)
            inv=model["bilinear"](M,X,g5,h,ell,-u,H,R,Z,ZS,hs,z,db)
            k=model["transfer_eno"](g5,hs,inv["B_H"])
    else:
        T,D,sf=model["soft"](hs,E,F)
        A=db=0.
        inv=model["bilinear"](M,X,g5,h,ell,-u,H,R,Z,ZS,hs,z,db)
    bare=[r*q/(16*pi*pi) for q,r in zip((a,b,c),k)]
    match=model["match_gauge"](low,sf,u,y)
    top=low[3]*(1+sum(model["top_terms"](low,t,sf,u,y,*bare,A)))**2*(1+t**-2)
    quartic=sum(model["quartic"](low,t,sf,u,y,*bare[:2],True,A))
    E2=.5*(91.1876/M)**2*(1-t*t)/(1+t*t)
    L=u*2*t/(1+t*t)*2*log(abs(u/y))/((u/y)**2-1)
    e=[match[0]-a,match[1]-b,match[2]-c,top-Y,quartic-low[4],
       T+u*u-y*y/(1+t*t)-E2,D+u*u-y*y*t*t/(1+t*t)+E2,inv["rho"]-rho,
       wr*M*b*(k[1]+L)/(16*pi*pi*W)-1,
       gr*M*c*k[2]/(16*pi*pi*1.e4)+G]
    for x,r in zip(up,(.4*log(g5/h),2*log(g5/ell),log(g5/h)+3*log(g5/ell))):
        e.append(1/x-g5**-2-r/(8*pi*pi))
    need(len(e)==13 and all(abs(r)<2.e-8 for r in e),"independent center")
    print(case, "residual", "%.3g"%max(map(abs,e)),
          "matched fraction",round(k[1]+L,7),"heavy scale",round(s,6))
    return [round(q*Q) for q in (m,t,u,y,a,b,c,Y,s,g5,*up[:3],wr,k[1])]


def div(x,y):
    return abs(x)//abs(y)*(1 if x*y>=0 else -1)


def fixed(k,p):
    def times(a,b):
        return div(a*b,Q)
    def rat(a,b):
        return div(a*Q,b)
    def ln(x):
        w=rat(x-Q,x+Q)
        term=w
        s=0
        for i in range(1,76,2):
            s+=div(term,i)
            term=times(times(term,w),w)
        need(abs(s*2/Q-log(x/Q))<2.e-6,"fixed log")
        return s*2
    m,t,u,ma,x,y,z,Y,X,g,v1,v2,v3,r,k2=p
    h=48000000 if k==3 else 68000000
    p2=986960440
    a,b=ln(rat(g,h)),ln(rat(g,108000000))
    inv=rat(Q,times(g,g))
    bad=[]
    for j,(v,c) in enumerate(zip((v1,v2,v3),(div(2*a,5),2*b,a+3*b))):
        dr=rat(Q,v)-inv-rat(c,8*p2)
        bad.append(abs(rat(Q,v)-inv+rat(c,8*p2)))
        need(abs(dr)<=40,"matching")
        yield k,j,dr,c
    q=rat(times(u,u),times(ma,ma))
    L=times(times(u,rat(2*t,Q+times(t,t))),rat(ln(q),q-Q))
    beta=rat(div(9*x,5)+25*y+24*z-6*Y,16*p2)
    coeff=k2 if k<2 else Q+beta
    w=rat(times(times(times(m,y),r),coeff+L),16*p2)
    need(abs(w-280000)<=10 and abs(coeff-k2)<=3,"mass")
    yield k,3,L,beta,w,times(X,rat(h,g)),times(X,rat(108000000,g))
    need(bad[0]>10000 and bad[1]>100000 and k2-L>1.8*Q,"adverse changes")
    yield k,4,k2-L,*bad[:2]


if __name__=="__main__":
    src=(HERE.parent/"guest"/"U66_Match.c").read_text(encoding="utf8")
    lines=re.findall(r"^\s*\{([0-9,\-]+)\},?$",src,flags=re.M)
    rows=[]
    need(tuple(CENTERS)==tuple("AECD") and len(lines)==4,"four cases")
    for j,case in enumerate(CENTERS):
        p=center(case)
        need(p==list(map(int,lines[j].split(","))),"guest data")
        rows.extend(" ".join(map(str,row)) for row in fixed(j,p))
    need(payload("U66_Match")==rows,"matching evidence")
    n=len(formal("JointMatching","U66B"))
    print("PASS U66B.",len(rows),"guest rows and",n,"recorded Lean declarations.")
