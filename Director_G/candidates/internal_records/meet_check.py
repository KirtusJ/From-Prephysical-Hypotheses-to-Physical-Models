"""Packed ring replay. All exact shifts and count comparisons use Python integers."""
from functools import cache
from itertools import product
from pathlib import Path
import sys


def need(test,msg):
    if not test:
        raise ValueError(msg)


def case(d):
    n,c = 2*d+15,d+4
    ring = (1<<n)-1
    def advance(state,t):
        p,x = state
        for _ in range(t):
            p,x = x,p^x^(((x<<1)|(x>>(n-1))|(x>>1)|(x<<(n-1)))&ring)
        return p,x

    def measure(state):
        return tuple((advance(state,t)[1]>>c)&1 for t in (1,5))

    def start(u,v,noise=0):
        s = (u<<(c-d))|(v<<(c+d))|(noise<<(2*d+9))
        p,q = advance((0,s),d-1)
        need(((q>>(c-1))&7)==u+4*v,'inputs')
        return p,q

    inputs = list(product(range(2), repeat=2))
    truth = [(a|b,a&b) for a,b in inputs]
    score = lambda entries:sum((2*a+b)<<(2*j) for j,(a,b) in enumerate(entries))
    trials = [start(*bits) for bits in inputs]
    sig = score(map(measure,trials))
    failures = sum(measure(start(a,b,k))!=want for (a,b),want in zip(inputs,truth)
                   for k in range(64))
    need(failures==(64 if d==2 else 0),'truth table')
    bad = sum(measure(advance((0,1<<(c+s*(d+4))),d-1))==(0,1) for s in (-1,1))
    need(bad==2,'edge')
    lanes = [(h,i) for h in range(2) for i in range(-4-h,0)
             if ((trials[0][h]^trials[2][h])>>(c+i))&1]

    def cut(places):
        masks = [sum(1<<(c+i) for j,i in places if j==h) for h in (0,1)]
        return [measure((p^masks[0],q^masks[1])) for p,q in trials]

    good = []
    for bits in product(range(2), repeat=len(lanes)):
        chosen = [s for s,on in zip(lanes,bits) if on]
        if cut(chosen)==[truth[j^2] for j in range(4)]:
            good.append(chosen)
    least = min(map(len,good),default=99)
    if d>=6:
        minimal = [(1,-2),(1,-1)] if d%2==0 else [(0,-2),(1,-4),(1,-3),(1,-1)]
        need(minimal in good and len(minimal)==least,'replacement')
    return [d,sig,failures,bad,len(lanes),len(good),least,score(cut([(1,-1)]))]


@cache
def raw():
    return [case(d) for d in range(1,37)]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('MEET ')]
    need(rows==list(raw()) and len(rows)==36,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['MEET '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 36 exact rows')


if __name__=='__main__':
    replay()
    print('PASS 36 spacings, 9216 environments, 72 edge tests, four damaged fixtures rejected')
    print(raw()[:7])
