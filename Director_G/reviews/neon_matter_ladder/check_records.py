"""Exact seven-link, two-plaquette record check; standard Python only.

Order: bottom horizontal 0,1; top horizontal 2,3; vertical rungs 4,5,6.
All horizontal arrows point right, all rungs up. Vertices are row-major.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

EDGES = ((0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5))
HEIGHTS = tuple(product(range(3), repeat=2))
INDEX = {h:i for i,h in enumerate(HEIGHTS)}
STARS = ((0,4),(1,6))
MAG = tuple(tuple((INDEX[((a+1)%3,b)], INDEX[((a-1)%3,b)]) if j==0 else
                  (INDEX[(a,(b+1)%3)], INDEX[(a,(b-1)%3)]) for a,b in HEIGHTS)
            for j in range(2))


def configs(source):
    return [tuple(x%3 for x in (source+a,source+b,-a,-b,-a,a-b,b)) for a,b in HEIGHTS]


def charges(e):
    d = [0]*6
    for x,(i,j) in zip(e,EDGES):
        d[i] += x; d[j] -= x
    return tuple(x%3 for x in d)


def kick(x, exponent):
    a,b = x
    return ((a,b),(-b,a-b),(b-a,-a))[exponent % 3]


def norm(x):
    a,b = x
    return a*a-a*b+b*b


def launch(i):
    return [(int(j==i),0) for j in range(9)]


def step(vec, fields, kind):
    # Eisenstein integer numerator. The common omitted denominator is 9 per
    # tick. The omitted global phase exp(-2i phi) cancels in all these reads.
    v = [kick(x,-sum(k!=0 for k in e)) for x,e in zip(vec,fields)]
    for pairs in MAG:
        nxt = []
        for i,(j,k) in enumerate(pairs):
            a,b=v[i]
            x,y = a+v[j][0]+v[k][0], b+v[j][1]+v[k][1]
            if kind == 3:  # 3[I+(omega-1)(I+X+X^-1)/3]
                nxt.append((3*a-x-y,3*b+x-2*y))
            elif kind == 6:  # 3[I-2(I+X+X^-1)/3]
                nxt.append((3*a-2*x,3*b-2*y))
            else:
                raise ValueError(kind)
        v=nxt
    return v


def marginal(fields, probs, subset):
    hist=defaultdict(F)
    for e,p in zip(fields,probs):
        hist[tuple(e[k] for k in subset)]+=p
    return hist


def distance(p,q):
    return sum((abs(p.get(k,0)-q.get(k,0)) for k in set(p)|set(q)),F())/2


def mean0(p):
    return p.get((1,),0)-p.get((2,),0)


def report(label, values):
    low = min(values)
    print(f"  {label}: minimum={float(low):.9f} at {[i+1 for i,v in enumerate(values) if v==low]};"
          f" mean={float(sum(values)/len(values)):.9f}; last={float(values[-1]):.9f}")


def dynamics(kind):
    fields = [configs(0),configs(1),configs(0)]
    vectors=[launch(0),launch(0),launch(INDEX[(1,0)])]
    gaps, tv, rung, ctrl = [],[],[],[]
    for tick in range(1,21):
        vectors=[step(v,f,kind) for v,f in zip(vectors,fields)]
        probs=[[F(norm(a),81**tick) for a in v] for v in vectors]
        assert all(sum(p)==1 for p in probs)
        single=[marginal(f,p,(0,)) for f,p in zip(fields,probs)]
        local=[marginal(f,p,(4,)) for f,p in zip(fields,probs)]
        gaps.append(abs(mean0(single[0])-mean0(single[1])))
        tv.append(distance(single[0],single[1]))
        rung.append(distance(local[0],local[1]))
        ctrl.append(distance(single[0],single[2]))
        for left,right in STARS:
            h=[marginal(f,p,(left,right)) for f,p in zip(fields,probs)]
            assert distance(h[0],h[1])==1
            # At the source corner both arrows point out; at the sink
            # the bottom arrow points in and the rung points out.
            def divergence(pair):
                x,y=pair
                return (x+y if left==0 else -x+y)%3
            assert all(divergence(z)==0 for z in h[0] if h[0][z])
            assert all(divergence(z)==(1 if left==0 else 2) for z in h[1] if h[1][z])
            assert all(divergence(z)==0 for z in h[2] if h[2][z])
        if tick==20:
            print(f"mu{kind}: tick-20 histograms on link 0 (signed order -1,0,1):")
            for h in single[:2]:
                print(" ",tuple(round(float(h[(v,)]),9) for v in (2,0,1)))
    for name,values in (("mean-E gap",gaps),("link 0 TV",tv),("link 4 TV",rung),("same-sector link 0 TV",ctrl)):
        report(name, values)
    if kind==3:
        assert sum(gaps)==3 and tv==gaps
        assert all(x==0 for x in ctrl[0:1])
    else:
        assert round(float(min(gaps)),4)==0.0175 and round(float(sum(gaps)/20),4)==0.2632
        t = gaps.index(min(gaps))
        print(f"  At the minimum mean gap (tick {t+1}), link-0 TV={float(tv[t]):.9f};"
              f" equal-prior success={float((1+tv[t])/2):.9f}")
        assert t+1 == 19 and tv.index(min(tv))+1 == 3


def projective_period():
    for source in (0,1):
        fields=configs(source)
        cols=[launch(i) for i in range(9)]
        sharp=[]; projective=[]
        for tick in range(1,109):
            cols=[step(v,fields,3) for v in cols]
            if norm(cols[0][0])==81**tick:
                sharp.append(tick)
            if all(cols[i][j] == (cols[0][0] if i==j else (0,0))
                   for i,j in product(range(9),repeat=2)):
                projective.append(tick)
        assert sharp[0] == 6 and projective[0] == 12
        print(f"  mu3 source={source}: first sharp return={sharp[0]},"
              f" first projective full-sector return={projective[0]}")

        cols=[launch(i) for i in range(9)]
        for tick in range(1,10):
            cols=[step(v,fields,6) for v in cols]
            trace=tuple(sum(cols[i][i][j] for i in range(9)) for j in (0,1))
            tr2=F(norm(trace),81**tick)
            if tr2.denominator != 1:
                assert (tick,tr2) == ((1,F(1,3)) if source==0 else (6,F(25,9)))
                print(f"  mu6 source={source}: |tr W^{tick}|^2={tr2} excludes any exact projective period")
                break
        else:
            raise AssertionError("No trace obstruction found")


def hidden_path(erased):
    seen={0}
    for _ in range(5):
        for j in erased:
            v,w=EDGES[j]
            if seen.intersection((v,w)):
                seen.update((v,w))
    return 2 in seen


def fragments():
    links=set(range(7))
    left,right=map(set,STARS)
    assert not left & right
    assert all(left.isdisjoint({i}) or right.isdisjoint({i}) for i in links)
    hist=[0]*8; minimal=[]
    for n in range(8):
        for block in combinations(range(7),n):
            measured=set(block)
            p,q=[marginal(configs(i),[F(1,9)]*9,block) for i in (0,1)]
            d=distance(p,q)
            assert d == int(not hidden_path(links-measured))
            if d==1:
                hist[n]+=1
                if all(hidden_path((links-measured)|{i}) for i in block):
                    minimal.append(block)
    print("  Perfect uniform-sector fragments by size 0..7:",hist)
    print("  Inclusion-minimal fragments:",minimal)
    assert hist == [0,0,4,22,30,20,7,1]
    assert distance(marginal(configs(0),[F(1,9)]*9,(0,4)),
                    marginal(configs(1),[F(1,9)]*9,(0,4)))==1


def matter_alias():
    b=(0,1,0,1,0,1)
    no_source=(1,0,0,1,0,1)
    with_source=(0,0,1,1,0,1)
    ext=(1,0,-1,0,0,0)
    shared_e=(1,0,0,0,0,0,0)
    bare=tuple((n-z)%3 for n,z in zip(no_source,b))
    inserted=tuple((n-z+q)%3 for n,z,q in zip(with_source,b,ext))
    assert sum(no_source)==sum(with_source)==3
    assert bare==inserted==charges(shared_e)
    print("  Common seven-link basis state, two different half-filled source/matter assignments:",shared_e)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for s in (0,1):
        expected=(s,0,(-s)%3,0,0,0)
        by_enumeration={e for e in product(range(3),repeat=7) if charges(e)==expected}
        assert by_enumeration==set(configs(s)) and len(by_enumeration)==9
    dynamics(3)
    dynamics(6)
    projective_period()
    fragments()
    matter_alias()
