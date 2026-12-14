"""Exact prime-power accounting and finite controls for a random memory ceiling.
Each embedding gives a deterministic transition on the projective plane.
The infinite tail proof is in math/variable.tex. This program checks finite
prefixes and uses an explicit asymptotic inequality as a stated input.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import prod, isqrt
from itertools import combinations
from collections import Counter
import sys, argparse, json

# Isolated mode by design. Import only the sibling integer frame program.
from importlib.util import spec_from_file_location, module_from_spec
spec=spec_from_file_location('tri_tree',Path(__file__).with_name('tree.py'))
tri=module_from_spec(spec)
spec.loader.exec_module(tri)
def need(ok,msg):
    if not ok:raise RuntimeError(msg)

def primes():
    for p in range(5,200,4):
        if all(p%k for k in range(2,1+isqrt(p))):
            a=next(i for i in range(p) if (i*i+1)%p==0)
            need(0<a<p-a,"roots")
            yield p,a
def proj(p,v):
    x=next((t%p for t in v if t%p),None)
    need(x is not None,'zero vector')
    c=pow(x,-1,p)
    return tuple(t*c%p for t in v)
def mix(p,a,x,i,j):
    y=list(x)
    f=pow(1+a,-1,p)
    y[i]=(x[i]+x[j])*f
    y[j]=(x[i]-x[j])*f
    return proj(p,y)
def graph(p,a):
    pts=[(1,0,0)]
    seen=set(pts)
    # The projective closure of a single ray under the generators.
    for x in pts:
        for i,j in combinations(range(3),2):
            y=mix(p,a,x,i,j)
            z=mix(p,-a,y,i,j)
            need(z==x,'reversal')
            if y not in seen:
                seen.add(y)
                pts.append(y)
        for i in range(3):
            y=proj(p,[b*(a if k==i else 1) for k,b in enumerate(x)])
            if y not in seen:
                seen.add(y)
                pts.append(y)
    need(len(pts)<=p*p+p+1,'projective bound')
    return len(pts)

def reduce_ray(v,p,a):
    return proj(p,[(x+y*a)%p for x,y in zip(v[::2],v[1::2])])
def axis(r):
    ix=[i for i,c in enumerate(r) if c]
    return ix[0] if len(ix)==1 else -1
def bound():
    # Tail above the 12th prime, split at X = 8e9. For p > X the
    # remaining probability is <= exp(-X/2) at X. For integer n>=X
    # exp(-n/2) <= 120*(2/n)^5 <= 3840/n^5, from the exponential series.
    tests=list(primes())[:12]
    t=1
    expected=Q(0)
    for p,a in tests:
        expected+=(p*p+p+1)*(t-Q(t,p*p))
        t=Q(t,p*p)
    X=8*10**9
    # E[W ; p > X] <= sum_{n=X}^\infty 3(n+1)^2 Pr[p>n]
    # <= 46080 sum n^-3 <= 23040/(X-1)^2.
    ceiling=expected+(X*X+X+1)*t+Q(23040,(X-1)**2)
    lo,hi=int(expected*10**10),1+int(ceiling*10**10)
    need(37*10**10<lo and hi<38*10**10,'cost')
    return dict(primes=[p for p,_ in tests],prefix_mean=str(expected),
                residual=str(t),conditional_upper=str(ceiling),
                interval_units_1e10=[lo,hi],assumption="Bennett et al., q=4, x>=8000000000")
def trials(K=6):
    _,edges=tri.graph(K)
    tests=[(p,a) for p,s in primes() if p<=1<<(K-1) for a in (s,-s)]
    weights=[]
    t=Q(1)
    for p,_ in tests:
        weights.append(t-t/p)
        t/=p
    need(all(a>b for a,b in zip(weights,weights[1:])),'sorted weights')
    counts=Counter()
    maxima={}
    collision=None
    naive=Q(0)
    mixtures=Counter()
    vertices=(Q(0),Q(1,4),Q(2,5),Q(1))
    for r in edges:
        h,v=r
        counts[h]+=1
        y=tri.cal(r)
        norms=[tri.sq(v[i:i+2]) for i in range(0,6,2)]
        hits=[axis(reduce_ray(v,p,a)) for p,a in tests]
        if h==0:
            j=norms.index(1)
            need(all(j==a for a in hits),'bad basis')
            q=[Q(2,3) if i==j else Q(1,6) for i in range(3)]
        else:
            # All embeddings not listed miss an axis on any nonbasis
            # ray through K since their prime is > 2^(K-1).
            q=[]
            for j in range(3):
                n=min(t for i,t in enumerate(norms) if i!=j and t)
                indices=[k for k,w in enumerate(hits) if w==j]
                d=prod(tests[k][0] for k in indices)
                need(n%d==0 and n<=1<<(h-1),'prime factors')
                hit=sum((weights[k] for k in indices),Q(0))
                need(hit<=1-Q(1,n),'mass')
                any_axis=sum((w for w,i in zip(weights,hits) if i>=0),Q(0))
                q.append(Q(1,3)+hit/2-any_axis/6)
            if hits[0]>=0:
                e=Q(2,3)-y[hits[0]]
                if e>naive:
                    naive=e
                    collision=dict(level=h,numerators=list(v),predicted=hits[0],
                                   true=str(y[hits[0]]),excess=str(e-Q(1,3)))
        need(sum(q)==1 and min(q)>=0,'output distribution')
        err=sum(abs(a-b) for a,b in zip(q,y))/2
        need(err<=Q(1,3),'TV')
        maxima[h]=max(maxima.get(h,0),err)
        # Homogeneous interpolation. Both endpoints of each affine interval
        # suffice by convexity, also for the single test when theta>=1/4.
        if h>0:
            aweights={j:sum((w for w,i in zip(weights,hits) if i==j),Q(0)) for j in range(3)}
            total=sum(aweights.values())
            hit0=hits[0]
        else:
            hit0=norms.index(1)
            aweights={i:int(i==hit0) for i in range(3)}
            total=1
        for theta in vertices:
            a=(1-theta)/3
            radius=max((1-a)/2,(2-4*a)/3)
            high=1-radius
            low=radius/2
            for j in range(3):
                target=(1-theta)*y[j]+theta*Q(norms[j],2**h)
                mix=Q(1,3)*(1-total)+low*total+(high-low)*aweights[j]
                need(abs(mix-target)<=radius,'mixed law')
                if theta>=Q(1,4):
                    fix=(high if hit0==j else low) if hit0>=0 else Q(1,3)
                    need(abs(fix-target)<=radius,'fixed law')
            mixtures[str(theta)]+=1
    need(naive>Q(1,3),'single prime must fail')
    return dict(level_counts=dict(sorted(counts.items())),rays=len(edges),tests=tests,
                interpolation_check_counts=dict(mixtures),
                largest_error={i:str(q) for i,q in sorted(maxima.items())},
                fixed_5_adverse=collision)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    data={'expectation':bound(),'simulation':trials(),
          'state_counts':{p: [graph(p,a),graph(p,-a)] for p,a in list(primes())[:6]}}
    if args.save:args.save.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('PASS',data['simulation']['rays'],'rays, mean scaled by 1e10 in',
          data['expectation']['interval_units_1e10'],'and single-embedding adverse case')
if __name__=='__main__':main()
