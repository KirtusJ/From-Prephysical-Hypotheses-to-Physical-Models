"""Transport with the same one-use noisy marker, recycled or written once."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb
from check_walk import errors


def gram_law(t, banks, gamma):
    paths = defaultdict(list)
    for rails in product((0,1),repeat=t):
        x,old,sign,parities=0,0,1,0
        for j,b in enumerate(rails):
            if old == b == 1:
                sign = -sign
            if b:
                parities ^= 1 << (j%banks)
            x += 1-2*b
            old=b
        paths[x,old].append((parities,sign))
    answer={}
    for vertex, group in paths.items():
        terms=Counter()
        for m,s in group:
            for k,h in group:
                terms[(m^k).bit_count()] += s*h
        answer[vertex]=sum(v*gamma**p for p,v in terms.items()) / 2**t
    assert sum(answer.values())==1
    return answer


def explicit_walk(d, banks, ticks):
    # A bank packs its coherent seed below the actual record bits.
    n=4**d
    unit=2*d+2+n
    mask=((1<<n)-1) << (2*d+2) | 1
    active=[s | (errors(d,s) << (2*d+2)) for s in range(4*n)]
    envs=[0]
    for j in range(banks):
        envs=[env | (word << (j*unit)) for env in envs for word in active]
    layer={(0,0,env):(1,1) for env in envs}
    for t in range(1,ticks+1):
        following=defaultdict(lambda:[0,0])
        for (x,old,env),(a,c) in layer.items():
            for b in (0,1):
                dest=x+1-2*b,b,env ^ (mask << (((t-1)%banks)*unit) if b else 0)
                following[dest][0]+= -a if old==b==1 else a
                following[dest][1]+=c
        layer=following
        den=len(envs)*2**t
        law,counts=Counter(),Counter()
        for (x,b,_),(a,c) in layer.items():
            law[x,b]+=a*a
            counts[x]+=c
        assert {v:Q(a,den) for v,a in law.items()} == gram_law(t,banks,Q(1,2*n))
        assert all(Q(counts[t-2*j],den)==Q(comb(t,j),2**t) for j in range(t+1))


def check_delay():
    for k in range(1,9):
        for gamma in (Q(0),Q(1,8),Q(1,32),Q(1)):
            for t in range(1,k+3):
                finite=gram_law(t,k,gamma)
                fresh=gram_law(t,t,gamma)
                if t<=k+1:
                    assert finite==fresh
                else:
                    delta=Q(2,2**t)*(1-gamma**2)
                    assert finite[t-2,0]-fresh[t-2,0] == delta
                    assert finite[t-2,1]==fresh[t-2,1]
                if k==1:
                    assert finite==gram_law(t,t,Q(1))
    for k in (1,2,3):
        explicit_walk(1,k, min(5,k+2))
    assert sum(gram_law(3,3,Q(1,8))[1,b] for b in (0,1)) == Q(97,256)
    assert sum(gram_law(3,1,Q(1,8))[1,b] for b in (0,1)) == Q(5,8)
    print("Fresh and cyclic predictions checked through first divergence for K=1..8.")
    print("Explicit four-mark environments agree for one, two and three banks.")
    print("Tick 3, X=+1: fresh 97/256; reused 5/8; count 3/8.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_delay()
