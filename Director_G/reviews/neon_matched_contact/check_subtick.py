"""Calibrated subperiod Ramsey read on a dressed doublet in the open Z3 chain."""
from math import pi
import numpy as np
from check_chain import Sector


def pulse(state, pairs, angle):
    left, right = pairs
    a, b = state[left].copy(), state[right].copy()
    c, s = np.cos(angle), 1j * np.sin(angle)
    state[left], state[right] = c * a + s * b, c * b + s * a


def motion(sector, state, angle, inverse=False):
    bonds = [*sector.bonds[::2], *sector.bonds[1::2]]
    for bond in (reversed(bonds) if inverse else bonds):
        pulse(state, bond, -angle if inverse else angle)


def diagonal(sector, state, mass, electric, fraction):
    state *= np.exp(-1j * fraction * (mass * sector.mass + electric * sector.energy))


def run(tube, mass, electric, fraction):
    sector = Sector(endpoints=(2, 7) if tube else None)
    start = sector.ind[sector.sea]
    crossed = sector.ind[sector.sea ^ (3 << 3)]   # The odd-site particle goes from site 3 to 4.
    assert sector.mass[crossed] - sector.mass[start] == 2
    electric_change = sector.energy[crossed] - sector.energy[start]
    assert electric_change == (-1 if tube else 1)
    difference = sector.fields[crossed] - sector.fields[start]
    assert np.array_equal(difference, -np.eye(9, dtype=int)[3])
    assert np.array_equal(sector.occ[crossed] - sector.occ[start],
                          np.eye(10, dtype=int)[4] - np.eye(10, dtype=int)[3])
    # Gauss syndrome and particle number are identical in both alternatives.
    charges = sector.occ - np.arange(10) % 2
    if tube:
        charges[:, 2] += 1
        charges[:, 7] -= 1
    divergences = np.diff(np.pad(sector.fields, ((0, 0), (1, 1))), axis=1)
    assert np.all((divergences - charges) % 3 == 0)

    tau = pi / 12
    prepared = sector.vacuum()
    pulse(prepared, sector.bonds[3], pi / 4)
    assert np.allclose(abs(prepared[[start, crossed]])**2, [.5, .5])
    # Specify a physical cut. Prefix K(f*tau) D(f); the suffix below completes K(tau) D(1).
    cut = prepared.copy()
    diagonal(sector, cut, mass, electric, fraction)
    motion(sector, cut, fraction * tau)
    demixed = cut.copy()
    motion(sector, demixed, fraction * tau, inverse=True)
    # Enforce completion of the very same full tick as the uncut brickwork.
    completed = demixed.copy()
    diagonal(sector, completed, mass, electric, 1 - fraction)
    motion(sector, completed, tau)
    expected = sector.gate(prepared.copy(), tau, mass, electric)
    assert np.allclose(completed, expected, atol=2e-14, rtol=0)
    # The analysis undoes exactly the same common motion K(f*tau) for either lift.
    pulse(demixed, sector.bonds[3], -pi / 4)
    return_probability = abs(demixed[start])**2
    detuning = 2 * mass + electric_change * electric
    assert np.isclose(return_probability, np.cos(fraction * detuning / 2)**2, atol=2e-14)
    return expected, return_probability


def main():
    for tube in (True, False):
        results = []
        for sign in (1, -1):
            end, mid = run(tube, pi / 2, sign * pi, .5)
            _, final = run(tube, pi / 2, sign * pi, 1.)
            results.append((end, mid, final))
        assert np.allclose(results[0][0], results[1][0], rtol=0, atol=2e-14)
        assert np.allclose([r[1:] for r in results], [[int(tube), 1], [int(not tube), 1]])
        print(f"Tube={tube}: half-cut return for electric +pi, -pi = "
              f"{results[0][1]:.8f}, {results[1][1]:.8f}; full-cut return = 1, 1.")

    # Another lift, away from electric +/-pi: M=N-2*N_odd, so exp(-i*pi*M)=(-1)^N.
    for n in (2, 5, 8):
        sector = Sector(n)
        assert np.all((sector.mass - n) % 2 == 0)
    ordinary, p0 = run(True, pi / 6, pi / 3, .5)
    shifted, p1 = run(True, 7 * pi / 6, pi / 3, .5)
    assert np.allclose(shifted, -ordinary, rtol=0, atol=2e-14)  # N=5
    assert np.allclose([p0, p1], [1, 0], rtol=0, atol=2e-14)
    print("At electric pi/3, a mass lift by pi changes the full state only by (-1)^N; "
          "calibrated half-cut returns 1 and 0.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
