"""Independent six-layer, open 3 x 2 ladder benchmark (NumPy only)."""
from itertools import combinations, product

import numpy as np

SITES = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1)]
EDGES = [(0, 1), (1, 2), (5, 4), (4, 3), (0, 5), (1, 4), (2, 3)]
PLAQUETTES = [(1, 0, -1, 0, -1, 1, 0), (0, 1, 0, -1, 0, -1, 1)]
LAYER = [2, 3, 2, 3, 4, 4, 4]
PARITY = np.array([(x+y) % 2 for x, y in SITES])


def build_operators(use_jw=True, use_eta=True):
    flux = np.array(list(product(range(3), repeat=7)))
    incidence = np.zeros((6, 7), dtype=int)
    for j, (u, v) in enumerate(EDGES):
        incidence[u, j], incidence[v, j] = 1, -1
    div = flux @ incidence.T
    states = []
    for occupied in combinations(range(6), 3):
        n = tuple(int(i in occupied) for i in range(6))
        physical = np.all((div - n + PARITY) % 3 == 0, axis=1)
        states.extend((n, tuple(e)) for e in flux[physical])
    index = {state: i for i, state in enumerate(states)}
    assert len(index) == 180
    ops = np.zeros((6, len(index), len(index)))
    for k, (n, e) in enumerate(states):
        ops[0, k, k] = sum(a != 0 for a in e)
        ops[1, k, k] = np.dot(1-2*PARITY, n)
        for j, (u, v) in enumerate(EDGES):
            delta = n[u] - n[v]
            if not delta:
                continue
            n2, e2 = list(n), list(e)
            n2[u], n2[v] = n2[v], n2[u]
            e2[j] = (e2[j] - delta) % 3
            lo, hi = sorted((u, v))
            jw = (-1)**sum(n[lo+1:hi]) if use_jw else 1
            eta = (-1)**SITES[u][0] if use_eta and j >= 4 else 1
            ops[LAYER[j], index[(tuple(n2), tuple(e2))], k] = -eta*jw
        for walk in PLAQUETTES:
            for direction in (1, -1):
                e2 = tuple((a+direction*d) % 3 for a, d in zip(e, walk))
                ops[5, index[(n, e2)], k] -= 1
    assert np.array_equal(ops, ops.transpose(0,2,1))
    initial = np.zeros(len(index))
    initial[index[(tuple(PARITY), (0,)*7)]] = 1
    return ops, initial


class Dynamics:
    def __init__(self, ops, initial, b=0.5, hop=1., mass=0.5):
        self.initial = initial
        self.energy = np.diag(ops[0])
        self.h = ops * np.array([1., mass, hop, hop, hop, b])[:, None, None]
        self.layers = [np.linalg.eigh(h) for h in self.h]
        vals, vecs = np.linalg.eigh(sum(self.h))
        self.exact_state = vecs @ (np.exp(-1.5j*vals)*(vecs.T @ initial))
        self.exact_energy = self.electric(self.exact_state)

    def electric(self, psi):
        assert abs(np.linalg.norm(psi)-1) < 1e-10
        return np.dot(abs(psi)**2, self.energy).real

    def simulate(self, dt, order=(0,1,2,3,4,5), symmetric=False):
        duration = dt/2 if symmetric else dt
        gates = [(vecs*np.exp(-1j*duration*vals)) @ vecs.T for vals, vecs in self.layers]
        sequence = list(order) + (list(reversed(order)) if symmetric else [])
        unitary = np.eye(len(self.initial))
        for i in sequence:
            unitary = gates[i] @ unitary
        count = round(1.5/dt)
        assert abs(count*dt-1.5) < 1e-10
        psi = np.linalg.matrix_power(unitary, count) @ self.initial
        # Trace distance removes a common phase.
        overlap = abs(np.vdot(self.exact_state, psi))
        return self.electric(psi), np.sqrt(max(0., 1.-overlap**2))


def main():
    ops, initial = build_operators()
    standard = Dynamics(ops, initial)
    assert abs(standard.exact_energy-3.129236) < .5e-6
    assert abs(standard.simulate(.05)[0]-3.112518) < .5e-6
    assert {0, 1}.issubset(set(np.diag(ops[0])))
    for j in (1,2,3,4):
        assert np.array_equal(ops[5] @ ops[j], ops[j] @ ops[5])
    assert np.any(ops[0] @ ops[5] != ops[5] @ ops[0])
    assert np.any(ops[2] @ ops[4] != ops[4] @ ops[2])
    # Integer annihilating polynomials for K=2H_j. Each integer matrix is symmetric.
    # This certifies half-integer spectra without a floating-point eigenvalue test.
    roots = (range(0,15,2), (-3,-1,1,3), range(-4,5,2), range(-4,5,2),
             range(-6,7,2), (-4,-1,2))
    eye = np.eye(len(initial), dtype=np.int64)
    for h, candidates in zip(standard.h, roots):
        k = (2*h).astype(np.int64)
        assert np.array_equal(2*h, k)
        p = eye.copy()
        for value in candidates:
            factor = k - value*eye
            # Bound each int64 product-and-sum before performing the multiplication.
            assert int(abs(p).max())*int(abs(factor).max())*len(initial) < 2**63
            p = p @ factor
        assert not p.any()
    b = np.argmax(initial)
    assert np.any(standard.h[2][:,b] != 0)
    assert np.array_equal((sum(standard.h)[:,b])[standard.h[2][:,b] != 0],
                          standard.h[2][:,b][standard.h[2][:,b] != 0])
    print("Hamiltonian", f"{standard.exact_energy:.12f}")
    print("dt    forward-E / absolute bias / pure-state trace distance / symmetric-E / absolute bias")
    for dt in (0.15, 0.075, 0.05, 0.025, 0.0125, 0.00625):
        direct, dist = standard.simulate(dt)
        sym, _ = standard.simulate(dt, symmetric=True)
        print(f"{dt:7.5f}", *(f"{v:.10f}" for v in
              (direct, abs(direct-standard.exact_energy), dist, sym, abs(sym-standard.exact_energy))))
    print("order controls at dt=.05")
    for label, sequence in (("h2 first", (0,1,3,2,4,5)), ("rungs first", (0,1,4,2,3,5)),
                            ("reversed", (5,4,3,2,1,0)), ("B before hops", (0,1,5,2,3,4))):
        print(label, f"{standard.simulate(.05,sequence)[0]:.10f}")
    print("parameter and statistics controls: Hamiltonian / forward QCA")
    for label, opts in (("B/2", {"b":.25}), ("2B", {"b":1.}), ("+B sign", {"b":-.5}),
                        ("hopping/2", {"hop":.5}), ("opposite hopping", {"hop":-1.}),
                        ("opposite mass", {"mass":-.5})):
        case = Dynamics(ops, initial, **opts)
        print(label, f"{case.exact_energy:.10f}", f"{case.simulate(.05)[0]:.10f}")
    for label, jw, eta in [("no fermion string", False, True), ("no pi flux", True, False)]:
        case = Dynamics(*build_operators(jw, eta))
        print(label, f"{case.exact_energy:.10f}", f"{case.simulate(.05)[0]:.10f}")


if __name__ == "__main__":
    main()
