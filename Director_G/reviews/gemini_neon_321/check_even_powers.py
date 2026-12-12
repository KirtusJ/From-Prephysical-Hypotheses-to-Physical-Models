"""Exact fifth-tick exclusion from physical endpoint paths for p = 4, 6, 8."""

from collections import Counter, defaultdict

import sympy as sp


phase_cosine, k = sp.symbols("c k")


def endpoint_polynomials(ticks):
    # A path with j off-diagonal entries has unnormalized amplitude u^(n-j) z^j.
    paths = Counter({(0, 0, 0): 1})
    for _ in range(ticks):
        next_paths = Counter()
        for (site, rail, switches), count in paths.items():
            for outgoing in (0, 1):
                endpoint = (site + 1 - 2 * outgoing, outgoing, switches + (rail != outgoing))
                next_paths[endpoint] += count
        paths = next_paths

    cells = defaultdict(dict)
    for (site, rail, switches), count in paths.items():
        cells[site, rail][switches] = count
    results = []
    for counts in cells.values():
        squared_modulus = 0
        for i, left in counts.items():
            for j, right in counts.items():
                if (i - j) % 2:
                    raise ValueError("Paths in the same cell must share the parity of the switch count")
                cosine = sp.chebyshevt(abs(i - j) // 2, phase_cosine)
                squared_modulus += left * right * k ** (ticks - (i + j) // 2) * cosine
        results.append(sp.Poly(squared_modulus, phase_cosine, k, domain=sp.ZZ))
    return results


def defect(ticks, half_power):
    cells = endpoint_polynomials(ticks)
    polynomial = sum((cell ** half_power for cell in cells), sp.Poly(0, phase_cosine, k))
    polynomial -= sp.Poly((1 + k ** half_power) ** ticks, phase_cosine, k)
    common_monomial, primitive = polynomial.terms_gcd()
    if common_monomial[0] != 0:
        raise ValueError("Only a nonzero power of positive k may be cancelled")
    return primitive.primitive()[1].as_expr()


def eliminate(half_power):
    three, four, five = (defect(ticks, half_power) for ticks in (3, 4, 5))
    resultants = [
        sp.Poly(sp.resultant(three, other, phase_cosine), k, domain=sp.ZZ).primitive()[1]
        for other in (four, five)
    ]
    return tuple(p.degree() for p in resultants), sp.factor(sp.gcd(*resultants).monic().as_expr())


if __name__ == "__main__":
    expected = {2: ((10, 16), k**2), 3: ((28, 43), k**5 * (k + 1)**2), 4: ((54, 82), k**10)}
    for m, certificate in expected.items():
        result = eliminate(m)
        if result != certificate:
            raise ArithmeticError((2 * m, result, certificate))
        print(f"p={2*m}  resultant degrees={result[0]}  gcd={result[1]}")
