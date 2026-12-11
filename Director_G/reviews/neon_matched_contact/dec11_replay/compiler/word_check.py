"""Trace the submitted SK selections, then independently evaluate physical H,T words."""
import argparse
import ast
import hashlib
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.linalg import expm

MEMBER = "replay_fixed_alphabet_mu8_schwinger.py"
DIGEST = "b9757efbf2c4a40fb6e90865815d7164cbb512a27ddcfbc49d2567cafc3609e1"
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
T = np.diag([1.0, np.exp(1j * np.pi / 4)])
IDENTITY = np.eye(2, dtype=complex)


def read_selection_routines(bundle):
    with ZipFile(bundle) as archive:
        data = archive.read(MEMBER)
    assert hashlib.sha256(data).hexdigest() == DIGEST
    module = ast.parse(data)
    names = {"gc_decompose", "build_base_net"}
    module.body = [node for node in module.body
                   if isinstance(node, ast.FunctionDef) and node.name in names]
    env = {"np": np, "H_su2": -1j * H,
           "T_su2": np.diag(np.exp(1j * np.array([-1, 1]) * np.pi / 8))}
    exec(compile(module, MEMBER, "exec"), env)
    return env["gc_decompose"], env["build_base_net"]()


def base_words():
    # In each tuple the T powers are separated by one H.
    yield from ((a,) for a in range(8))
    yield from ((a, b, c) for a in range(8) for b in range(1, 8) for c in range(8))
    yield from ((a, b, c, d, e) for a in range(0, 8, 2) for b in range(1, 8)
                for c in range(1, 8) for d in range(1, 8) for e in (0, 1, 3, 5))


def build_raw_word(powers):
    word = np.linalg.matrix_power(T, powers[0])
    for power in powers[1:]:
        word = word @ H @ np.linalg.matrix_power(T, power)
    return word


def comm(a, b):
    return a @ b @ a.conj().T @ b.conj().T


def make_compiler(bundle):
    split, (net, vectors, counts) = read_selection_routines(bundle)
    powers = list(base_words())
    assert len(net) == len(powers)
    raw = np.array([build_raw_word(x) for x in powers])
    phase_units = np.array([(4*(len(x)-1) + sum(x)) % 16 for x in powers])
    assert np.max(abs(raw - np.exp(1j*np.pi*phase_units/8)[:, None, None]*net)) < 1e-13

    def compile_word(target, depth):
        if depth == 0:
            a, b = target[0]
            q = np.array([a.real, a.imag, b.real, b.imag])
            idx = int(np.argmax(abs(vectors @ q)))
            return net[idx], raw[idx], counts[idx], phase_units[idx]
        previous, raw_previous, nh, units = compile_word(target, depth - 1)
        v, w = split(target @ previous.conj().T)
        v, rv, hv, _ = compile_word(v, depth - 1)
        w, rw, hw, _ = compile_word(w, depth - 1)
        return comm(v, w) @ previous, comm(rv, rw) @ raw_previous, nh+2*(hv+hw), units

    return compile_word


def chain_model():
    # Half-filled states reachable from the vacuum, with links reconstructed by Gauss's law.
    from itertools import combinations
    states = [tuple(int(x in occupied) for x in range(10)) for occupied in combinations(range(10), 5)]
    index = {state: j for j, state in enumerate(states)}
    masses, electric, density = [], [], []
    swaps = [[] for _ in range(9)]
    for j, state in enumerate(states):
        charge = np.array(state) - np.arange(10) % 2
        flux = np.cumsum(charge)[:-1] % 3
        masses.append(np.dot(state, (-1)**np.arange(10)))
        electric.append(np.count_nonzero(flux))
        density.append(sum(abs(charge))/10)
        for x in range(9):
            if state[x:x+2] == (1, 0):
                flipped = state[:x] + (0, 1) + state[x+2:]
                swaps[x].append((j, index[flipped]))
    masses, electric, density = map(np.array, (masses, electric, density))
    hamiltonian = np.diag(0.5*masses + electric)
    for pairs in swaps:
        for j, k in pairs:
            hamiltonian[j,k] = hamiltonian[k,j] = -1.
    vacuum = np.zeros(len(states),complex)
    vacuum[index[tuple(np.arange(10) % 2)]] = 1
    reference = np.dot(density, abs(expm(-2j*hamiltonian) @ vacuum)**2)
    indices = [np.array(pairs).T for pairs in swaps]

    def evolve(bond, am, ae, dt):
        psi = vacuum.copy()
        diagonal = np.exp(1j*(am*masses + ae*electric))
        for _ in range(round(2/dt)):
            psi *= diagonal
            for x in (0, 2, 4, 6, 8, 1, 3, 5, 7):
                j, k = indices[x]
                psi[j], psi[k] = bond @ np.array([psi[j], psi[k]])
        assert abs(np.linalg.norm(psi) - 1) < 1e-8
        return np.dot(density, abs(psi)**2)

    def evolve_with_scratch(bond, mass, field, dt):
        # One neutral scratch, initialized to |0>, carried coherently through all ticks.
        # The diagonal controls for each family commute, so their signed counts suffice.
        # Electric first, staggered mass second. Measure density after tracing the scratch.
        def signed_power(word, count):
            return np.linalg.matrix_power(word if count >= 0 else word.conj().T, abs(count))
        controlled = np.array([signed_power(mass, m) @ signed_power(field, e)
                               for m, e in zip(masses, electric)])
        psi = np.column_stack((vacuum, np.zeros_like(vacuum)))
        for _ in range(round(2/dt)):
            psi = np.einsum("ijk,ik->ij", controlled, psi)
            for x in (0, 2, 4, 6, 8, 1, 3, 5, 7):
                j, k = indices[x]
                psi[j], psi[k] = np.einsum("ij,jks->iks", bond, np.array([psi[j],psi[k]]))
        assert abs(np.linalg.norm(psi) - 1) < 1e-8
        return np.dot(density, np.sum(abs(psi)**2,axis=1)), np.sum(abs(psi[:,1])**2)

    return reference, evolve, evolve_with_scratch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    compile_word = make_compiler(parser.parse_args().archive)
    # An even-H compiler image with a nontrivial physical control phase.
    probe = np.diag(np.exp(1j*np.array([-1,1])*np.pi/8))
    su, raw, nh, units = compile_word(probe, 4)
    sign = 1 if np.trace(probe.conj().T @ su).real >= 0 else -1
    print("T probe H / phase_units relative to aligned / controlled error:",
          nh, (units + (8 if sign < 0 else 0)) % 16, f"{np.linalg.norm(raw-probe,2):.9f}")
    assert np.linalg.norm(sign*su-probe,2) < 1e-10
    assert abs(np.linalg.norm(raw-probe,2) - 2*np.sin(np.pi/16)) < 1e-10
    reference, evolve, evolve_with_scratch = chain_model()
    print(f"exact nu={reference:.9f}")
    print("dt gate H sign phase_units_pi/8 signed_operr raw_operr leak_amp projected_opdiff")
    for dt, depth in ((0.1,4), (0.05,4), (0.025,5)):
        targets = (np.cos(dt)*IDENTITY + 1j*np.sin(dt)*np.array([[0,1],[1,0]]),
                   np.diag(np.exp(1j*np.array([-0.5,0.5])*dt)),
                   np.diag(np.exp(1j*np.array([-1,1])*dt)))
        aligned, raws = [], []
        for name, target in zip(("bond","mass","electric"), targets):
            su, raw, nh, units = compile_word(target, depth)
            sign = 1 if np.trace(target.conj().T @ su).real >= 0 else -1
            su = sign*su
            units = (units + (8 if sign == -1 else 0)) % 16
            assert nh % 2 == 0
            assert np.linalg.norm(raw - np.exp(1j*np.pi*units/8)*su, 2) < 1e-9
            aligned.append(su)
            raws.append(raw)
            row = [f"{dt:.3f}", name, str(nh), str(sign), str(units),
                   f"{np.linalg.norm(su-target,2):.9g}", f"{np.linalg.norm(raw-target,2):.9g}"]
            if name != "bond":
                diagonal = np.diag(np.exp(1j*np.array([1,-1])*np.angle(su[0,0])))
                row += [f"{abs(su[1,0]):.9g}", f"{np.linalg.norm(su-diagonal,2):.9g}"]
            print(" ".join(row))
        am, ae = (np.angle(u[0,0]) for u in aligned[1:])
        print("nu ideal / aligned+projected / raw bond+same projected diagonals:",
              *(f"{x:.9f}" for x in (evolve(targets[0],-0.5*dt,-dt,dt),
              evolve(aligned[0],am,ae,dt), evolve(raws[0],am,ae,dt))))
        print("literal shared-scratch nu / final scratch probability:",
              *(f"{x:.12g}" for x in evolve_with_scratch(*raws,dt)))


if __name__ == "__main__":
    main()
