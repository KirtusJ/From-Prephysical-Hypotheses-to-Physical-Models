"""Check clock propagation defects and twisted four-edge spectra."""

from cmath import exp
from math import cos, isclose, pi, sin, sqrt


def gate(i, vector):
    a, b = vector
    if i % 2:
        return b, -a
    return (a+b)/sqrt(2), (a-b)/sqrt(2)


def history(labels, twist):
    first, second = (1., 0.), (0., 1.)
    previous = first
    energy = 0.
    for i in range(1, labels):
        predicted = gate(i-1, previous)
        first, second = gate(i-1, first), gate(i-1, second)
        angle = twist*i/(labels-1)
        previous = tuple(cos(angle)*a + sin(angle)*b for a, b in zip(first, second))
        energy += sum((p-v)**2 for p, v in zip(predicted, previous))/(2*labels)
    overlap = sum(a*b for a, b in zip(first, previous))
    return energy, overlap


def circle(order):
    minima = []
    for r in range(order):
        sector = []
        for band in range(4):
            angle = (2*pi*band + 2*pi*r/order)/4
            amps = [exp(1j*j*angle)/2 for j in range(4)]
            energy = sum(abs(amps[j+1]-amps[j])**2 for j in range(3))/2
            energy += abs(exp(2j*pi*r/order)*amps[0]-amps[3])**2/2
            if not isclose(energy, 1-cos(angle), abs_tol=1e-14):
                raise ValueError((order, r, band))
            sector.append(energy)
        minima.append(min(sector))
    winners = [r for r in range(1, order)
               if abs(minima[r]-min(minima[1:])) < 1e-14]
    if winners != [1, order-1]:
        raise ValueError((order, winners))
    return min(minima[1:]), min(minima[2:-1])-min(minima[1:])


if __name__ == "__main__":
    for labels in (4, 16, 64, 256):
        energy, overlap = history(labels, pi/2)
        expected = (labels-1)/labels*(1-cos(pi/(2*(labels-1))))
        if (abs(energy-expected) > 1e-14 or abs(overlap) > 1e-14
                or history(labels, 0)[0] > 1e-14):
            raise ValueError((labels, energy, overlap))
        print("clock labels", labels, "terminal fidelity", overlap**2,
              "scaled violation", labels**2*energy)
    for order in (5, 6, 16, 63, 64):
        print("sheet order", order, "least nonconstant energy and gap", *circle(order))
