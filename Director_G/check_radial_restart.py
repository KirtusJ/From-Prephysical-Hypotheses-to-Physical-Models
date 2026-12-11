"""All-output CHSH for a bounded sequence of radial reads on a three-sheet walk.

Uses only the Python standard library, or add --matrix for the independent NumPy check.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
import argparse


RADIUS = 6
CAP = 24
MAX_EXCURSIONS = 3
X, Z = (1, 0, 0), (0, 0, 1)
COS = (1, F(-1, 2), F(-1, 2))
SIN = (0, F(-1, 2), F(1, 2))  # sin(4 pi j / 3) divided by sqrt(3).


def dot(v, a):
    """Both vectors store Y divided by sqrt(3)."""
    return v[0]*a[0] + 3*v[1]*a[1] + v[2]*a[2]


def scale(k, a):
    return tuple(k*x for x in a)


def forward(v, gate):
    x, y, z = v
    d, j, s = gate
    return (s*(z*COS[j] + 3*y*SIN[j]), d*s*(z*SIN[j] - y*COS[j]), d*x)


def pullback(a, gate):
    x, y, z = a
    d, j, s = gate
    return (d*z, s*(x*SIN[j] - d*y*COS[j]), s*(x*COS[j] + 3*d*y*SIN[j]))


def first_passages(cap):
    # counts of equally likely increments after the deterministic first split
    live = {(1, 1, 0, 1): 1}
    hits = {}
    survival = {0: F(1), 1: F(1)}
    for tick in range(2, cap+1):
        nxt, stopped = Counter(), Counter()
        for (r, old, j, s), count in live.items():
            for d in (-1, 1):
                new_j = (j+r) % 3
                new_s = -s if old == d else s
                if r+d in (0, RADIUS):
                    stopped[d, new_j, new_s] += count
                else:
                    nxt[r+d, d, new_j, new_s] += count
        live = nxt
        den = 1 << (tick-1)
        hits[tick] = {key: F(n, den) for key, n in stopped.items()}
        survival[tick] = F(sum(live.values()), den)
        assert survival[tick] + sum(hits[tick].values()) == survival[tick-1]
    return hits, survival


HITS, SURVIVAL = first_passages(CAP)


@cache
def plan(v, ticks, rounds):
    # Choose the sign that maximizes the target. At zero choose positive.
    axis = X if abs(v[0]) > abs(v[2]) else Z
    stop = scale(-1 if dot(v, axis)<0 else 1, axis)
    if rounds == 0 or ticks < 2:
        return "read", stop
    timeout_sign = -1 if v[0]<0 else 1
    trial = list(scale(SURVIVAL[ticks]*timeout_sign, X))
    for duration in range(2, ticks+1, 2):
        for key, mass in HITS[duration].items():
            target = forward(v, key)
            _, obs = plan(target, ticks-duration, rounds-1)
            for k, value in enumerate(pullback(obs, key)):
                trial[k] += mass*value
    if dot(v, trial) > dot(v, stop):
        return "excursion", tuple(trial)
    return "read", stop


def correlation(a, b, contact=True):
    # Matrix of <sigma_i tensor sigma_j> with both Y factors in coordinate
    # vectors written as sqrt(3) times their stored values.
    matrix = ((1,-3,-3),(-3,9,-3),(-3,-3,0)) if contact else ((1,-3,0),(-3,9,0),(0,0,0))
    return sum(F(a[i]*matrix[i][j]*b[j],4) for i,j in product(range(3),repeat=2))


def correlations(axes, contact=True):
    a, b, c, d = axes
    return tuple(correlation(i,j,contact) for i,j in product((a,b),(c,d)))


def chsh(e):
    return e[0]+e[1]+e[2]-e[3]


def axes(ticks, rounds):
    return Z, plan((2,-1,-1),ticks,rounds)[1], scale(-1,plan((1,2,1),ticks,rounds)[1]), scale(-1,X)


def score(ticks, rounds):
    return chsh(correlations(axes(ticks,rounds)))


def matrix_check():
    """Propagate literal arm phases, signs, and end rail before multiplying spinors."""
    import numpy as np
    h = np.array([[1,1],[1,-1]], complex)/2**0.5
    x = np.array([[0,1],[1,0]], complex)
    y = np.array([[0,-1j],[1j,0]])
    z = np.diag([1,-1])
    direct = (x, y, z)
    # Enumerate each word up to the hard deadline. The two retained arms
    # accumulate opposite departure phases; store both Hadamard signs.
    literal = Counter()
    pending = Counter()
    def walk(t,r,d,j,upper,lower):
        if r in (0,6):
            literal[t,d,j,upper*lower] += 1
            return
        if t == CAP:
            pending[t] += 1
            return
        for nxt in (-1,1):
            walk(t+1,r+nxt,nxt,(j+r)%3,
                 -upper if d==nxt==-1 else upper,
                 -lower if d==nxt==1 else lower)
    walk(1,1,1,0,1,1)
    assert sum(pending.values()) == SURVIVAL[CAP]*(1<<(CAP-1))
    assert literal == {(t,*key):int(m*(1<<(t-1))) for t,row in HITS.items() for key,m in row.items()}
    stats = []
    for orientation in (1,-1):
        phase = np.exp(-2j*np.pi*orientation/3)
        gates = {}
        for _,d,j,s in literal:
            mat = np.diag([phase**j,s*phase**(-j)])@h
            gates[d,j,s] = mat if d==1 else x@mat
        def observable(a):
            return sum(float(k)*factor*pauli for k,factor,pauli in zip(a,(1,np.sqrt(3)*orientation,1),direct))
        @cache
        def propagate(v,t,r):
            choice,axis = plan(v,t,r)
            if choice=="read": return observable(axis)
            obs = float(SURVIVAL[t])*(-x if v[0]<0 else x)
            for (dur,d,j,s),count in literal.items():
                if dur>t: continue
                key=d,j,s
                unitary = gates[key]
                child = propagate(forward(v,key),t-dur,r-1)
                obs = obs + (count/(1<<(dur-1))) * (unitary.conj().T@child@unitary)
            return obs
        ops = (z,propagate((2,-1,-1),CAP,MAX_EXCURSIONS),
               -propagate((1,2,1),CAP,MAX_EXCURSIONS),-x)
        for op,axis in zip(ops,axes(CAP,MAX_EXCURSIONS)):
            assert np.max(abs(op-observable(axis)))<2e-12
        for contact in (0,1):
            psi = np.array([phase**(a+b+contact*int(a==b))/2 for a,b in product((-1,1),repeat=2)])
            actual = [np.vdot(psi,np.kron(a,b)@psi).real for a,b in product(ops[:2],ops[2:])]
            expected = correlations(axes(CAP,MAX_EXCURSIONS),contact)
            err = max(abs(a-float(b)) for a,b in zip(actual,expected))
            assert err<2e-12
            stats.append(err)
    print("literal terminal and timeout words",sum(literal.values()),sum(pending.values()))
    print("maximum direct source correlation error",max(stats))


def check_local_selector(e):
    """Reproduce the sign-randomized four-setting table using a setting-dependent filter."""
    signs = (1, 1, 1, -1)
    loss = [(1-s*v)/2 for s,v in zip(signs,e)]
    r = 1-sum(loss)
    masses = [v/(1-r) for v in loss]
    assert 0<r<1 and max(masses)<=F(1,2)
    ends = [F(0)]
    for mass in masses:
        ends.append(ends[-1]+mass)
    def label(point):
        return next(i for i in range(4) if point<ends[i+1])

    # A fair shared flip in the output records preserves correlations.
    strategies = {}
    for plan_bits in product((-1,1),repeat=4):
        table=[plan_bits[s//2]*plan_bits[2+s%2] for s in range(4)]
        wrong=[s for s in range(4) if table[s]!=signs[s]]
        if len(wrong)==1:
            strategies[wrong[0]]=plan_bits
    cuts=sorted(set(ends) | {(x+F(1,2))%1 for x in ends})
    rate=F(3,512)
    cells=Counter()
    for lo,hi in zip(cuts,cuts[1:]):
        mid=(lo+hi)/2
        i,j=label(mid),label((mid+F(1,2))%1)
        assert i!=j
        side=1 if i//2!=j//2 else 0
        for s in range(4):
            h=rate*(1-r if ((s>>side)&1)==((i>>side)&1) else 1+r)
            bits=strategies[i]
            for flip in (-1,1):
                cells[s,flip*bits[s//2],flip*bits[2+s%2]] += (hi-lo)*h/2
    for s in range(4):
        for a,b in product((-1,1),repeat=2):
            assert cells[s,a,b]==rate*(1+a*b*e[s])/4
    print("exact local selection threshold for randomized-sign table", r, float(r))


def main():
    old = plan((F(-1,2),F(-1,2),F(-3,4)), CAP, 1)[1]
    original = chsh(correlations((Z,X,old,scale(-1,X))))
    assert original==F(134503435,67108864)
    print("original", original)
    for ticks in (12,14,16,20,24):
        e = correlations(axes(ticks,MAX_EXCURSIONS))
        print(ticks, "S",chsh(e),float(chsh(e)), "correlations", [str(x) for x in e])
    planned = axes(CAP,MAX_EXCURSIONS)
    check_local_selector(correlations(planned))
    assert correlations(planned) == (F(28018845,67108864), F(3,4),
                F(515838363504961,1125899906842624), -F(16454677,33554432))
    assert score(24,3) == F(2382468848750913,1125899906842624)
    assert chsh(correlations(planned,False)) == F(918010077216297,1125899906842624)
    assert all(score(c,3)<=2 for c in range(2,14,2)) and score(14,3)>2
    # On a normalized input each chosen signed measurement is a contraction.
    assert all(dot(a,a)<=1 for a in planned)
    print("effective axes",planned)
    print("contact off",chsh(correlations(planned,False)))
    print("wrong relative orientation",chsh(correlations((*planned[:2],(planned[2][0],-planned[2][1],planned[2][2]),planned[3]))))
    parser=argparse.ArgumentParser(__doc__)
    parser.add_argument("--matrix",action="store_true")
    if parser.parse_args().matrix:matrix_check()


if __name__=="__main__":
    main()
