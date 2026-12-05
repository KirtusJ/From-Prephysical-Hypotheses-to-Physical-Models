"""Walsh coefficients of the eight-tick return from exact fixed-sign propagations."""
from collections import Counter
from fractions import Fraction


def position_numerators(noise):
    # exp(-i*pi*x/4) and a Hadamard sign are residues modulo eight.
    state={(0,0,0):1}
    for tick in range(8):
        after=Counter()
        for (x,rail,phase),paths in state.items():
            for out in range(2):
                flip=out*(rail+((noise>>tick)&1))
                after[x+1-2*out,out,(phase-x+4*flip)%8]+=paths
        state=after
    result={}
    for x in range(-8,9,2):
        total=0
        for rail in range(2):
            a,b,c,d=[state[x,rail,j]-state[x,rail,j+4] for j in range(4)]
            if a*b+b*c+c*d-a*d:
                raise ArithmeticError("irrational position component")
            total+=a*a+b*b+c*c+d*d
        result[x]=total
    if sum(result.values())!=256:
        raise ArithmeticError(result)
    return result


if __name__=="__main__":
    positions=[position_numerators(noise) for noise in range(256)]
    values=[p[0] for p in positions]
    coefficients={}
    for mask in range(256):
        coefficient=Fraction(sum(v*(-1)**((mask&s).bit_count()) for s,v in enumerate(values)),256)
        if coefficient:
            coefficients[mask]=coefficient
    for s,v in enumerate(values):
        if sum(w*(-1)**((s&m).bit_count()) for m,w in coefficients.items())!=v:
            raise ArithmeticError(s)
    print("support by degree",sorted(Counter(m.bit_count() for m in coefficients).items()))
    for degree in sorted(set(m.bit_count() for m in coefficients)):
        m=max((m for m in coefficients if m.bit_count()==degree),key=lambda m:abs(coefficients[m]))
        print("order",degree,"strongest term",tuple(i+1 for i in range(8) if m & 1<<i),
              coefficients[m], "absolute weight",sum(abs(v) for s,v in coefficients.items() if s.bit_count()==degree))
    example=sum(1<<(i-1) for i in (2,3,4,7))
    for parity in (0,1):
        support=[s for s in range(256) if (s&example).bit_count()%2==parity]
        for m in range(1,256):
            if m.bit_count()<=3 and sum((-1)**((s&m).bit_count()) for s in support):
                raise ArithmeticError("lower moment differs from fair independent signs")
        probability=Fraction(sum(values[s] for s in support),256*len(support))
        print("return at parity",parity,probability)
    print("calibration table: ticks, weight in return numerator")
    for m,w in coefficients.items():
        if m:
            print(tuple(i+1 for i in range(8) if m&1<<i),w)
    full={}
    for m in range(256):
        vector=[Fraction(sum(p[x]*(-1)**((m&s).bit_count()) for s,p in enumerate(positions)),256)
                for x in range(-8,9,2)]
        if any(vector):
            full[m]=vector
    for s,p in enumerate(positions):
        for j,x in enumerate(range(-8,9,2)):
            if sum(v[j]*(-1)**((s&m).bit_count()) for m,v in full.items())!=p[x]:
                raise ArithmeticError((s,x))
    print("full law support",sorted(Counter(m.bit_count() for m in full).items()))
    hidden=[(sum(map(abs,v)),m,v) for m,v in full.items() if m not in coefficients]
    if hidden:
        size,m,v=max(hidden)
        print("largest return-invisible mask",tuple(i+1 for i in range(8) if m&1<<i),
              "TV for opposite parities",size/256,"signed numerator",v)
