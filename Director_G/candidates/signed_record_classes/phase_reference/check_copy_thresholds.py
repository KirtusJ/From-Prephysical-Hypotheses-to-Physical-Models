"""Sharp real-local thermal thresholds for 2 through 7 copies. Python 3 and SymPy."""

from functools import lru_cache
from math import comb

import sympy as sp

t = sp.symbols("t")
half = sp.Rational(1, 2)

# (number in the + sector, number in the zero sector). The rest are in -.
# A floating linear program suggested these bases. Only the rational and
# algebraic checks below establish feasibility and the valid lower bound.
support = {
    2: [(0,2),(1,0),(1,1),(2,0)],
    3: [(0,3),(1,0),(1,2),(2,0),(2,1),(3,0)],
    4: [(0,4),(1,0),(1,3),(2,0),(2,1),(2,2),(3,0),(3,1),(4,0)],
    5: [(0,5),(1,0),(1,4),(2,0),(2,1),(2,3),(3,0),(3,1),(3,2),(4,0),(4,1),(5,0)],
    6: [(0,6),(1,0),(1,5),(2,1),(2,2),(2,4),(3,0),(3,1),(3,2),(3,3),(4,0),(4,1),
        (4,2),(5,0),(5,1),(6,0)],
    7: [(0,7),(1,0),(1,6),(2,1),(2,2),(2,5),(3,0),(3,1),(3,2),(3,4),(4,0),(4,1),
        (4,2),(4,3),(5,0),(5,1),(5,2),(6,0),(6,1),(7,0)],
}


@lru_cache(None)
def coefficients(plus, zero, minus):
    """Coefficients of (1+x+y)^plus (1-y)^zero (1-x+y)^minus."""
    if plus + zero + minus == 0:
        return {(0, 0): 1}
    if plus:
        previous, d, parity = coefficients(plus-1, zero, minus), 1, 1
    elif zero:
        previous, d, parity = coefficients(plus, zero-1, minus), 0, -1
    else:
        previous, d, parity = coefficients(plus, zero, minus-1), -1, 1
    result = previous.copy()
    for (i, j), value in previous.items():
        result[i+1, j] = result.get((i+1, j), 0) + d*value
        result[i, j+1] = result.get((i, j+1), 0) + parity*value
    return result


def enclose(expr, interval):
    """Horner evaluation on a closed rational interval; no root rounding."""
    lo, hi = interval
    left = right = sp.Integer(0)
    for coefficient in sp.Poly(expr, t).all_coeffs():
        ends = (lo*left, lo*right, hi*left, hi*right)
        left, right = min(ends)+coefficient, max(ends)+coefficient
    return left, right


def certify(n):
    cells = [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]
    basis_indices = [cells.index((a,b,n-a-b)) for a,b in support[n]]
    moments = [(i,j) for j in range(0,n+1,2) for i in range(n-j+1)]
    matrix = sp.Matrix([[coefficients(*cell).get(key, 0) for cell in cells] for key in moments])
    basis = matrix[:, basis_indices]
    counts = [comb(n,i)*comb(n-i,j) for i,j in moments]
    target = sp.Matrix([count*t**(i+2*j) for (i,j),count in zip(moments, counts)])
    p_plus = sp.Matrix([sp.Rational(a,n) for a,b,c in cells])
    inverse = basis.inv()
    weights = (inverse*target).applyfunc(sp.expand)
    dual = p_plus[basis_indices,:].T*inverse
    slack = p_plus.T-dual*matrix
    assert min(slack) >= 0
    assert (basis*weights-target).applyfunc(sp.expand) == sp.zeros(len(moments),1)
    assert sp.expand(sum(weights)) == 1
    lower = sp.factor((dual*target)[0])
    assert sp.expand((p_plus[basis_indices,:].T*weights)[0]-lower) == 0

    polynomial = sp.Poly(lower-half, t)
    assert polynomial.count_roots(0,1) == 1 and polynomial.eval(1) > 0
    isolated = [(interval,mult) for interval,mult in sp.intervals(polynomial, eps=sp.Rational(1,10**13))
                if 0 < interval[0] <= interval[1] < 1]
    (bounds, multiplicity), = isolated
    assert multiplicity == 1 and all(enclose(weight,bounds)[0] > 0 for weight in weights)
    p_minus = sum(weights[j]*sp.Rational(cells[index][2],n) for j,index in enumerate(basis_indices))
    assert enclose(p_minus,bounds)[1] < half
    print(f"{n} copies: t in {bounds}, approximately {float(sum(bounds)/2):.10f}")
    print("  lower bound on mean plus population for the honest thermal input:", lower)
    print("  coefficients of normalized observable moments:", list(zip(moments,[v*c for v,c in zip(dual,counts)])))
    if n in (3,7):
        example = sp.Rational(49 if n==3 else 48,100)
        amplitude = sum(abs(weight*count) for weight,count in zip(list(dual)[1:],counts[1:]))
        margin = lower.subs(t,example)-half
        # 3 > log(20). Midpoint decision, independent blocks, one-sided Hoeffding.
        sufficient = sp.ceiling(24*amplitude**2 / margin**2)
        print(f"  sampled design at {example}: amplitude={amplitude}, margin={margin}, blocks={sufficient}")
    return bounds


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run with assertions enabled.")
    results = {n:certify(n) for n in support}
    assert all(results[n][1] < results[n-1][0] for n in range(3,8))
    assert results[3][1] < sp.Rational(49,100) < results[2][0]
    assert results[7][1] < sp.Rational(12,25) < results[6][0]
