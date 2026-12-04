"""Finite numerical controls on the formulas in gravity.md (Python standard library)."""

import cmath
from math import exp, pi, sqrt


def midpoint(function, low, high, bins=16384):
    width = (high - low) / bins
    return width * sum(function(low + (j + 0.5) * width) for j in range(bins))


def near(label, observed, expected, tolerance):
    if abs(observed - expected) > tolerance:
        raise ValueError(f"{label}: observed {observed}, expected {expected}")
    print(f"{label}: {observed:.10f}")


def density(x, time, width):
    return 2 * width**3 / (pi * (width**2 + (x - time)**2)**2)


def main():
    width, time = 1.0, 2.0
    weight = lambda k: 4 * width**3 * k**2 * exp(-2 * width * k)
    near("momentum normalization", midpoint(weight, 0, 40), 1, 1e-9)
    # Inverse transform via the actual positive-energy dispersion, no use of
    # the closed translation law in this quadrature.
    def amplitude(x, mass):
        return midpoint(lambda k: 2 * width**1.5 * k * exp(-width*k)
                        * cmath.exp(1j * (k*x - sqrt(k*k + mass*mass)*time)),
                        0, 40) / sqrt(2*pi)
    for x in (0, time, time + width):
        near(f"Fourier density x={x}", abs(amplitude(x, 0))**2,
             density(x, time, width), 4e-7)
    cell = midpoint(lambda x: density(x, time, width), time-width, time+width)
    near("moving bin", cell, 0.5 + 1/pi, 1e-8)
    # Order zero retains unit speed. A nonzero ordering parameter slows the
    # centroid. The elementary concavity bound in the text is exact.
    def velocity(mass):
        return midpoint(lambda k: weight(k)*k/sqrt(k*k+mass*mass), 0, 40)
    near("flat ordering speed", velocity(0), 1, 1e-9)
    slow = velocity(1/width)
    if not 0 < slow <= 3/sqrt(13) < 1:
        raise ValueError(f"competing ordering speed {slow}")
    print(f"weighted ordering speed: {slow:.10f}; upper bound {3/sqrt(13):.10f}")
    if abs(abs(amplitude(time, 1))**2 - density(time, time, width)) < 0.02:
        raise ValueError("ordering change unresolved at the finite probe")
    radius = 2**-15
    finite_bin_gap = midpoint(
        lambda x: density(x,time,width) - abs(amplitude(x,1))**2,
        time-radius, time+radius, bins=8)
    if finite_bin_gap <= 1/(2**24*pi):
        raise ValueError("declared finite-bin bound failed")
    print(f"finite-bin probability gap: {finite_bin_gap:.10f}")
    # V_ref -> exp(delta) V_ref translates both the bin and its preparation.
    delta = 0.8
    translated = midpoint(lambda y: density(y+delta,time,width),
                          time-width-delta,time+width-delta)
    near("reference-volume relabel", translated, cell, 1e-12)
    fixed_bin = midpoint(lambda y: density(y+delta,time,width),time-width,time+width)
    if abs(fixed_bin - cell) <= 0.1:
        raise ValueError("unshifted bin did not expose coordinate mismatch")
    print(f"unshifted bin adverse control: {fixed_bin:.10f}")


if __name__ == "__main__":
    main()
