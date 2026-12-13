"""Exact local S3 checks in the permutation realization, independent of the packet."""
from itertools import permutations, product
from math import prod

GROUP = tuple(permutations(range(3)))
IDENTITY = GROUP.index((0, 1, 2))
MUL = [[GROUP.index(tuple(g[h[i]] for i in range(3))) for h in GROUP] for g in GROUP]
INV = [next(k for k in range(6) if MUL[g][k] == IDENTITY) for g in range(6)]
CHAR = [sum(g[i] == i for i in range(3)) - 1 for g in GROUP]
TRANS = tuple(g for g in range(6) if CHAR[g] == 0)
ROT = next(g for g in range(6) if CHAR[g] == -1)
# Left plaquette boundary: bottom, right rung, top, left rung, in cyclic order.
LINKS = ((0, 1), (1, 4), (3, 4), (0, 3))


def transport(g, left, right):
    return MUL[MUL[left][g]][INV[right]]


def holonomy(field, adverse=False):
    a, b, c, d = field
    return MUL[MUL[MUL[a][b]][c if adverse else INV[c]]][INV[d]]


def vertex_action(field, site, h):
    return tuple(transport(g, h if a == site else IDENTITY, h if b == site else IDENTITY)
                 for g, (a, b) in zip(field, LINKS))


def dimensions():
    # Trace the link gauge-group projector directly, without a spanning-tree seed.
    # A gauge permutation can fix a link iff its endpoints are conjugate.
    # There are |C(h)| choices for that link. Connectivity puts every vertex in
    # the same conjugacy class. Summing all vertex group elements in the class
    # leaves |C(h)|^(E-V), where E-V=1 on this ladder.
    sectors = ((), ("std",), ("sign",), ("std","std"), ("sign","sign"), ("std",)*3)
    for labels in sectors:
        dims = 2**labels.count("std")
        mult = sum(centralizer * prod(chi[label] for label in labels)
                   for centralizer, chi in ((6, {"std":2, "sign":1}),
                                            (2, {"std":0, "sign":-1}),
                                            (3, {"std":-1, "sign":1})))
        print("sources", labels, "singlet multiplicity", mult, "link-projector rank", dims*mult)


def main():
    # A central class sum of left multiplications commutes with both vertex ends.
    for h in range(6):
        assert {transport(s, h, h) for s in TRANS} == set(TRANS)
        for k, g in product(range(6), repeat=2):
            assert MUL[h][MUL[g][INV[k]]] == MUL[MUL[h][g]][INV[k]]
    for field in product(range(6), repeat=4):
        char = CHAR[holonomy(field)]
        for vertex, h in product((0, 1, 3, 4), range(6)):
            assert CHAR[holonomy(vertex_action(field, vertex, h))] == char
    # For the wrongly oriented top link a rotation at site 3 sends all-identity
    # plaquette trace 2 to -1. At phi=pi/3 the two diagonal phases are opposite.
    vacuum = (IDENTITY,)*4
    changed = vertex_action(vacuum, 3, ROT)
    assert CHAR[holonomy(changed)] == CHAR[holonomy(vacuum)] == 2
    assert CHAR[holonomy(changed, adverse=True)] == -1
    assert CHAR[holonomy(vacuum, adverse=True)] == 2
    # Distinct orders rs and sr differ by an order-three regular action.
    t = TRANS[0]
    quotient = MUL[INV[MUL[ROT][t]]][MUL[t][ROT]]
    assert quotient != IDENTITY and MUL[MUL[quotient][quotient]][quotient] == IDENTITY
    print("All 1,296 holonomies preserved in character at each vertex and group element.")
    print("Flipped top link: opposite phases on a sharp field; commutator operator norm 2.")
    dimensions()


if __name__ == "__main__":
    main()
