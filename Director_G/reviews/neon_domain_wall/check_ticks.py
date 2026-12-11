"""Exact path checks for the split-step spinor walk. Coordinates are in Z[zeta24]."""

from collections import defaultdict
from functools import cache

ZERO = (0,)*8
ONE = (1,)+(0,)*7


@cache
def root(n):
    a = list(ONE)
    for _ in range(n % 24):
        last = a.pop()
        a.insert(0, -last)
        a[4] += last
    return tuple(a)


def times_root(a, n):
    z = [0]*8
    for j, v in enumerate(a):
        if v:
            for k, c in enumerate(root(n+j)):
                z[k] += c*v
    return tuple(z)


def add_entry(out, key, a, phase):
    b = times_root(a,phase)
    out[key] = tuple(x+y for x,y in zip(out[key],b))


def gamma(mu, spin):
    a,b = divmod(spin,2)
    # Pauli Y|j> = i (-1)^j |1-j>.
    if mu == 0:
        return spin^3, 0
    if mu == 1:
        return spin^3, 6+12*b
    if mu == 2:
        return spin^2, 12*b
    return spin^2, 6+12*a


def rotate(state, angle):
    return {(r,s): times_root(z,-angle(r)*(1-2*(s//2))) for (r,s),z in state.items()}


def shift(state, mu, direction):
    out = defaultdict(lambda: ZERO)
    for (r,s),z in state.items():
        t,phase = gamma(mu,s)
        assert s != t
        dest = list(r)
        dest[mu] += direction
        dest = tuple(dest)
        # S+ shifts P+ forwards; S- shifts P- backwards.
        add_entry(out,(r,s),z,0)
        add_entry(out,(dest,s),z,0)
        add_entry(out,(r,t),z,phase+(12 if direction==1 else 0))
        add_entry(out,(dest,t),z,phase+(0 if direction==1 else 12))
    return {k:z for k,z in out.items() if any(z)}


def rotate_rephased(state, angle, phase):
    return {k:times_root(v,phase) for k,v in rotate(state,angle).items()}


def full_column(rephase):
    # Launch at the first positive-mass slice. Ring length >=4 means no alias
    # among final displacements -1,0,+1. All eight shifts have denominator 2.
    state = {((0,0,0,0),0):ONE}
    for mu in range(4):
        state = rotate_rephased(state,lambda _:5,5 if rephase else 0)
        state = shift(state,mu,1)
        state = rotate_rephased(state,lambda _:-5,-5 if rephase else 0)
        state = shift(state,mu,-1)
    return rotate_rephased(state,lambda r: -1 if r[3]<0 else 1,1 if rephase else 0)


def ratios(column):
    # Look for two coordinates differing by a primitive 12th-root factor.
    lookup = {value:state for state,value in column.items()}
    for state,value in column.items():
        for phase in (2,10,14,22):
            other = times_root(value,phase)
            if other in lookup:
                return state,lookup[other],phase


def spin_mixers():
    # Basis columns (|j> +/- z^p |k>)/sqrt(2), where gamma|j>=z^p|k>.
    for mu in range(4):
        basis = {}
        signs = {}
        for j in range(4):
            k,p = gamma(mu,j)
            if k < j:
                continue
            back,q = gamma(mu,k)
            assert back==j and (p+q)%24==0
            for label,sign in ((j,0),(k,12)):
                assert (p+sign+q)%24==sign  # gamma times the j component
                assert (sign+p+sign)%24==p   # gamma times the k component
                basis[label] = {j:0,k:(p+sign)%24}
                signs[label] = 1 if sign==0 else -1
        r = (0,0,0,0)
        for direction in (1,-1):
            for spin in range(4):
                composed = defaultdict(lambda: ZERO)
                for label,components in basis.items():
                    if spin not in components:
                        continue
                    dest = list(r)
                    if direction == signs[label]:
                        dest[mu] += direction
                    for out,p in components.items():
                        add_entry(composed,(tuple(dest),out),ONE,p-components[spin])
                composed = {k:v for k,v in composed.items() if any(v)}
                assert composed == shift({(r,spin):ONE},mu,direction)
    # Three HS factors, including normalization (sqrt2)^3.
    for col in range(2):
        psi = {col: ONE}
        for _ in range(3):
            out = defaultdict(lambda: ZERO)
            for j,z in psi.items():
                for i in range(2):
                    add_entry(out,i,z,6*j+12*i*j)
            psi = out
        # sqrt(2)^3 zeta8 = 2(1+i).
        for i,z in psi.items():
            assert z == (tuple(2*(x+y) for x,y in zip(ONE,root(6))) if i==col else ZERO)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    raw = full_column(False)
    relative = full_column(True)
    assert raw.keys() == relative.keys()
    assert all(times_root(v,1) == relative[k] and not any(relative[k][1::2]) for k,v in raw.items())
    spin_mixers()
    found = ratios(raw)
    witness_a = ((0,0,0,-1),0)
    witness_b = ((0,1,0,0),3)
    assert raw[witness_a] == (0,16,0,16,0,-8,0,-16)
    assert raw[witness_b] == (0,16,0,16,0,0,0,-8)
    assert times_root(raw[witness_a],2) == raw[witness_b]
    print("Nonzero output coordinates:",len(raw))
    print("Primitive root ratio witness:",found)
    print("All 32 local shift columns equal their explicit product of two degree-2 mixers.")
