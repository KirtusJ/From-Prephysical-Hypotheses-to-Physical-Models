"""Interval checks of the visiting schedules for uniform dw on [0,1].
The phase and residual integrals reduce to endpoint sums. Root finding
only suggests a bracket. Acceptance uses two opposite strict signs.
Outputs are rounded down to integer bins, with interval containment.
"""
import json
from pathlib import Path
from argparse import ArgumentParser
from flint import arb,ctx

def need(b,label):
    if not b: raise RuntimeError(label)

def floorbin(x,places):
    u=x*10**places
    q=u.floor().unique_fmpz()
    need(q is not None and q<=u and u<q+1,('ambiguous bin',x))
    return int(q)

def jumps(signs):
    return [l-r for l,r in zip([0]+signs,signs+[0])]

def values(cuts,s,d,g,phase_only=False):
    # y = s or d has |y|=1. Its self-phase contains a term
    # linear in total time which cancels between the two branches.
    a,b=jumps(s),jumps(d)
    phase=slope=arb(0)
    record=arb(sum(k*k for k in a+b))/2
    need(len(a)==len(b)==len(cuts) and not sum(a) and not sum(b),'endpoints')
    for j,t in enumerate(cuts):
        for i in range(j):
            p=a[i]*a[j]-b[i]*b[j]
            if p==0 and phase_only:continue
            q=a[i]*a[j]+b[i]*b[j]
            if p==q==0:continue
            r=t-cuts[i]
            need(r>0,'ordering')
            sn,cs=r.sin_cos()
            J=(1-cs)/r
            phase+=p*J
            slope+=p*(sn-J)
            if not phase_only:record+=q*sn/r
    return g*g*phase/2,g*g*slope/2,g*g*record

def nested(n):
    x=[arb(0)]+[(arb(j)/(4*n)).sin_pi()**2 for j in range(1,2*n)]+[arb(1)]
    s=[(-1)**(j//2) for j in range(2*n)]
    d=[(-1)**j for j in range(2*n)]
    return x,s,d

def witness():
    t=arb(1)/4
    # 1,2,1 with no reversal of a probe. First evaluate
    # the full jump form, then recompute from real Gram moments.
    th,_,R=values([k*t for k in range(4)],[1,1,1],[1,-1,1],1)
    j=lambda k:(1-(k*t).cos())/(k*t)
    c=lambda k:(k*t).sin()/(k*t)
    B=2-2*c(1)
    C=4*c(1)-2*(1+c(2))
    A=4*(1+c(2))-2*(3*c(1)+c(3))
    theta=4*j(1)-2*j(2)
    need((A+B).overlaps(R) and theta.overlaps(th),'three directions')
    odd=(2*A).sinh()*(2*B).sinh()-(2*C).sinh()**2-(2*theta).sin()**2
    need(A*B>C*C and odd<0,'mixed negative partial transpose')
    return [floorbin(z,14) for z in (A,B,C,theta,odd,4*(-2*(A+B)).exp()*odd)]

def root(n,g):
    x,s,d=nested(n)
    def at(t,fast=True):return values([t*u for u in x],s,d,g,fast)
    pi=arb.pi()
    start=(192*n*n/(pi*g*g)).root(3)
    T=start
    for _ in range(12):
        ph,dil,_=at(T)
        y=ph+pi/4
        if abs(y)<arb('1e-86'):break
        T=(T-T*y/dil).mid()
    # Log an exact decimal center. Test a closed interval of radius 10^-75.
    center=floorbin(T,80)
    T=arb(center)/10**80
    err=arb(1)/10**75
    a,b=T-err,T+err
    need(at(a)[0]+pi/4>0 and at(b)[0]+pi/4<0,('bracket',n,g))
    ph,dil,E=at(a.union(b),False)
    need(ph.overlaps(-pi/4) and dil<0 and E>0,'enclosure')
    raw=at(start)[0]+pi/4
    return dict(n=n,g=g,center_e80=center,T_e9=floorbin(T,9),
                minus_log10_E_e8=floorbin(-E.log()/arb(10).log(),8),
                phase_dilation_e9=floorbin(dil,9),
                untuned_phase_error_e9=floorbin(raw,9))

def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    ctx.dps=133
    rows=[root(n,4) for n in (2,3,4,6,8,12,16,24,32)]
    need(all(r['untuned_phase_error_e9']<0 for r in rows),'asymptotic substitution')
    data=dict(precision=ctx.dps,law='uniform dw on [0,1]',witness_e14=witness(),
              witness_fields=['A','B','C','theta','PPT bracket','odd determinant of four times partial transpose'],
              rows=rows,radius_power=-75)
    if args.save:args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS field visits, three visits NPT and',len(rows),'brackets')
if __name__=='__main__':main()
