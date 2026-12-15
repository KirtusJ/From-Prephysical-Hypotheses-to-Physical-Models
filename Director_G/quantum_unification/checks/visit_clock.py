"""Visit sequences, uniform spectral density on [0,1]. Decimal endpoints are
the actual input to the certificate. No assumed global optimality.
"""
from pathlib import Path
from argparse import ArgumentParser
import json
from flint import arb,ctx
from fractions import Fraction as F

# (interval counts in each two-branch waveform, total time units 1e-10,
#  internal block end times, thresholds phase and record as decimal strings).
SPECS=[
 (4, [48],[24,48],489295318012,[],[288730865744],"0.0635","0.00039"),
 (32,[64,24],[48,56],625655528600,[392593914284],[428790990132],"0.0075","0.000006")
]
scale=10**10
def need(cond,why):
    if not cond:raise RuntimeError(why)
def grid(ns,T,b):
    starts=[0]+b
    ends=b+[T]
    x=[0];y=[]
    for n,u,v in zip(ns,starts,ends):
        for j in range(1,n):
            t=u+(v-u)*(arb(j)/(2*n)).sin_pi()**2
            k=(t+F_arb(1,2)).floor().unique_fmpz()
            need(k is not None,'ambiguous rounding')
            x.append(int(k))
        x.append(v)
        y.extend((-1)**i for i in range(n))
    need(all(v>u for u,v in zip(x,x[1:])), 'ordered')
    return x,y
def F_arb(a,b):
    return arb(a)/b
def schedule(spec):
    g,s,d,T,a,b,_,_=spec
    u=grid(s,T,a); v=grid(d,T,b)
    allcuts=sorted(set(u[0]+v[0]))
    rows=[]
    i=j=0
    for l,r in zip(allcuts,allcuts[1:]):
        if l==u[0][i+1]:i+=1
        if l==v[0][j+1]:j+=1
        p,q=u[1][i],v[1][j]
        pair=[(p+q)//2,(p-q)//2]
        need(sum(map(abs,pair))==1 and (not rows or rows[-1][2:]!=pair),'visit')
        rows.append([l,r,*pair])
    need(len(rows)==sum(s+d)-1,'no missed cuts')
    return rows

def series(ts,ys,degree):
    # Multiply both exact answers by λ=1+x. The nontrivial
    # terms are (1-cos(rλ))/r and sin(rλ)/r for r>0.
    a=[l-r for l,r in zip([0]+ys,ys+[0])]
    n=sum(v*v for v in a)
    norm=[arb(n),arb(n)]+[arb(0)]*(degree-1)
    ph=[arb(0)]*(degree+1)
    err=arb(0)
    for j,t in enumerate(ts):
        for i in range(j):
            m=a[i]*a[j]
            if not m:continue
            r=F_arb(t-ts[i],scale)
            sn,cs=r.sin_cos()
            ph[0]+=m*(1-cs)/r
            norm[0]+=2*m*sn/r
            f=arb(m)
            for k in range(1,degree+1):
                sn,cs=cs,-sn
                ph[k]-=f*cs
                norm[k]+=2*f*sn
                f=f*r/(k+1)
            err+=abs(f)
    # Taylor remainder for either trigonometric term.
    return ph,norm,err/10**(degree+1)

def polynomial(p,x):
    v=p[-1]
    for c in p[-2::-1]:v=v*x+c
    return v

def certificate(spec,degree=52,cells=4096):
    g,ns,nd,T,_,_,target,budget=spec
    ep=arb(target);en=arb(budget)
    visits=schedule(spec)
    times=[0]+[r for l,r,f,p in visits]
    A,B,er=series(times,[f+p for l,r,f,p in visits],degree)
    C,D,es=series(times,[f-p for l,r,f,p in visits],degree)
    p=[g*g*(a-b)/2 for a,b in zip(A,C)]
    p[0]+=arb.pi()/4;p[1]+=arb.pi()/4
    z=[g*g*(b+d)/2 for b,d in zip(B,D)]
    margin=g*g*(er+es)
    need(margin<arb('1e-13'),('remainder',margin))
    phase=rec=arb(0)
    for k in range(cells):
        x=F_arb(2*k-cells,cells*10).union(F_arb(2*k+2-cells,cells*10))
        a=(abs(polynomial(p,x))+margin/2)/(1+x)
        b=(polynomial(z,x)+margin)/(1+x)
        phase=phase.max(a);rec=rec.max(b)
    need(phase<ep and rec<en,('upper',phase,rec))
    # Reverse the first probe and re-evaluate at the central setting
    # by an independent sum over pairs of actual visits.
    H=arb(0)
    def J(t):
        if not t:return arb(0)
        x=F_arb(t,scale)
        return (1-x.cos())/x
    for j,(s,t,f,v) in enumerate(visits):
        for a,b,u,h in visits[:j]:
            w= -f*h-u*v
            if w:H+=w*(J(t-b)-J(s-b)-J(t-a)+J(s-a))
    need((g*g*H).overlaps(arb.pi()/4-p[0]) and g*g*H>arb('0.65'),'wrong probe sign')
    # Independent errors of one time tick on each boundary (start fixed).
    r=F_arb(len(visits),scale)
    u=F_arb(11,10)
    slip=2*g*g*u**2*(F_arb(T+1,scale)*r)/3
    growth=2*g*u*r/arb(3).sqrt()
    total=(ep+slip)**2+(en.sqrt()+growth)**2
    ppm=4500 if g==4 else 80
    need(total*10**6<ppm and min(t-s for s,t,_,_ in visits)>2,'jitter')
    need(ep**2+5*en<arb('0.006'),'wrong gate fidelity')
    return dict(g=g,slots=len(visits),duration_ticks=T,min_width_ticks=min(r-l for l,r,f,w in visits),
                max_phase_error=target,max_record=budget,one_tick_infidelity_ppm=ppm,
                worst_infidelity_upper=str(F(target)**2+F(budget)),duration_unit='1e-10',
                columns=['start','end','f','p'],rows=visits)
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    ctx.dps=66
    data=dict(taylor_degree=52,subintervals=4096,dilation=['0.9','1.1'],law='uniform dw on [0,1]',
              schedules=[certificate(spec) for spec in SPECS])
    if args.save:args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS two rounded schedules over [0.9,1.1], intervals', [s['slots'] for s in data['schedules']])
if __name__=='__main__':main()
