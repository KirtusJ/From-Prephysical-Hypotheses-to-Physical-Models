"""Integrate both arm phases and three position reads, in units m=a=hbar=1."""

from cmath import exp
from math import cos, isclose, pi, sin


def integral(function, start, stop, panels=2048):
    step = (stop - start) / panels
    return step * sum(function(start + (i + 0.5) * step) for i in range(panels))


def compare(energy, velocity, momentum, kick, force, time):
    def arm(initial, offset, start, stop):
        return integral(lambda t: energy(initial + force*t + offset), start, stop)

    phase = (arm(momentum, 0, 0, time) + arm(momentum, kick, time, 2*time)
             - arm(momentum, kick, 0, time) - arm(momentum, 0, time, 2*time))

    def displacement(initial):
        first = integral(lambda t: velocity(initial + force*t), 0, time)
        second = integral(lambda t: velocity(initial + force*t), time, 2*time)
        return second - first

    center = displacement(momentum + kick/2)
    return phase, center


def check(actual, expected):
    if not isclose(actual, expected, rel_tol=2e-7, abs_tol=2e-7):
        raise ValueError((actual, expected))


def verify():
    for kick in (1.2, -2.1, 2*pi):
        inputs = (0.3, kick, -1.1, 0.8)
        phase, center = compare(lambda p: p*p/2, lambda p: p, *inputs)
        check(phase/kick, -1.1 * 0.8**2)
        check(phase/kick, center)
        phase, center = compare(lambda p: 1-cos(p), sin, *inputs)
        check(phase/kick, center * sin(kick/2)/(kick/2))
        print("recoil", kick, "cosine band phase/k", phase/kick, "center", center)

    # Two narrow momentum components at opposite extrema erase the ideal fringe.
    phases = [compare(lambda x: 1-cos(x), sin, p, pi, 16/pi, pi*pi/16)[0]
              for p in (pi/2, -pi/2)]
    check(phases[0], pi/2)
    check(phases[1], -pi/2)
    visibility = abs(sum(exp(1j * phase) for phase in phases)/2)
    check(visibility, 0)
    print("opposed extrema", phases, "quadrature residual", visibility)


if __name__ == "__main__":
    verify()
