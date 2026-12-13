"""Electric Hadamard walk with integer path amplitudes in a root-of-unity ring."""
from collections import defaultdict
from fractions import Fraction

from sympy import Poly, Symbol, cyclotomic_poly


def return_gram(q, ticks):
    # Keep integer weights of powers z^a (z^q=1); defer the factor sqrt(2)^(-ticks).
    columns = []
    for initial in (0, 1):
        weights = {(0, initial, 0): 1}
        for _ in range(ticks):
            following = defaultdict(int)
            for (site, rail, phase), weight in weights.items():
                for out in (0, 1):
                    target = site + 1 - 2*out
                    following[target, out, (phase+target) % q] += (-1)**(rail*out)*weight
            weights = following
        columns.append([[weights.get((0, out, j), 0) for j in range(q)] for out in (0, 1)])
    z = Symbol('z')
    modulus = Poly(cyclotomic_poly(q, z), z)
    gram = []
    for left in columns:
        row = []
        for right in columns:
            terms = [0]*q
            for out in (0, 1):
                for u, a in enumerate(left[out]):
                    for v, b in enumerate(right[out]):
                        terms[(v-u) % q] += a*b
            folded = Poly.from_list(list(reversed(terms)), z).rem(modulus)
            assert folded.degree() <= 0
            row.append(Fraction(int(folded.nth(0)), 2**ticks))
        gram.append(row)
    assert gram[0][1] == gram[1][0] == 0 and gram[0][0] == gram[1][1]
    return gram[0][0]


def endpoint_graph(ticks, split_arrival):
    vertices = {(0, 0)}
    edges = []
    for t in range(ticks):
        for x in range(-t, t+1, 2):
            for d in (-1, 1):
                target = (t+1, x+d, d) if t+1 == ticks and split_arrival else (t+1, x+d)
                vertices.add(target)
                edges.append(((t, x), target))
    return len(edges), len(vertices), len(edges)-len(vertices)+1


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    assert endpoint_graph(11, True) == (132, 88, 45)
    assert endpoint_graph(11, False) == (132, 78, 55)
    for q in (2, 3, 4, 5, 6, 8, 12):
        ticks = q if q % 2 == 0 else 2*q
        probability = return_gram(q, ticks)
        if q % 2 == 0:
            a = Fraction(1, 2**(q//2))
            assert probability == 1-2*a+2*a*a
        print(f'q={q}, ticks={ticks}, position-return probability={probability}')
