"""De Beule et al., supplement Eq. (12), along Pf1=0 and phi=pi/2."""
from itertools import permutations
import sympy as s


def junction():
    # a=sqrt(1-Pf2), b=sqrt(Pf2); suppress the common junction phase.
    a, b = s.symbols("a b", real=True)
    cycle = s.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    off = cycle + cycle.T
    skew = cycle.T - cycle
    upper = s.I * off
    # The two original channel sectors share the same imaginary diagonal block here.
    cage = upper.row_join(skew).col_join((-skew).row_join(upper)) / 2
    swap = s.zeros(3).row_join(s.eye(3)).col_join(s.eye(3).row_join(s.zeros(3)))
    assert cage.H * cage == s.eye(6)
    assert cage.H * swap + swap * cage == s.zeros(6)
    return a*cage - b*swap, a, b


def origin_block(coin):
    # t=exp(i Phi/2); straight-link Landau phase for each oriented triangle.
    t = s.Symbol("t", nonzero=True)
    dirs = ((1, 0), (0, 1), (-1, -1))
    result = s.zeros(6, 2)
    for rails in permutations(range(3)):
        x, exponent, incoming = 0, 0, 0
        amp = s.eye(2)
        for dest in rails:
            dx, dy = dirs[dest]
            amp = coin.extract([dest, dest+3], [incoming, incoming+3])*amp
            exponent += (2*x + dx)*dy
            x += dx
            incoming = dest
        assert abs(exponent) == 1
        for j in range(2):
            result[dest+3*j, :] += t**exponent * amp[j, :]
    return result.applyfunc(s.factor), t


if __name__ == "__main__":
    coin, a, b = junction()
    block, t = origin_block(coin)
    adj = block.conjugate().T.subs(s.conjugate(t), 1/t)
    effect = (adj * block).applyfunc(s.factor)
    assert effect == a**4*(a**2+b**2)*s.eye(2)
    forward = coin.extract([0, 3], [0, 3])
    assert forward.H * forward == b**2*s.eye(2)
    # Supplement Eq. (11), in the counter-propagating loop basis.
    cycle = s.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    loop, _ = origin_block(s.I*s.diag(cycle, cycle.T))
    assert loop.extract([0, 3], [0, 1]) == -s.I*s.diag(t, 1/t)
    assert loop.extract([1, 2, 4, 5], [0, 1]) == s.zeros(4, 2)
    print("Three-tick return effect on the injected two-channel rail:")
    print(effect)

    # Compare all amplitudes against direct real-space propagation at one
    # nontrivial junction setting and a flux outside the special endpoints.
    import numpy as np
    from collections import defaultdict
    phi = .721
    av, bv = .8, .6
    source = np.array([1, 1j])/np.sqrt(2)
    mat = np.array(coin.subs({a: av, b: bv}), dtype=complex)
    np.testing.assert_allclose(mat.conj().T @ mat, np.eye(6), atol=1e-14)
    state = {(0, 0): np.array([source[0], 0, 0, source[1], 0, 0])}
    for _ in range(3):
        out = defaultdict(lambda: np.zeros(6, complex))
        for (x, y), value in state.items():
            mixed = mat @ value
            for k in range(6):
                dx, dy = ((1, 0), (0, 1), (-1, -1))[k%3]
                out[x+dx, y+dy][k] += mixed[k]*np.exp(1j*phi*(x+dx/2)*dy)
        state = out
    symbolic = np.array(block.subs({a:av, b:bv, t:np.exp(1j*phi/2)}), dtype=complex)
    np.testing.assert_allclose(symbolic @ source, state[0, 0], atol=1e-14)
    print("Three-step direct return:", np.linalg.norm(state[0, 0])**2)
