"""Coherent two-arm calculation on the reduced sector of the signed walk."""

from cmath import exp
from collections import defaultdict
from math import cos, pi, sin, sqrt


def walk(state, field, ticks):
    for _ in range(ticks):
        new = defaultdict(complex)
        for (x, rail), amp in state.items():
            half = amp * exp(-1j * field * x) / sqrt(2)
            new[x+1, 0] += half
            new[x-1, 1] += (-1 if rail else 1) * half
        state = new
    return state


def kick(state, q):
    return {(x, rail): v * exp(1j*q*x) for (x, rail), v in state.items()}


def fringe(source, field, n, q):
    def segment(state):
        return walk(state, field, n)
    arm_a = segment(kick(segment(kick(source, q)), -q))
    arm_b = kick(segment(kick(segment(source), q)), -q)
    return sum(amp.conjugate() * arm_a[key] for key, amp in arm_b.items())


def mean(state):
    return sum(x * abs(value)**2 for (x, _), value in state.items())


def verify():
    source = {(0, 0): 1/sqrt(2), (2, 0): 1j/sqrt(2)}
    for order in (16, 64, 256, 1024):
        q = 2*pi/order
        for field in (q, -q):
            first = walk(source, field, 1)
            second = walk(first, field, 1)
            distance = mean(second) - 2*mean(first) + mean(source)
            slope = (fringe(source, field, 1, q)
                     - fringe(source, field, 1, -q)).imag / (2*q)
            if abs(distance - sin(2*field)/2) > 2e-14:
                raise ValueError("unexpected finite-flight displacement")
            if abs(slope-distance) > 8**3*q*q/6:
                raise ValueError("central recoil bound")
            exact = (cos(q)**2 + 0.5j * (
                sin(q)*cos(q)*sin(2*field) - sin(q)**2*cos(2*field)))
            if abs(fringe(source, field, 1, q)-exact) > 1e-14:
                raise ValueError("finite witness")
            print(order, round(field, 6), round(distance, 10), round(slope, 10))

    order = 32
    field = 2*pi/order
    for n in (1, 3, 7):
        samples = [fringe(source, field, n, 2*pi*j/order) for j in range(order)]
        inferred = 0j
        for frequency in range(-2*n, 2*n+1, 2):
            coefficient = sum(value * exp(-2j*pi*j*frequency/order)
                              for j, value in enumerate(samples))/order
            inferred += frequency * coefficient
        first = walk(source, field, n)
        displacement = mean(walk(first, field, n))-2*mean(first)+mean(source)
        if abs(inferred-displacement) > 2e-13:
            raise ValueError(("Fourier slope", n, inferred, displacement))
        print("ticks", n, "inferred displacement", inferred.real)


if __name__ == "__main__":
    verify()
