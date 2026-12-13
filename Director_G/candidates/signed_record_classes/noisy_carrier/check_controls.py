"""Check the commuting sign representation and a two-probe bank intervention."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product

from check_transport import gram_law
from check_walk import errors


def sign_average(t,k,gamma):
    law=Counter()
    for signs in product((-1,1),repeat=k):
        weight=Q(1)
        for sign in signs:
            weight *= (1+sign*gamma)/2
        active={(0,0):1}
        for j in range(t):
            following=Counter()
            for (x,previous),a in active.items():
                following[x+1,0]+=a
                following[x-1,1]+=a*signs[j%k]*(-1 if previous else 1)
            active=following
        for v,a in active.items():
            law[v]+=weight*Q(a*a,2**t)
    return dict(law)


def probe_loop(d,commuting=False):
    n=4**d
    first_word=2+2*d
    flip=1 | ((1<<n)-1)<<first_word
    # Q flips low U and all W. A phase on V instead of W commutes with Q.
    phase_bit=2 if commuting else first_word
    seed_states=[s | (errors(d,s)<<first_word) for s in range(4*n)]
    state={}
    for a,b,h in product((0,1),(0,1),seed_states):
        env=h
        sign=1
        for _ in range(2):
            if a: env^=flip
            if b and (env>>phase_bit)&1: sign=-sign
        assert env==h and sign==(-1 if a and b and not commuting else 1)
        state[a,b,h]=sign
    scores=[]
    for measured in (0,1):
        amplitudes=defaultdict(int)
        for (a,b,h),amp in state.items():
            for z in (0,1):
                if measured==0:
                    amplitudes[z,b,h] += amp*(-1 if a and z else 1)
                else:
                    amplitudes[a,z,h] += amp*(-1 if b and z else 1)
        norm=sum(v*v for v in amplitudes.values())
        scores.append(Q(sum((-1 if a^b else 1)*v*v for (a,b,_),v in amplitudes.items()),norm))
    return scores


def native_probe(d, commuting, read):
    # Each layer is a single Hadamard followed by a fixed basis permutation.
    # Probe bits are 0,1. The bank follows, with a spare after its record bits.
    n=4**d
    seed_bits=2*d+2
    word_bit=seed_bits+2
    spare=word_bit+n
    flip=(1<<2) | (((1<<n)-1)<<word_bit)
    target=4 if commuting else word_bit
    layer={(s | (errors(d,s)<<seed_bits))<<2:(1,1) for s in range(4*n)}
    def identity(v):
        return v
    def flip_bank(v):
        return v^flip if v&1 else v
    def cnot(v):
        return v^(1<<target) if v&2 else v
    cycle=[(spare,flip_bank),(target,cnot),(target,identity)]
    schedule=[(0,identity),(1,identity),*cycle,*cycle,(read,identity)]
    for bit,permute in schedule:
        move=1<<bit
        following=defaultdict(lambda:[0,0])
        for v,(a,c) in layer.items():
            for z in (0,move):
                w=permute((v&~move)|z)
                following[w][0]+= -a if v&move and z else a
                following[w][1]+=c
        layer=following
    norm=4*n*2**len(schedule)
    assert sum(a*a for a,c in layer.values())==sum(c for a,c in layer.values())==norm
    def parity(v):
        return -1 if ((v&1)^((v>>1)&1)) else 1
    return (Q(sum(parity(v)*a*a for v,(a,c) in layer.items()),norm),
            Q(sum(parity(v)*c for v,(a,c) in layer.items()),norm))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    for k in range(1,6):
        for gamma in (Q(-1),Q(0),Q(1,8),Q(1)):
            for t in range(1,k+3):
                assert sign_average(t,k,gamma)==gram_law(t,k,gamma)
    for d in (1,2,3):
        assert probe_loop(d)==[1,1]
        assert probe_loop(d,commuting=True)==[0,0]
        for read in (0,1):
            assert native_probe(d,False,read)==(1,0)
            assert native_probe(d,True,read)==(0,0)
    print("Sign ensemble matches bank transport. Two-probe scores: 2; commuting control: 0.")
