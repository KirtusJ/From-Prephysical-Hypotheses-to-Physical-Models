"""Exact rational bounds for the one-cell feedback control. Standard library only."""

from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def continuum():
    # Classical Archimedean bounds; rational upper bound on sqrt(5).
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    root_hi = F(223606798, 100000000)
    require(root_hi**2 > 5, "radical bound")
    width, steps = F(1, 64), 201
    delta = 3*width/pi_lo
    eta = delta**2/(1-delta)
    kernel = 27*steps*width**3/(6*pi_lo)
    small = (1-2*width/pi_hi)**steps + 36*(width/pi_lo)**2 + kernel
    large = (1-root_hi*width/(2*pi_lo))**steps * F(253, 256) - kernel
    gap = large-small
    keep = F(99, 100)**steps
    require(eta**steps < F(1, 10**732), "deterministic ceiling")
    require(keep*gap - (1-keep)*eta > F(243, 10000), "zero-lapse gap")

    # Tail-norm estimate from the finite aperture contract. Validate conservative
    # endpoint coefficient 53 using sqrt(pi)>1.77 and 1/sqrt(1-delta)<1.008.
    require(F(177, 100)**2 < pi_lo and F(1008, 1000)**2*(1-delta) > 1,
            "endpoint radical bounds")
    coefficient = 2*(8*F(1008, 1000) + F(306, 8))/F(177, 100)
    require(coefficient < 53, "endpoint coefficient")
    tail = F(53, 10**7) + F(306, 10**14)
    z = F(11, 10**6)
    require(F(1, 10**6)**2 + 4*tail**2 < z**2, "one-lapse norm error")
    root_eta_hi = F(1504, 100000)
    require(eta < root_eta_hi**2, "one-kick amplitude")
    residual = (root_eta_hi+steps*z)**2
    noisy_gap = keep*(gap-4*steps*z) - (1-keep)*residual
    require(residual < F(3, 10000) and noisy_gap > F(23, 1000),
            "positive-lapse gap")
    # A one-cell return is automatic for a normalized sharp cell when there
    # is no shift and no deleted band. Dropping disjointness breaks the ceiling.
    require(1 > eta, "zero-translation adverse control")
    print("Certified zero-lapse gap > 0.0243 and positive-lapse gap > 0.023")
    print("Deterministic zero-lapse 202-read survival < 10^-732")


def finite_ring():
    # Remove only the constant mode of a 64-site ring. Prepare the physical
    # projection of a vector constant on a four-site cell. Such a vector lies
    # in the range of the square-root hit update. Translation preserves norm.
    size, width = 64, 4
    projected = [F(i < width) - F(width, size) for i in range(size)]
    norm = sum(x*x for x in projected)
    for shift in (0, 1, width, size-width, size):
        measured = sum(projected[(i-shift) % size]**2 for i in range(width))/norm
        delta = F(width, size)
        ceiling = delta**2/(1-delta)
        if shift in (width, size-width):
            require(measured == ceiling, "disjoint cells should saturate the bound")
        else:
            require(measured > ceiling, "overlap or a full turn violates disjointness")
    print("Five exact ring controls passed, including saturation at +/- one cell")


if __name__ == "__main__":
    continuum()
    finite_ring()
