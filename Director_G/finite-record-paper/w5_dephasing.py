"""Five-step density-matrix check with position or position-and-rail dephasing."""
from collections import defaultdict
from cmath import exp
from itertools import product
from math import cos, pi, sqrt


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


if __name__ == '__main__':
    audit()
