"""R8 v0.1. Static exhaustive checks, no trajectory fit or sampled estimator."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import log2, sqrt
from pathlib import Path
import json

def require(value, reason):
    if not value:
        raise ArithmeticError(reason)

E=tuple(range(8))
B=(0,1)
def pairings(remaining,d):
    if not remaining:
        yield tuple(d[i] for i in E)
        return
    a,*rest=remaining
    for b in rest:
        yield from pairings([v for v in rest if v!=b],{**d,a:b,b:a})

def shift(J,k):
    return tuple((J[(i-k)%8]+k)%8 for i in E)

def endpoints(J,x,n):
    out=[x]
    for _ in range(n):
        out=[w for y in out for w in ((y+1)%8,J[(y+1)%8])]
    return out

def accepts(J):
    return all(sorted(endpoints(J,i,3))==list(E) for i in E)

def matrix_test(J):
    r=[[int(y==(x+1)%8 or y==J[(x+1)%8]) for y in E] for x in E]
    return all(sum(r[x][i]*r[i][j]*r[j][y] for i in E for j in E)==1 for x in E for y in E)

def decode(J):
    two=[frozenset(endpoints(J,x,2)) for x in E]
    mark=[int(two[(x+1)%8]==two[(J[x]+1)%8]) for x in E]
    return [tuple(mark[(x+s)%8] for s in (-1,0,1)) for x in E]

def matching_check():
    matches=list(pairings(list(E),{}))
    require(len(set(matches))==len(matches)==105,'matching denominator')
    require(all(all(J[x]!=x and J[J[x]]==x for x in E) for J in matches),'mate')
    passes=[J for J in matches if accepts(J)]
    require(passes==[J for J in matches if matrix_test(J)],'matrix cross-check')
    J0=(1,0,4,7,2,6,5,3)
    require(len(passes)==8 and set(passes)=={shift(J0,i) for i in E},'one rotation class')
    seen={}
    for J in passes:
        words=decode(J)
        require(set(words)==set(product(B,repeat=3)),'addresses')
        seen[words.index((0,0,0))]=J
        for i,(a,b,c) in enumerate(words):
            require(words[J[i]]==(a,b,1-c),'pair convention')
            require(words[(i+1)%8]==(b,c,a^(b|(1-c))),'feedback')
        for d in range(1,4):
            windows=Counter(tuple(words[(i+j)%8][2] for j in range(d)) for i in E)
            require(len(windows)==2**d and set(windows.values())=={8//2**d},'word counts')
    require(set(seen)==set(E) and seen[0]==J0,'anchor')
    # Enumerate all nonsingular third-bit feedback rules independently.
    solutions=[]
    for f in product(B,repeat=4):
        def tick(w):
            a,b,c=w
            return b,c,a^f[2*b+c]
        seq=[(0,0,0)]
        for _ in range(7):
            seq.append(tick(seq[-1]))
        if len(set(seq))==8 and tick(seq[-1])==seq[0]:
            solutions.append(f)
    require(set(solutions)=={(1,0,1,1),(1,1,0,1)},'feedback solutions')
    # A commuting pairing and a single two-edge rewiring are negative controls.
    adverse=[tuple((i+4)%8 for i in E),(2,4,0,7,1,6,5,3)]
    require(all(j in matches and not accepts(j) for j in adverse),'controls')
    w=decode(J0)
    table=[dict(i=i,mate=J0[i],abc=w[i],out=w[(i+1)%8][2],
                paired_out=w[(J0[i]+1)%8][2]) for i in E]
    bad_words=sorted(set(product(B,repeat=4))-{tuple(r['abc'])+(r['out'],) for r in table})
    return dict(tested=len(matches),passed=len(passes),anchors=seen,table=table,feedback=solutions,
        forbidden=bad_words,adverse_unique_endpoints=[[len(set(endpoints(j,i,3))) for i in E] for j in adverse])

def hierarchy():
    # Finite coordinate checks of algebraic identities, including the seam.
    total=0
    for k in range(1,6):
        m=8**k
        for t in range(-m,m):
            require((t%m)%(m//8)==t%(m//8),'resolution')
            require(((t+1)%m)==(t%m+1)%m,'carry')
            require((t//(m//8))%8==((t%m)//(m//8)),'level formula')
            total+=1
        require((-1)%m==m-1 and 0%m==0,'all-level seam')
    return total

def bell():
    # Four local strategies, each missing exactly one CHSH sign.
    truth=(1,1,1,-1)
    model={}
    for a,b,c,d in product((-1,1),repeat=4):
        corr=(a*c,a*d,b*c,b*d)
        losses=tuple(i for i in range(4) if corr[i]!=truth[i])
        require(len(losses) in (1,3),'local bound')
        if len(losses)==1:
            model[losses[0]]=(a,b,c,d)
    require(len(model)==4,'loss classes')
    rows=[]
    for S in (Q('2.63221'),Q('2.82244'),2*sqrt(2),Q(4)):
        p=(4-S)/8
        q=(1-p)/3
        mu=[[p if i==j else q for j in range(4)] for i in range(4)]
        tv=max(sum(abs(x-y) for x,y in zip(u,v))/2 for u in mu for v in mu)
        s=sum(truth[i]*mu[i][j]*model[j][i//2]*model[j][2+i%2] for i in range(4) for j in range(4))
        if isinstance(S,Q):
            require(tv==(S-2)/6 and s==S,'exact variation')
        else:
            require(abs(tv-(S-2)/6)<1e-14 and abs(s-S)<1e-14,'floating Tsirelson')
        mutual=sum(float(v)*log2(float(4*v))/4 for row in mu for v in row if v)
        rows.append(dict(S=float(S),diameter_tv=float(tv),four_strategy_information=mutual))
    return rows

def main():
    d=matching_check()
    data=dict(matching=d,address_checks=hierarchy(),bell=bell())
    Path('checks.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS',d['tested'],d['passed'],data['address_checks'],data['bell'])
if __name__=='__main__':
    main()
