"""Finite Fourier-grid controls for compressed reads in the shear comparison."""

from cmath import exp
from itertools import product
from math import pi, sqrt


MODES = tuple(range(-4, 5))


def cone(mu_squared, radius_squared):
    return tuple(k for k in MODES if k*k + mu_squared > radius_squared)


def read(state, modes, mu_squared, radius_squared, lapse, cell, hit):
    count = len(MODES)
    v = {k: exp(-2j*pi*k*cell/count)/sqrt(count) for k in modes}
    evolved = {k: state[k]*exp(-1j*lapse*sqrt(k*k+mu_squared-radius_squared))
               for k in modes}
    c = sqrt(len(modes)/count)
    dot = sum(v[k].conjugate()*evolved[k] for k in modes)
    if hit:
        return {k: v[k]*dot/c for k in modes}
    scale = 1 + sqrt(max(0, 1-c*c))
    return {k: evolved[k]-v[k]*dot/scale for k in modes}


def transcripts(mu_squared, shear_offset):
    results = {}
    for outcomes in product((False, True), repeat=3):
        total = 0
        for radial_label in (1.25, 6.25):
            r2 = radial_label + shear_offset
            modes = cone(mu_squared, r2)
            # Use common incident data; projection makes a mismatched cone visible.
            state = {k: (1+1j*k)/(1+abs(k)) if k in cone(0, radial_label)
                     else 0j for k in modes}
            norm = sqrt(2*sum(abs(z)**2 for z in state.values()))
            state = {k: z/norm for k, z in state.items()}
            for i, hit in enumerate(outcomes):
                state = read(state, modes, mu_squared, r2, (1, .4, .7)[i],
                             (2, 4, 1)[i], hit)
            total += sum(abs(z)**2 for z in state.values())
        results[outcomes] = total
    if abs(sum(results.values())-1) > 1e-12:
        raise ValueError("incomplete branch census")
    return results


if __name__ == "__main__":
    flat = transcripts(0, 0)
    embedded = transcripts(4, 4)
    unchanged = transcripts(4, 0)
    matched = max(abs(flat[row]-embedded[row]) for row in flat)
    mismatched = max(abs(flat[row]-unchanged[row]) for row in flat)
    if matched > 1e-13 or mismatched < .001:
        raise ValueError((matched, mismatched))
    print("eight joint histories, max discrepancies", matched, mismatched)
