"""Verify the joint fixed-bet Chernoff design, with global tangent checks."""
from flint import arb,ctx
from pathlib import Path
import json
import mpmath as mp

ctx.prec=256
mp.mp.dps=70
rows=[
('0','.302392','.660249',9944889,17693339),
('25','.209818','.719342',13274717,22243718),
('50','.179566','.716709',16375791,27381727),
('70.21','.161736','.712886',19159039,32096443),
('100','.140592','.707002',23982266,40360571),
('150','.112551','.697865',35066365,59541445),
('200','.089757','.689890',52626180,90149743),
('300','.052767','.676713',142527356,248098989),
('400','.022482','.666136',749133652,1322196029)]


def check(ok,label):
    if not ok:
        raise ArithmeticError(label)


def law(ppm):
    # Exact increment law with independent false failures.
    h,q=arb(1)/5,arb(1)/16
    p,k=2*q/3,(2/(3*arb.pi())).sqrt()
    y=p*h*h/(1+h*h)
    w=(h*h*(1-q)+q*(1+2*k*k)-4*h*k*(q*(1-q)).sqrt())/(4*(1+h*h))
    mid=q*(arb(1)/2-k*k)
    terms=[]
    for weight,yes,no,reward,loss in [(2,y,w,12801480,48607930),
                                        (1,arb(0),mid,21144440,47769938)]:
        for prob,val in [(no,-loss),(yes,reward-loss),(p-yes,reward)]:
            terms.append((weight*prob/8,arb(val)/10**9))
    return terms+[(arb(ppm)/192000000,arb(-3))]


def moment(terms,b,t):
    m=arb(1)
    l=arb(0)
    g=arb(0)
    for p,x in terms:
        a=(1+b*x).log()
        f=(-t*a).exp()
        m+=p*(f-1)
        l-=p*f*x/(1+b*x)
        g-=p*f*a
    # Derivatives in the perspective coordinates lambda=t*b,t.
    return m,l/m,(g-b*l)/m


def design(row):
    ppm,x,y,N,old=row
    terms=law(ppm)
    def fp(z):
        return mp.mpf(z.mid().str(63,radius=False))
    fterms=[(fp(p),fp(z)) for p,z in terms]
    def station(b,t):
        M=1+sum(p*((1+b*z)**(-t)-1) for p,z in fterms)
        L=sum(p*z*(1+b*z)**(-t-1) for p,z in fterms)
        G=-sum(p*mp.log1p(b*z)*(1+b*z)**(-t) for p,z in fterms)/M
        return L, G*(mp.log(20)+t*mp.log(1000))-mp.log(1000)*mp.log(M)
    u,v=mp.findroot(station,(mp.mpf(x),mp.mpf(y)))
    b,t=arb(mp.nstr(u,44)),arb(mp.nstr(v,44))
    check(0<b<arb(1)/3 and t>0,'domain')
    m,dl,dt=moment(terms,b,t)
    a,c=arb(20).log(),arb(1000).log()
    H=(a+c*t)/(-m.log())
    n=int(float(H))+1
    upper=a+c*t+n*m.log()
    intercept=a+(n-1)*(m.log()-t*(dt+b*dl))
    s0=c+(n-1)*dt
    s1=c+(n-1)*(dt+dl/3)
    check(m<1 and upper<0 and min(intercept,s0,s1)>0,'global certificate')
    mu=sum(p*(1+b*z).log() for p,z in terms)
    var=sum(p*(1+b*z).log()**2 for p,z in terms)-mu**2
    def success(K):
        h=mu*K-c
        check(h>0,'growth')
        return h*h-19*K*var
    cant=int(float((((19*var).sqrt()+(19*var+4*mu*c).sqrt())/(2*mu))**2))+1
    check(success(cant-1)<0<success(cant),'Cantelli')
    M6=moment(terms,arb(x),arb(y))[0]
    rounded=int(float((a+c*arb(y))/(-M6.log())))+1
    check((rounded-1)*M6.log()>-a-c*arb(y)>rounded*M6.log(),'rounded')
    print(ppm,n,n-N,rounded,cant,cant-old,float(b),float(t))
    return dict(ppm=ppm,b=b,tau=t,N=n,N_rounded=rounded,handoff_N=N,
                cantelli=cant,handoff_cantelli=old,upper=upper,intercept=intercept,
                slope0=s0,slope1=s1,continuous_at_design=H)


def run():
    data=[design(r) for r in rows]
    data.append(design(('70.20855563768989',*rows[3][1:])))
    m=moment(law('100'),arb(7)/50,arb(7)/10)[0]
    def risk(n):
        return (arb(1000).log()*7/10+n*m.log()).exp()
    n=23984676
    check(risk(n)<arb(1)/20<risk(n-1),'simple design')
    Path('bet.json').write_text(json.dumps(dict(rows=data,simple=dict(M=m,
        N=n,risk=risk(n),relative_excess=arb(n-data[4]['N'])/data[4]['N'])),
        indent=2,default=str)+'\n',encoding='utf8')


if __name__=='__main__':
    run()
