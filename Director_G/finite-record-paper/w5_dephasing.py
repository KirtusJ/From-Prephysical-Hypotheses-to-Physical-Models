"""Five-step density-matrix check with position or position-and-rail dephasing."""
from collections import defaultdict
from cmath import exp
from itertools import product
from math import acos, cos, pi, sqrt


def evolve(theta, rates, resolve_rail):
    initial = (0, 1, 0)
    rho = {(initial, initial): 1.0}
    for tick, rate in enumerate(rates, 1):
        def transition(state, step):
            site, rail, tag = state
            end = site + step
            if step == -1 and (tick <= 2 or (tick == 3 and end != -1)):
                tag ^= 1 << (tick - 1)
            amplitude = (-1 if rail == step == -1 else 1)/sqrt(2)
            if site == 1:
                amplitude *= exp(-1j*theta)
            return (end, step, tag), amplitude

        following = defaultdict(complex)
        for (left, right), value in rho.items():
            for a, b in product((-1,1), repeat=2):
                u, amp = transition(left, a)
                v, other = transition(right, b)
                different = u[0] != v[0] or (resolve_rail and u[1] != v[1])
                damping = 1-rate if different else 1
                following[u,v] += value * amp * other.conjugate() * damping
        rho = following
    return {u: value.real for (u,v),value in rho.items() if u==v}


def audit():
    worst = 0
    classical = evolve(0,[1]*5,True)
    schedules = [[0]*5,[1]*5,[.19,.27,.32,.61,.95]]
    for tick in range(5):
        rates = [0]*5
        rates[tick] = 1
        schedules.append(rates)
    for theta, rates, rail in product((0,.82,pi/2,pi),schedules,(False,True)):
        law = evolve(theta,rates,rail)
        assert len(law)==28 and abs(sum(law.values())-1)<1e-12
        scale = (1-rates[2]) * ((1-rates[3]) if rail else 1)
        for (x,a,tag), mass in law.items():
            sign = 0
            if x==a and tag in (1,2):
                sign = 1 if (x==1)==(tag==1) else -1
            expected = classical[x,a,tag] + sign*scale*cos(theta)/16
            worst = max(worst,abs(mass-expected))
    assert worst < 1e-12
    print(f'64 schedules/settings/channel combinations, 28 cells each, worst error {worst:.3g}')


def check_indistinguishable_models():
    # Both dephasing schedules leave 3/8 of the original contrast.
    site_only = [0, 0, 5/8, 0, 0]
    site_and_rail = [0, 0, 1/4, 1/2, 0]
    offset = acos(3/8)
    worst = 0
    for k in range(17):
        theta = 2*pi*k/17
        a = evolve(theta, site_only, False)
        b = evolve(theta, site_and_rail, True)
        plus = evolve(theta+offset, [0]*5, False)
        minus = evolve(theta-offset, [0]*5, False)
        for cell in a:
            jitter = (plus[cell]+minus[cell])/2
            worst = max(worst, abs(a[cell]-b[cell]), abs(a[cell]-jitter))
    assert worst < 1e-12
    print(f'Three mechanisms, 17 angles, 28 cells: largest discrepancy {worst:.3g}')


if __name__ == '__main__':
    audit()
    check_indistinguishable_models()
