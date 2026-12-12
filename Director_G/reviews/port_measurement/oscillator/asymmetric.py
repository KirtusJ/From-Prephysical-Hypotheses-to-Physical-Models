"""Asymmetric Edge analysis and independent noisy Selector design checks.
Run with python -IBO asymmetric.py. No import from the original replays.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
from flint import arb,ctx

ctx.prec=256


def check(ok,label):
    if not ok:
        raise ArithmeticError(label)


def ball(q):
    return arb(q.numerator)/q.denominator


def atan_sum(n,N):
    return sum(Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(N))


# Alternating bounds in Machin's identity.
lo=16*atan_sum(5,26)-4*atan_sum(239,9)
hi=16*atan_sum(5,27)-4*atan_sum(239,8)
check(ball(lo)<arb.pi()<ball(hi),'pi')


def series(v,pairs):
    r=(v-1)/(v+1)
    t=2/(2+v)
    raw=Q(0)
    energy=Q(0)
    for k in range(pairs):
        n=2*k+1
        x=Q(comb(2*k,k),4**k*n)*t**n/(1-r**n)
        raw+=x
        energy+=x*r**n/(1-r**n)
    tail=t**(2*pairs+1)/((1-t*t)*(1-r**(2*pairs+1)))
    return 2*raw/hi,2*(raw+tail)/lo,2*energy/lo


def rational_witness():
    v=Q('2.25628')
    S,_,B=series(v,8)
    t=Q(1,5000)
    c,s=2*t/(1+t*t),(1-t*t)/(1+t*t)
    gain=S-1/(1+s)-(1-s)*B
    check(c*c+s*s==1 and gain>Q(1,10**8),'15-photon witness')
    left,right=Q('2.25627636'),Q('2.25627638')
    low,high=series(left,20)[1],series(right,20)[0]
    check(low<Q(1,2)<high,'susceptibility root')
    return dict(v=str(v),c=str(c),s=str(s),S_lower=ball(S),B_upper=ball(B),
                margin_lower=ball(gain*c*c),bracket=[str(left),str(right)],
                left_upper=ball(low),right_lower=ball(high))


def sign(n,m):
    # Bare momentum sign in the real Hermite frame.
    if n%2:
        n,m=m,n
    check(n%2==0 and m%2==1,'parity')
    f=arb(comb(n,n//2)*comb(m-1,m//2)*2*m)/(2**(n+m-1)*arb.pi())
    return (-1)**(n//2+m//2)*f.sqrt()/(m-n)


def pulled(n,m,a):
    return sum((comb(n,k)*comb(m,k)*(1-a)**(2*k)*a**(n+m-2*k)).sqrt()
               *sign(n-k,m-k) for k in range(min(n,m)+1))


def propagate():
    # Independent scalar expectation: propagate an unnormalized trial state
    # through each loss channel including every lost photon count.
    v=arb(225628)/100000
    a,b=2/(2+v),v/(1+v)
    r=2*b-1
    c,s=arb(10000)/25000001,arb(24999999)/25000001
    ns=[0]+list(range(1,16,2))
    f={0:arb(1)}
    for n in ns[1:]:
        f[n]=c*pulled(0,n,a)/(1-r**n)
    norm=sum(t*t for t in f.values())
    def transmit(t):
        rows=[]
        for k in range(16):
            rows.append({n-k:x*(comb(n,k)*t**(n-k)*(1-t)**k).sqrt()
                         for n,x in f.items() if n>=k})
        check(sum(x*x for row in rows for x in row.values()).overlaps(norm),'loss count')
        return rows
    # Input parity on the reflected branch supplies (-1)^(n+k).
    A=sum(u*w*sign(i,j) for row in transmit(a) for i,u in row.items()
          for j,w in row.items() if (i+j)%2==1)
    B=sum((-1)**k*x*x for k,row in enumerate(transmit(b)) for x in row.values())
    excess=2*(c*A+s*B)/norm-2
    check(excess>arb('1e-15'),'loss witness')
    return dict(CHSH_excess=excess,occupation=sum(n*f[n]**2 for n in ns)/norm)


def small_cutoff():
    # Interval Schur test for *all* spin axes. Photon numbers 0..3.
    v=arb('2.25627').union(arb('2.25656'))
    r=(v-1)/(v+1)
    a=2/(2+v)
    A=[[pulled(i,j,a) for j in (1,3)] for i in (0,2)]
    def cover(lo,hi,depth):
        s=ball(lo).union(ball(hi))
        def B(i,j):
            return sum(A[i][k]*A[j][k]/(1-s*r**(2*k+1)) for k in (0,1))
        x=1-(1+s)*B(0,0)
        y=1-s*r**2-(1-s**2)*B(1,1)
        det=x*y-(1+s)*(1-s**2)*B(0,1)**2
        if x>0 and det>0:
            return 1
        check(depth<24,'unresolved box')
        mid=(lo+hi)/2
        return cover(lo,mid,depth+1)+cover(mid,hi,depth+1)
    return dict(v_interval=['2.25627','2.25656'],pieces=cover(Q(0),Q(1),0),A=A)


def selector():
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
    def stats(b,e):
        law=terms+[(e/192,arb(-3))]
        g=sum(t*(1+b*x).log() for t,x in law)
        var=sum(t*(1+b*x).log()**2 for t,x in law)-g*g
        slope=sum(t*x/(1+b*x) for t,x in law)
        return g,var,slope
    b=arb(33)/100
    e=arb(1)/10000
    g0=stats(b,0)[0]
    critical=-192*g0/(1-3*b).log()
    mean=64*sum(t*x for t,x in terms)
    check(critical<e<mean,'bet mismatch')
    l,u=arb(0),b
    for _ in range(130):
        m=(l+u)/2
        if stats(m,e)[2]>0:
            l=m
        else:
            u=m
    check(stats(l,e)[2]>0>stats(u,e)[2],'optimality')
    best=l.union(u)
    mu,var,_=stats(best,e)
    def power(n,m=mu,s=var):
        t=n*m-arb(1000).log()
        check(t>0,'Cantelli regime')
        return t*t/(n*s+t*t)
    N=59591752
    check(power(N-1)<arb('.95')<power(N),'horizon')
    rounded=stats(arb('0.214065'),e)
    def sufficient(b):
        m,s,_=stats(b,e)
        check(m>0,'positive log growth')
        root=((19*s).sqrt()+(19*s+4*m*arb(1000).log()).sqrt())/(2*m)
        n=int(float(root*root))+1
        check(power(n,m,s)>arb('.95'),'design')
        gap=(n-1)*m-arb(1000).log()
        check(gap<0 or power(n-1,m,s)<arb('.95'),'first')
        return n
    examples={str(i):sufficient(arb(i)/1000) for i in (50,75,100,125,150,175,200)}
    # Fixed horizon IID alternative, exponential lower-tail Markov bound.
    # Choose b and power tau before any data. This does not optimize either.
    def exp_horizon(b,tau):
        law=terms+[(e/192,arb(-3))]
        moment=1+sum(t*((-tau*(1+b*x).log()).exp()-1) for t,x in law)
        check(0<moment<1,'negative moment')
        n=int(float((arb(20).log()+tau*arb(1000).log())/(-moment.log())))+1
        def fail(N):
            return (tau*arb(1000).log()+N*moment.log()).exp()
        check(fail(n)<arb('.05')<fail(n-1),'exponential horizon')
        return dict(b=b,tau=tau,n=n,moment=moment,tail=fail(n))
    negative=exp_horizon(arb(1)/8,arb(1)/2)
    return dict(exponential=negative,rounded_horizon=sufficient(arb('0.214065')),millistakes=examples,log_zero=critical,mean_zero=mean,drift_at_100ppm=stats(b,e)[0],
                b=best,mu=mu,N=N,probability=power(N),rounded_power=power(N,*rounded[:2]))


if __name__=='__main__':
    d=dict(witness=rational_witness(),propagation=propagate(),
           cutoff=small_cutoff(),selector=selector())
    Path('asymmetric.json').write_text(json.dumps(d,indent=2,default=str)+'\n',encoding='utf8')
    print('PASS',d['cutoff']['pieces'],d['propagation'])
