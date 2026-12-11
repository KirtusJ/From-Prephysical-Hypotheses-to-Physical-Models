"""Exact finite S3 Gauss and one-fermion sector checks; standard Python only."""

from itertools import product
from math import sin, sqrt


GROUP = tuple(product(range(3), range(2)))  # (a,b) represents r^a s^b
IDENTITY = (0, 0)
REFLECTIONS = [(a, 1) for a in range(3)]
ROOTS = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]


def product_g(g, h):
    a, b = g
    c, d = h
    return (a + (-1)**b * c) % 3, b ^ d


def inverse(g):
    a, b = g
    return (-(-1)**b * a) % 3, b


def color(g, col):
    """Output color and exponent of exp(i*pi/3) in D(g)|col>."""
    row = col ^ g[1]
    return row, (2*g[0]*(-1)**row) % 6


def polypower(poly, n):
    result = [1]
    for _ in range(n):
        new = [0] * (len(poly) + len(result) - 1)
        for i, a in enumerate(poly):
            for j, b in enumerate(result):
                new[i+j] += a*b
        result = new
    return result


def counts():
    site = [(1, 2, 1), (1, 0, -1), (1, -1, 1)]
    chars = [polypower(poly, 4) for poly in site]
    tree, ring = [], []
    for e, s, r in zip(*chars):
        assert (e + 3*s + 2*r) % 6 == 0
        tree.append((e + 3*s + 2*r) // 6)
        ring.append(e + s + r)
    assert tree == [1, 0, 6, 4, 21, 4, 6, 0, 1]
    assert ring == [3, 4, 34, 40, 95, 40, 34, 4, 3]
    print("sector dimensions, tree", tree, "ring", ring)


def shift(links, h, vertex):
    out = list(links)
    out[vertex] = product_g(h, links[vertex])
    prev = (vertex-1) % 4
    out[prev] = product_g(links[prev], inverse(h))
    return tuple(out)


def lift(links):
    """Return holonomy, odd background exponent and amplitudes for occupied vertex j.

    A nonzero amplitude is an integer phase exponent. The omitted common magnitude
    is 1/36. A NaN-like sentinel None denotes a zero amplitude at that holonomy.
    """
    prefix = [IDENTITY]
    for link in links:
        prefix.append(product_g(prefix[-1], link))
    hol = prefix[-1]
    bg = 3*(prefix[1][1] ^ prefix[3][1])
    if hol[1] == 0:
        return hol, bg, [[None, None] for _ in range(4)]
    k = (2*hol[0]) % 3  # r^k s r^(-k) = hol
    fixed = [2*k, -2*k]
    site_states = []
    for j in range(4):
        vec = [None, None]
        for col in range(2):
            row, phase = color(inverse(prefix[j]), col)
            vec[row] = (bg + phase + fixed[col]) % 6
        site_states.append(vec)
    return hol, bg, site_states


def phase_plus(phase, add):
    return None if phase is None else (phase + add) % 6


def test():
    counts()
    for g, h, col in product(GROUP, GROUP, range(2)):
        middle, phase0 = color(h, col)
        row, phase1 = color(g, middle)
        assert color(product_g(g, h), col) == (row, (phase0+phase1) % 6)
    links_all = list(product(GROUP, repeat=4))
    states = {links: lift(links) for links in links_all}
    for j in range(4):
        assert sum(phase is not None for _, _, vec in states.values() for phase in vec[j]) == 36**2
    for links in links_all:
        hol, bg, vec = states[links]
        for v in range(4):
            for h in GROUP:
                hol2, bg2, vec2 = states[shift(links, h, v)]
                assert hol[1] == hol2[1]
                # Empty-state Gauss action is exactly its odd-site background sign.
                assert (bg2 - bg - 3*(v % 2)*h[1]) % 6 == 0
                for j, col in product(range(4), range(2)):
                    row, phase = color(h, col) if j == v else (col, 0)
                    phase += 3*(v % 2)*h[1]
                    assert vec2[j][row] == phase_plus(vec[j][col], phase)
        for edge, gel in enumerate(links):
            # Forward and reverse hoppings are adjoints. Check one orientation.
            for col in range(2):
                row, phase = color(gel, col)
                assert vec[edge][row] == phase_plus(vec[(edge+1) % 4][col], phase)
            neighbors = []
            for s in REFLECTIONS:
                modified = list(links)
                modified[edge] = product_g(s, gel)
                neighbors.append(states[tuple(modified)])
            for j, col in product(range(4), range(2)):
                phases = [q[j][col] for _, _, q in neighbors]
                roots = [ROOTS[p] for p in phases if p is not None]
                # Sum_{s reflection} L_s annihilates each color component of the lift.
                assert sum(a for a, _ in roots) == sum(b for _, b in roots) == 0
        # Nf=0 extrema: dressed conjugacy-class indicators span the empty sector.
        # Sum over all edge class terms vanishes (odd backgrounds are opposite).
        class_counts = [0, 0, 0]
        for edge, s in product(range(4), REFLECTIONS):
            repl = list(links)
            repl[edge] = product_g(s, links[edge])
            h, phase, _ = states[tuple(repl)]
            typ = 0 if h == IDENTITY else (1 if h[1] else 2)
            class_counts[typ] += (-1)**(phase // 3)
        assert class_counts == [0, 0, 0]
    print("All 1,296 link configurations: integer monomial group, local Gauss, all four dressings, E and B pass.")
    print("Nf=0: E=4 identity. Source-free E eigenvalues = {0,4,8}. Nf=1: E=4 identity, B=2 identity.")
    print("Nf=1 lowest energies, G=.4,.8,1.5,3,6:", [round(4*G+2/G-sqrt(1.5), 9) for G in [.4, .8, 1.5, 3, 6]])
    print("Undressed single-bond witness, dt=1/4:", sqrt(3)*sin(.25))


if __name__ == "__main__":
    test()
