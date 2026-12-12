"""Finite binary signed layers for an exact biased sign stream and its compression."""
from fractions import Fraction as F
from math import isqrt
from check_cost import retained_mass


def four_squares(n):
    pairs={}
    for a in range(isqrt(n)+1):
        for b in range(isqrt(n-a*a)+1):
            pairs.setdefault(a*a+b*b,(a,b))
    for v,pair in pairs.items():
        if n-v in pairs:
            return (*pair,*pairs[n-v])
    raise ValueError("No four-square representation")


def walsh4(vector,indices):
    a,b,c,d=(vector[i] for i in indices)
    for i,x in zip(indices,(a+b+c+d,a-b+c-d,a+b-c-d,a-b-c+d)):
        vector[i]=x/2


def reduce_column(column):
    """Orthogonal operations mapping a dyadic unit vector to a signed basis row."""
    v=list(map(F,column))
    operations=[]
    while (scale:=max(x.denominator for x in v))>1:
        nums=[int(x*scale) for x in v]
        odds=[j for j,a in enumerate(nums) if a%2]
        assert len(odds)%4==0
        for j in odds:
            if nums[j]%4==3:
                v[j]=-v[j]
                operations.append(("minus",(j,)))
        for i in range(0,len(odds),4):
            quartet=tuple(odds[i:i+4])
            walsh4(v,quartet)
            operations.append(("walsh",quartet))
        assert max(x.denominator for x in v)<scale
    j=next(i for i,a in enumerate(v) if a)
    assert abs(v[j])==1 and sum(a*a for a in v)==1
    if v[j]<0:
        operations.append(("minus",(j,)))
    return j,operations


def act(v,op):
    kind,ix=op
    if kind=="walsh":
        walsh4(v,ix)
    elif kind=="minus":
        v[ix[0]]=-v[ix[0]]
    else:
        i,j=ix
        v[i],v[j]=v[j],v[i]


def compile_matrix(matrix):
    columns=[list(row) for row in zip(*matrix)]
    operations=[]
    for target,col in enumerate(columns):
        i,ops=reduce_column(col)
        if i!=target:
            ops.append(("swap",(i,target)))
        for op in ops:
            for v in columns:
                act(v,op)
        operations.extend(ops)
    assert columns==[[int(j==i) for i in range(len(matrix))] for j in range(len(matrix))]
    return operations[::-1]


def pair_layer(v,pairs,sign_rows=(),perm=None):
    """Unnormalized edge propagation. For input >=0 on first rail, outputs +,+."""
    out=[0]*len(v)
    for i,j in pairs:
        out[i]=v[i]+v[j]
        out[j]=v[i]-v[j]
    for i in sign_rows:
        out[i]=-out[i]
    if perm is not None:
        i,j=perm
        out[i],out[j]=out[j],out[i]
    return out


def native(v,op):
    kind,ix=op
    if kind=="walsh":
        a,b,c,d=ix
        others=[i for i in range(len(v)) if i not in ix]
        idle=list(zip(others[::2],others[1::2]))
        result=pair_layer(pair_layer(v,[(a,b),(c,d),*idle]),[(a,c),(b,d),*idle])
    else:
        pairs=list(zip(range(0,len(v),2),range(1,len(v),2)))
        result=pair_layer(pair_layer(v,pairs),pairs,ix if kind=="minus" else (),ix if kind=="swap" else None)
    return [F(x,2) for x in result]


def stream_matrix():
    # M is left quaternion multiplication by 2+i+j+k, of squared norm 7.
    m=((2,-1,-1,-1),(1,2,-1,1),(1,1,2,-1),(1,-1,1,2))
    block=[]
    for i in range(8):
        row=[]
        for j in range(8):
            if i//4==j//4:
                a=3*int(i==j)
            else:
                a=m[i-4][j] if i>=4 else -m[j-4][i]
            row.append(F(a,4))
        block.append(row)
    return block


def stream(t):
    matrix=stream_matrix()
    gates=compile_matrix(matrix)
    for j in range(8):
        v=[int(i==j) for i in range(8)]
        for gate in gates:
            v=native(v,gate)
        assert v==[row[j] for row in matrix]
    states={0:[F(1),F(0),F(0),F(0)]}
    for time in range(t):
        next_states={}
        for word,v in states.items():
            out=[sum(a*b for a,b in zip(row,v)) for row in (r[:4] for r in matrix)]
            for s in range(2):
                next_states[word|(s<<time)]=out[4*s:4*s+4]
        states=next_states
    masses={s:sum(a*a for a in v) for s,v in states.items()}
    assert all(w==F(9,16)**(t-s.bit_count())*F(7,16)**s.bit_count() for s,w in masses.items())
    return len(gates)


def compressed_example(t,d):
    counts={s:9**(t-s.bit_count())*7**s.bit_count() for s in range(1<<t)}
    ranked=sorted(counts,key=counts.get,reverse=True)
    kept=ranked[:d]
    target=[counts[s] for s in kept]
    target[0]+=sum(counts[s] for s in ranked[d:])
    qbits=(4*d-1).bit_length()
    v=[F(0)]*(1<<qbits)
    for i,w in enumerate(target):
        for j,a in enumerate(four_squares(w)):
            v[4*i+j]=F(a,4**t)
    basis,ops=reduce_column(v)
    state=[int(i==basis) for i in range(len(v))]
    for op in reversed(ops):
        state=native(state,op)
    assert state==v
    weights={s:sum(x*x for x in state[4*i:4*i+4]) for i,s in enumerate(kept)}
    distance=sum(abs(weights.get(s,0)-F(w,16**t)) for s,w in counts.items())/2
    assert distance==1-retained_mass(t,d)
    return len(ops),distance


def packed_sign_sectors(slots):
    """Prepare the minimum number of occupied coordinates in the passive layout."""
    numerators = []
    for word in range(1 << slots):
        flips = word.bit_count()
        scale = 3**(slots-flips) * 7**(flips//2)
        entries = [2*scale, scale, scale, scale] if flips % 2 else [scale]
        assert sum(x*x for x in entries) == 9**(slots-flips) * 7**flips
        numerators.extend(entries)
    occupied = len(numerators)
    assert occupied == 5 * 2**(slots-1)
    dimension = 1 << (occupied-1).bit_length()
    assert dimension == 1 << (slots+2)
    state = [F(x,4**slots) for x in numerators] + [F(0)]*(dimension-occupied)
    basis, operations = reduce_column(state)
    actual = [int(i==basis) for i in range(dimension)]
    for operation in reversed(operations):
        actual = native(actual,operation)
    assert actual == state
    return occupied


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for t in (1,2,5,8):
        gates=stream(t)
    print("8-state sign emitter:",gates,"pairs of signed layers. Every column reproduced.")
    print("Occupied sign coordinates at T=1..4:",[packed_sign_sectors(t) for t in range(1,5)])
    for t,d in ((2,1),(3,5),(4,14)):
        steps,dist=compressed_example(t,d)
        print("T,words,pairs of preparation layers, operational error:",t,d,steps,dist)
