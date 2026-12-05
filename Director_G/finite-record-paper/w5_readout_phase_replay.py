"""Direct state and classical probability recursion for the common five-step test."""
from cmath import exp
from collections import defaultdict
from math import comb, cos, pi, sin, sqrt

def readout(rule, phi):
    # The pair at each vertex stores coherent amplitude and classical mass.
    state = {(0, 1, 0): (1, 1)}
    for tick in range(1, 6):
        nxt = {}
        for (site, rail, tag), (amp, prob) in state.items():
            phase = exp(-1j*phi) if site == 1 else 1
            for move in (-1, 1):
                x = site + move
                if rule == 'site parity':
                    h = tag ^ (1 << (site+4))
                else:
                    h = tag
                    if tick == 2 and x == 0:
                        h ^= 1 if move == -1 else 3
                    if tick == 3 and move == -1 and x != -1:
                        h ^= 2
                key = x, move, h
                a, p = nxt.get(key, (0, 0))
                coin = rail if move == -1 else 1
                nxt[key] = a + phase*coin*amp/sqrt(2), p + prob/2
        state = nxt
    observed = defaultdict(float)
    joint_tv = 0
    for (site, rail, h), (amp, prob) in state.items():
        observed[site] += abs(amp)**2
        joint_tv += abs(abs(amp)**2-prob)/2
    assert len(state) == 28 and abs(sum(observed.values())-1)<1e-13
    return observed, joint_tv


if __name__ == '__main__':
    worst = 0
    for j in range(257):
        phi = 2*pi*j/256
        for rule in ('W5','site parity'):
            observed, joint_tv = readout(rule,phi)
            change = 0 if rule == 'W5' else sin(phi)**2/8
            resolved = abs(cos(phi))/8 if rule == 'W5' else (1+abs(cos(2*phi)))/16
            errors = [abs(joint_tv-resolved)]
            for k in range(6):
                x = 2*k-5
                correction = {-1:change, 1:-change}.get(x,0)
                errors.append(abs(observed[x] - (comb(5,k)/32 + correction)))
            worst = max(worst,*errors)
    assert worst < 1e-13
    print(f'257 phases, both records, six positions and joint TV: max error {worst:.3g}')
