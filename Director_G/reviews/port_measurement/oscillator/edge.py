"""Exact inputs, Arb enclosures and an independent finite loss simulation.
No optimizer, data files or conditional sampling. Run with python -BO edge.py.
"""
from math import comb
from pathlib import Path
import json
from flint import arb, ctx


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def closed(ea, eb, z, D):
    # eta_A, eta_B, 2*Var(P), squared displacement
    u, v = ea/(1-ea), eb/(1-eb)
    a = (u*D/(1+u*z)).sqrt().erf()
    b = (1+v)/((v+z)*(v+1/z)).sqrt() * (-D/(v+z)).exp()
    return a, b


def gap(a, b, visibility=1):
    return 2*((a*a+(visibility*b)**2).sqrt()-1)


def beam(ea, eb, z, D, N):
    # Real Hermite functions in the i^n |n> convention. Only the source
    # is projected. Loss is exact on that source, and retains every event.
    rt = [arb(n).sqrt() for n in range(N+1)]
    c = [(2*z.sqrt()/(1+z)).sqrt()*(-D/(2*(1+z))).exp()]
    for n in range(N-1):
        term = (2*D).sqrt()*c[n]
        if n:
            term += (z-1)*rt[n]*c[n-1]
        c.append(term/((1+z)*rt[n+1]))
    norm = sum(x*x for x in c)
    check(0 < norm < 1, 'source norm')
    c = [x/norm.sqrt() for x in c]

    # Values and slopes at the origin. Hermite integration on the
    # positive half-axis by the oscillator Wronskian.
    h = [arb.pi().sqrt().sqrt()**-1, arb(0)]
    for n in range(2, N):
        h.append(-rt[n-1]*h[n-2]/rt[n])
    sign = {(i,j):h[i]*rt[2]*rt[j]*h[j-1]/(j-i)
            for i in range(0,N,2) for j in range(1,N,2)}

    def arms(e, lost):
        plus = [c[i+lost]*(arb(comb(i+lost,lost))*e**i*(1-e)**lost).sqrt()
                for i in range(N-lost)]
        minus = [(-x if (i+lost)%2 else x) for i,x in enumerate(plus)]
        return plus, minus

    def avg_sign(v):
        return 2*sum(v[i]*v[j]*sign[i,j] for i in range(0,len(v),2)
                     for j in range(1,len(v),2))

    a = b = ta = tb = arb(0)
    for lost in range(N):
        p, m = arms(ea, lost)
        ta += sum(x*x for x in p)
        a += (avg_sign(p)-avg_sign(m))/2
        p, m = arms(eb, lost)
        tb += sum(x*x for x in p)
        b += sum((-1)**i*x*y for i,(x,y) in enumerate(zip(p,m)))
    for tr in [ta,tb]:
        check(tr.contains(1) and tr.rad() < arb('1e-35'), 'beam trace')
    return a,b,1-norm


def run():
    ctx.prec = 512
    cases = [
        ('below', '.5857','.5857','.25','4',-1),
        ('tiny', '.59','.59','.038','26.2',1),
        ('ordinary', '.6','.6','1','4',-1),
        ('squeezed', '.6','.6','.25','4',1),
        ('margin', '.7','.7','.5','1',1),
        ('unequal', '.75','.6','.5','1',1)]
    results = {}
    for name,ea,eb,z,D,direction in cases:
        args = list(map(arb, [ea,eb,z,D]))
        a,b = closed(*args)
        delta = gap(a,b)
        check(direction*delta > 0, name)
        record = dict(eta_sign=ea,eta_parity=eb,z=z,D=D,A=a,B=b,excess=delta,
                      critical_visibility=(1-a*a).sqrt()/b,
                      energy=args[3]/2+(args[2]+1/args[2]-2)/4)
        if name in ['ordinary','squeezed','margin','unequal']:
            N = 80
            af,bf,tail = beam(*args,N)
            cost = 2*tail.sqrt()
            check(abs(a-af) < cost and abs(b-bf) < cost, 'trace-distance check')
            check(direction*gap(af,bf) > 0, 'finite sign')
            record['beam'] = dict(levels=N,omitted_norm_squared=tail,
                                  expectation_budget=cost,A=af,B=bf,excess=gap(af,bf))
        if name == 'squeezed':
            # Same unit spin axes throughout. An actual reversible flag
            # operation, followed optionally by a second, inaccessible copy.
            check(575**2+48**2 == 577**2, 'unit settings')
            def score(v, x=a, y=b):
                return (2*(575*x+48*v*y))/577
            def rotate(v, c, s):
                x,y = v
                return (c*x-s*y, s*x+c*y)
            initial = (arb(1),arb(0))
            weak = rotate(initial,arb(24)/25,arb(7)/25)
            tag = rotate(initial,arb(0),arb(1))
            back = rotate(tag,arb(0),arb(-1))
            check(back == initial and weak[0]**2+weak[1]**2 > arb('.99999'), 'flag')
            # Each independent ignored copy contributes one overlap.
            vis = dict(coherent=initial[0],weak=weak[0],copied=tag[0],
                       restored=back[0],uncleared_copy=back[0]*tag[0])
            fix = {k:score(v) for k,v in vis.items()}
            finite = {k:score(v,af,bf) for k,v in vis.items()}
            record.update(fixed_axis=fix, finite_fixed_axis=finite)
            for test in [fix,finite]:
                check(test['copied'] < 2 and test['weak'] < 2 < test['coherent'] and
                      test['coherent'] > arb('2.00044') and
                      test['restored'].overlaps(test['coherent']) and
                      test['uncleared_copy'].overlaps(test['copied']), 'record and recovery')
            check(gap(a,b,arb('.96')) < 0, 'even after reoptimizing')
            check(delta > arb('.00045'), 'margin')
        if name == 'tiny':
            check(arb('1.21e-18') < delta < arb('1.22e-18'), 'small difference')
        print(name, float(delta), float(record['critical_visibility']))
        results[name] = record
    Path('edge.json').write_text(json.dumps(dict(precision_bits=ctx.prec,rows=results),
                                            default=str,indent=2)+'\n',encoding='utf8')


if __name__ == '__main__':
    run()
