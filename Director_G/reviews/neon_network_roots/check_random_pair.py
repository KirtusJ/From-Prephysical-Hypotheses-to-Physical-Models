"""A five-launch, privately selected pair of source-local SWAP reads."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

from sympy import Matrix, eye, zeros


def pair_operators(n):
    words = list(product((0,1),repeat=n))
    indices = {v:i for i,v in enumerate(words)}
    both, left = zeros(2**n),zeros(2**n)
    for i,j in combinations(range(n),2):
        for k,word in enumerate(words):
            left[k,k] += int(word[i]==word[j])
            swapped = list(word)
            swapped[i],swapped[j] = swapped[j],swapped[i]
            both[indices[tuple(swapped)],k] += 1
    return left/comb(n,2),both/comb(n,2)


def four_launch_counterexample():
    # 1/4 fair all-u/all-v, 3/4 uniform pairing of two logical singlets.
    n = 4
    words = list(product((0,1),repeat=n))
    rho = zeros(16)
    rho[0,0] = rho[15,15] = Fraction(1,8)
    for (a,b),(c,d) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
        ket = Matrix([(w[b]-w[a])*(w[d]-w[c]) for w in words])/2
        rho += ket*ket.T/4
    left,both = pair_operators(n)
    assert rho.trace()==1
    assert (rho*left).trace()==Fraction(1,2) and (rho*both).trace()==Fraction(1,4)
    return rho


def main():
    four_launch_counterexample()
    left,both = pair_operators(5)
    witness = 3*both - 4*left + eye(32)
    spectrum = witness.eigenvals()
    assert min(spectrum)==0 and sum(spectrum.values())==32
    print('Four launches reproduce all product-reference SWAP bins.')
    print('Five launches: exact spectrum of 3G-4L+I:',spectrum)
    print('Product-reference value:',3*Fraction(1,4)-4*Fraction(1,2)+1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    main()
