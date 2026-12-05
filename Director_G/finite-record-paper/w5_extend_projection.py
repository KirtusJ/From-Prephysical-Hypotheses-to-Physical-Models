"""Exact all-fields test of one-bit quotients of the later-horizon register."""
from collections import Counter, defaultdict
from itertools import combinations, product

def rows(t):
    for w in product((1,-1),repeat=t):
        x,rail,tag,sign,vis=0,1,0,1,[0]*(2*t-1)
        for s,a in enumerate(w,1):
            vis[x+t-1]+=1
            if a==rail==-1: sign=-sign
            x+=a
            rail=a
            if s==2 and x==0: tag=2+int(a==1)
            if s==3 and a==-1 and x!=-1: tag^=1
            if 5<=s<t and a==-1: tag^=1<<(s-3)
        yield (x,rail),tag,sign,vis

def audit(t):
    # Split interference coefficients by original tag XOR. Quotienting by
    # span(k) adds exactly the sector indexed by k to the original law.
    coeff=defaultdict(Counter)
    groups=defaultdict(list)
    for vertex,tag,sign,vis in rows(t):
        groups[vertex].append((tag,sign,vis))
    for v,g in groups.items():
        for (a,sa,va),(b,sb,vb) in combinations(g,2):
            d=tuple(i-j for i,j in zip(va,vb))
            d=min(d,tuple(-i for i in d))
            coeff[a^b][v,d]+=sa*sb
    assert not any(coeff[0].values())
    good=[k for k in range(1,1<<(t-3)) if not any(coeff[k].values())]
    print(t, 'vertex law surviving quotient directions:',good)
    return good

if __name__=='__main__':
    for t in range(6,10): audit(t)
