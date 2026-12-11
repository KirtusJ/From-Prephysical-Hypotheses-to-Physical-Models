"""Finite sharp launches versus a clocked line: exact return/read controls."""
from collections import defaultdict
from fractions import Fraction as F


def step(state, phase):
    # On a five-site cycle. The clock supplies a -i output phase on its
    # first left rail; phases and amplitudes are integer real/imag pairs.
    result = defaultdict(lambda: (0,0))
    for (x,prior,tag), (real,imag) in state.items():
        for rail in (-1,1):
            sign = -1 if prior==rail==-1 else 1
            a,b = sign*real,sign*imag
            if phase and rail == -1:
                a,b = b,-a
            key = ((x+rail)%5,rail,tag)
            u,v = result[key]
            result[key] = u+a,v+b
    return dict(result)


def read(state):
    probabilities = defaultdict(int)
    for (x,rail,_),(a,b) in state.items():
        probabilities[x,rail] += a*a+b*b
    return probabilities


def compare(period, mode, last):
    unmarked = marked = {(0,1,0):(1,0)}
    first_changed = None
    for t in range(1,last+1):
        at_prep = t==1 if period is None else (t-1)%period==0
        unmarked,marked = step(unmarked,at_prep),step(marked,at_prep)
        if t==1:
            if mode=="copy":
                marked = {(x,rail,int(rail<0)):v for (x,rail,_),v in marked.items()}
            else:
                marked = {key:tuple((-1 if key[1]<0 else 1)*v for v in a)
                          for key,a in marked.items()}
        a,b = read(unmarked),read(marked)
        assert sum(a.values())==sum(b.values())==2**t
        if period is None or t<=period:
            assert a==b
        # A read of the original full vertex includes the clock q=0.
        if period and t%period==0 and a.get((0,1),0)!=b.get((0,1),0):
            if first_changed is None:
                first_changed = (t,F(a.get((0,1),0)-b.get((0,1),0),2**t))
    return first_changed


def main():
    for mode in ("copy","phase"):
        compare(None,mode,100)
        for period in (3,4,5,7):
            gap=compare(period,mode,200)
            assert gap and gap[0]>period
            print(mode,period,"first launch-return difference",gap)
    # Degenerate read: a one-site carrier with a Hadamard coin. Measuring
    # position alone always gives 1, even after a first-tick rail copy.
    # At tick two, the real integer amplitudes (R,L) from the two branches
    # individually are (1,1) and (1,-1), with common denominator 2.
    branches = ((1,1),(1,-1))
    unmarked = [F(sum(rail)**2,4) for rail in zip(*branches)]
    marked = [F(sum(a*a for a in rail),4) for rail in zip(*branches)]
    assert unmarked == [1,0] and marked == [F(1,2),F(1,2)]
    assert sum(unmarked)==sum(marked)==1


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
