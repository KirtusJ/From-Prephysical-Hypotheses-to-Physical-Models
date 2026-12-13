"""Exact coordinate distributions for local echo pairs on a persistent record."""
from fractions import Fraction as F
from itertools import product

states = tuple(product(range(2), repeat=2))


def conditional_redraw(dist, p, axis):
    out = dict.fromkeys(states, F(0))
    for entry in states:
        if not dist[entry]:
            continue
        fiber = [s for s in states if s[1-axis] == entry[1-axis]]
        mass = sum(p[s] for s in fiber)
        assert mass
        for dest in fiber:
            out[dest] += dist[entry]*p[dest]/mass
    return out


def check(eta, dist):
    p = {s: (1-eta)/2 if s[0] == s[1] else eta/2 for s in states}
    assert all(not prob or p[s] for s, prob in dist.items())
    delta = sum(dist[s] for s in states if not s[1])-F(1,2)
    for t in range(1, 9):
        dist = conditional_redraw(conditional_redraw(dist, p, 0), p, 1)
        joint_tv = sum(abs(dist[s]-p[s]) for s in states)/2
        marginal = sum(dist[s] for s in states if not s[1])-F(1,2)
        assert joint_tv == abs(delta)*abs(1-2*eta)**(2*t-1)
        assert marginal == delta*(1-2*eta)**(2*t)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for eta in (F(0),F(1,100),F(1,4),F(1,2),F(3,4),F(1)):
        for i in states:
            if eta == 0 and i[0] != i[1] or eta == 1 and i[0] == i[1]:
                continue
            check(eta, {s:F(s==i) for s in states})
    print("local echo sweeps: all supported sharp inputs, six record error rates, eight sweeps")
