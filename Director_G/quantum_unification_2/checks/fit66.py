"""U66. Coupled moving-threshold existence check.
Pure Python, no runtime optimizer. See JointFit.md for the mathematical model.
"""
from pathlib import Path
from runpy import run_path

# Keep U22 in private module globals. Reuse its ODEs and enclosed arithmetic.
CERT = Path(__file__).resolve().parent.parent / "reviews" / "U22" / "certificate.py"
api = run_path(str(CERT))["step"].__globals__
N = api["N"] = 13
CENTERS = {
    "A": [24.27484960910735,37.115791368723606,1.9004728289025354,-0.6542356838887895,1.2515700012111666,0.24747021519650386,0.3729754082812614,0.5929715298932038,0.47194295914565876,0.5172852351544955,0.6427286831391091,1.066279886201688,1.0547153625151964],
    "E": [25.722439595239255,38.94470926109568,1.8932092039148205,-0.678480478715987,1.299790984591976,0.24764185820079151,0.37274483597088304,0.5912330538602607,0.4712699166025891,0.5141920087559195,0.642379555040716,1.1371135973590518,1.0895404053822608],
    "C": [29.56032506785202,43.75107313591363,1.8745646050239944,-0.741942929871367,1.423333177700322,0.24805447363003094,0.37219028323202563,0.5870933045280342,0.4698559220445537,0.5067868426061896,0.6415413884704193,1.3273440266025567,1.1869889864656125],
    "D": [29.409032129616367,43.3827145097814,1.8208472967798046,-0.7053359770097489,1.4131713499681136,0.24805440813873827,0.37227114518440707,0.5854560137518137,0.48075880517187775,0.49563503826383,0.6415662169067768,1.1847755544226948,0.9540554063808422],
}
model, loop, need = (api[k] for k in ("model","loop","need"))
I,D,unit,dot = (api[k] for k in ("I","D","unit","dot"))
exp,log,sqrt,iexp,isqrt = (api[k] for k in ("exp","log","sqrt","iexp","isqrt"))
high,constant,flow,step,inverse = (api[k] for k in ("high","constant","flow","step","inverse"))

run_path(str(Path(__file__).with_name("soft66.py")))["install"](model)

def residual(transfer,radii,steps,degree):
    D.radii=radii
    # Bind elementary functions only in a private copy of our U22 module.
    model.update(log=log,log1p=lambda x:log(1+x),sqrt=sqrt,exp=exp,unif=high,
                 sinh=lambda x:(exp(x)-exp(-x))/2,cosh=lambda x:(exp(x)+exp(-x))/2)
    x=[D(u,unit(i,N)) for i,u in enumerate(CENTERS[transfer])]
    strict=transfer=="E"
    m,G,t,mu,ma,h1,h2,h3,y0,X,g5,dI,rho=x
    init=(.805,dI,1.10,1.19) if transfer=="D" else (.85,dI,1.,1.19)
    h0,ls=constant(.48 if transfer=="D" else .68),constant(1.08)
    m=m*1.e6
    G=G*1.e4
    W=constant(2800.)
    M=m
    X=X*1.e16
    v=tuple(constant(y) for y in (*model["weak"](as5=.11705 if transfer=="D" else .118),0.,0.))
    a=constant(200.)
    need(200<W<G<M<X<model["INPUT"],"hierarchy")
    path=[]
    def ceiling(z,dz):
        need(min(x.l for x in z[:4])>.001 and max(x.h for x in z[:4])<2.4,"running")
        top_index=1 if len(z) in (4,16) else 3
        need(z[top_index].h<1.,"top along trajectory")
    def low_box(z,dz):
        ceiling(z,dz)
        x,y,g,h,l=z[:5]
        need(x.h<.5 and .33<y.l and y.h<.45 and .4<g.l and g.h<1.6 and
             h.h<1.1 and l.norm()<.2,"low beta box")
    need(.416<v[1]<.420,"weak input")
    for j,(b,w,g) in enumerate(((W,0,0),(G,1,0),(M,1,1))):
        def eft(z):
            return (*model["lower"](z[:5],w,g,3,True),6*w*z[1],9*g*z[2])
        span=2*loop*log(b/a)
        v=flow(v,span,eft,steps[j],degree,low_box)
        a=b
    low=v[:5]
    start=(h1,h2,h3,y0)
    def middle(z):
        x,y,_,h=z[:4]
        return (*model["upper"](z[:4],2),(.6*x+3*y-3*h)/2)
    span=2*loop*log(X/M)
    need(steps[3]==steps[6],"same MSSM grid")
    mids=[(*start,constant(0.))]
    for _ in range(steps[3]):
        mids.append(step(mids[-1],span/steps[3],middle,degree,ceiling))
    up=mids[-1]
    R=exp(up[4])

    s=loop*log(model["INPUT"]/X)
    # Reset the four couplings to their forward enclosures along each
    # backward segment. Equality follows from uniqueness of ODE continuation.
    upward=[(g5*g5,up[3],h0*h0,ls*ls)]
    need(steps[4]==steps[5],"same high grid")
    for _ in range(steps[4]):
        upward.append(step(upward[-1],s/steps[4],high,degree,ceiling))
    hi=upward[-1]
    base=(*hi,*(a if type(a) is D else constant(a) for a in (*init,1.,1.,0.,0.,0.,-1.,0.,0.)))
    end=base
    for start_high in reversed(upward[1:]):
        end=step((*start_high,*end[4:]),-s/steps[5],
                 lambda z:model["unif_soft"](z,strict),degree,ceiling)
    hs=end[4:14]
    U,H,S,T,T12,F,At,Ah,As,Bs=hs
    Z,ZS=exp(end[14]),exp(end[15])
    eps=m*5*g5/(ls*X)
    q=model["rootq"](eps,S,As,Bs)
    r=3*h0/ls
    xX=-mu/R
    gm=(xX+r*q)/Z-rho
    b0=Ah-As+Bs
    Delta=3*gm/(r/(eps*Z)+rho+gm)
    bX=b0*xX+3*gm*Z-r*(1+eps*q)*(2*q*q-As*q+S)
    qi=model["rootq"](eps*ZS,init[2])
    xI=rho+gm-r*ZS/Z*qi
    bI=2*xI-3*rho-r*ZS/Z*(init[2]-1+(1-qi)**2)
    detI=model["determinant"](init[0],init[1],xI,bI)
    detX=model["determinant"](U,H,xX,bX)
    coeff=model["transfer_eno"](g5,hs,b0+Delta) if strict else tuple(map(constant,model["A4"]))

    if transfer in ("C","D"):
        coeff=tuple(v/(g*g) for v,g in zip(model["upper"](start,2),start[:3]))

    def down(z):
        x,y,_,h=z[:4]
        cc=z[14:17] if strict else (0.,)*3
        return (*model["mssm_soft"](z,cc,2),0.,0.,0.,3*h-.6*x-3*y)

    def stability(z,dz):
        ceiling(z,dz)
        u,d,q3,u3=z[4:8]
        soft_tube=model["soft_data"](z[:14],[a.b for a in hs])[2]
        need(all(a.l>.50 and a.h<2. for row in soft_tube for a in row),"sfermion paths")
        du,dd=dz[4:6]
        B=(bX/xX).b+z[10]
        J=xX.b**2*iexp(z[17])
        Dflat=u+d+2*J-2*isqrt(B**2*J)
        slope=(d+J)*du+(u+J)*dd+(u+d+2*J-B**2)*J*dz[17]-2*J*B*dz[10]
        path.append([a.l for a in (q3,u3,u+J,d+J,Dflat,slope)])

    soft0=model["soft_init"](up[:4],hs)
    base=tuple(a if type(a) is D else constant(a) for a in (*soft0,*coeff,0.))
    out=base
    for loc in reversed(mids[1:]):
        out=step((*loc[:4],*out[4:]),-span/steps[6],down,degree,stability)
    u,d,sf,at,db=model["soft_data"](out[:14],hs)
    hat=model["match_gauge"](low,sf,mu,ma)
    L=model["Lratio"](t,mu,ma)
    bare,matched=model["anomaly"](start,L,coeff)
    tt=model["top_terms"](low,t,sf,mu,ma,*bare,at)
    quart=sum(model["quartic"](low,t,sf,mu,ma,*bare[:2],True,at))
    ymatch=low[3]*(1+sum(tt))**2*(1+t**-2)
    zeta=.5*(91.1876/m)**2
    c=(1-t*t)/(1+t*t)
    b=-ma**2*t/(1+t*t)
    # Unprojected inverse couplings at the self-consistently determined switch.
    a=2*loop
    Lh=log(g5/h0)
    Ls=log(g5/ls)
    gauge=tuple(1/u-g5**-2-a*d for u,d in zip(up,(.4*Lh,2*Ls,Lh+3*Ls)))
    result=(m*matched[1]*exp(v[5])/W-1,
            (-m*matched[2]*exp(v[6])-G)/1.e4,quart-low[4],
            u+mu**2-ma**2/(1+t*t)-zeta*c,
            d+mu**2-ma**2*t*t/(1+t*t)+zeta*c,
            *(a-b for a,b in zip(hat,start)),ymatch-y0,(bX-b/R+db*xX)/(3*Z),*gauge)
    bottom=[min(z) for z in zip(*path)]
    print(transfer,"trajectory lower bounds",*(round(x,6) for x in bottom))
    need(all(a>b for a,b in zip(bottom,(.60,.50,.09,.50,.16,.5))),"trajectory")
    need(.5<xI<1 and 0<gm<2 and detI>0 and detX>0,"GM high scale")
    need(.5<abs(mu)<ma<2. and .5<abs(xX)<2. and 0<abs(L)<2 and .1<ls<1.5,"boxes")
    need(.8<dI<(1.44 if transfer=="C" else 1.2) and 1<init[0]+dI+2*xI*xI<4,"input")
    need(all(a>0 for q in sf for a in q),"sfermions")
    need(W<m*matched[0]<G,"bino hierarchy")
    need(0<coeff[1]<1.14 and (not strict or coeff[1]>1.),"wino coefficient")
    need(1.8<t<2 and L*mu>0,"angle and sign")
    need(0<g5<1 and 3*X/g5<model["INPUT"],"heavy hierarchy")
    need(hi[0]*103*loop<1,"species diagnostic")
    # The extrapolated heavy input eigenmass fails the narrower tolerance.
    # Either diagonal above 1.44 already suffices.
    need(dI+xI*xI>1.44,"different high-mass reading")
    need(.23<h1 and .36<h2 and .57<h3 and y0<.5,"scale check")
    ratio=coeff[1]+L
    need(0<ratio<.04,"cancellation fraction")
    delta=loop*(24*h3 + 25*h2 + 9*h1/5 - 6*y0)
    frozen=W*delta/ratio
    if transfer=="A":
        need(10025<frozen<10033 and 6700<W*loop*24*h3/ratio<6800,"fixed A stress")
    return result,(gm,L,xX,sqrt(up[3]),xI,detI,detX,coeff[1],As,m*matched[0],X*ls/g5,X*h0/g5,exp(v[5]),exp(v[6]),ratio,delta,frozen)

RADII=tuple(r*1.e-6 for r in (65,95,1.,.72,.75,.04,.04,.15,.2,.4,.025,1.8,2.4))

def prove(transfer,degree=6,verbose=False):
    radii=RADII
    h=40
    steps=(20,122,132,104,h,h,104)
    out,obs=residual(transfer,radii,steps,degree)
    J=[p.d for p in out]
    B=inverse(J)
    caps=[]
    for i,row in enumerate(B):
        c=dot(row,[p.x for p in out]).norm()
        err=[(float(i==j)-dot(row,col)).norm() for j,col in enumerate(zip(*J))]
        cap=((I(c)+dot(err,radii))/radii[i]).h
        caps.append(cap)
    if verbose:
        labels=("GM","L/m","x_X","top_X","x_I","det_I","det_X","k2","A_s",
                "bino","M_Sigma","M_HC","wino_factor","gluino_factor",
                "residual_fraction","beta_shift","frozen_sensitivity")
        for key,q in zip(labels,obs,strict=True):
            print(transfer,key,q.b)
    return max(caps),obs


if __name__=="__main__":
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("cases",nargs="*",help="subset of A E C D, default all")
    args=parser.parse_args()
    for transfer in args.cases or CENTERS:
        cap,_=prove(transfer,6,True)
        need(cap<.95,"certificate inconclusive")
        print("PASS U66 contraction bound",transfer,cap,flush=True)
