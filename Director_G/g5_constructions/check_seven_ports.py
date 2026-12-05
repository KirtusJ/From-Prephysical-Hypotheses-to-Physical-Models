"""Population and finite-sample arithmetic for seven terminal settings."""
from fractions import Fraction as F
from math import comb, exp


def main():
    cosine=[F(1),F(3,5)]
    for k in range(2,7):
        cosine.append(2*cosine[1]*cosine[-1]-cosine[-2])
    misses=[[(1-cosine[abs(j-i)])/2 for j in range(7)] for i in range(7)]
    off=min(misses[i][j] for i in range(7) for j in range(7) if i!=j)
    e,g,lam=F(1,4096),F(1,12),F(1,128)
    if any(misses[i][i] for i in range(7)) or not off>F(1,9)>g>e/lam+4*lam:
        raise ValueError("signal or classical boundary")
    if comb(4,2)!=6:
        raise ValueError("width")
    # Incidence certificate: every size-k subset belongs to k!(4-k)!
    # maximal chains. An antichain meets each permutation chain at most once.
    from itertools import permutations
    chains=[]
    for order in permutations(range(4)):
        chains.append([frozenset(order[:k]) for k in range(5)])
    counts={}
    for chain in chains:
        for subset in chain:
            counts[subset]=counts.get(subset,0)+1
    if min(counts.values())!=4 or len(chains)!=24:
        raise ValueError("chain certificate")
    risk=7*exp(-30000*float(e))+42*exp(-2*5000*float(F(1,9)-g)**2)
    if risk>=0.05:
        raise ValueError("union bound")
    print("least predicted cross miss",off,float(off))
    print("reporting event: 0/30000 for each diagonal; >=556/5000 for each other cell")
    print("false-exclusion upper bound using exponential bounds",risk)


if __name__=='__main__':
    main()
