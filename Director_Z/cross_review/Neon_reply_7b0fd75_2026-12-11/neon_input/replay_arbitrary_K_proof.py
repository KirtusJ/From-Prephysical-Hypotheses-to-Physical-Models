"""Standalone replay: exact arbitrary-K symbolic proof of O(theta^2) valley-conversion suppression."""
import numpy as np
import sympy as sp


def main():
    s, z, w, uK, cs = sp.symbols('s z w uK c')

    def reduce_c(expr):
        expr = sp.expand(expr)
        p = sp.Poly(expr, cs)
        res = 0
        for (deg,), coeff in p.terms():
            res += coeff * (cs if deg % 2 else 1) * (1 - s**2) ** (deg // 2)
        return sp.expand(res)

    C = sp.Matrix([[cs, -sp.I * s], [-sp.I * s, cs]])
    C2 = sp.kronecker_product(C, C)
    S = sp.diag(uK, w, 1 / w, 1 / uK)
    W0 = S * C2
    I4 = sp.eye(4)
    M = z * I4 - W0

    detM = reduce_c(sp.cancel(M.det(method='berkowitz')))
    adjM = M.adjugate(method='berkowitz')

    rhs_e = (z * I4 + W0) * sp.Matrix([0, 1, -1, 0])
    x_e_num = adjM * rhs_e
    F_e = sp.cancel(reduce_c(x_e_num[1] - x_e_num[2]) / (2 * detM))

    rhs_o = (z * I4 + W0) * sp.Matrix([0, -w, 1, 0])
    x_o_num = adjM * rhs_o
    F_o = sp.cancel(reduce_c(-x_o_num[1] / w + x_o_num[2]) / (2 * detM))

    num_e, den_e = sp.fraction(F_e)
    num_o, den_o = sp.fraction(F_o)
    num_o_c = sp.expand(sp.cancel(num_o * den_e / den_o))

    p_den = sp.Poly(den_e, w)
    p_ne = sp.Poly(num_e, w)
    p_no = sp.Poly(num_o_c, w)
    A_d, B_d, C_d = p_den.nth(2), p_den.nth(1), p_den.nth(0)
    assert sp.expand(A_d - C_d) == 0
    assert sp.expand(p_ne.nth(2) - p_ne.nth(0)) == 0
    assert p_no.nth(2) == 0 and p_no.nth(0) == 0

    a_e, b_e = p_ne.nth(2), p_ne.nth(1)
    b_o = p_no.nth(1)

    shift_const = sp.factor(sp.cancel(a_e / A_d))
    ratio_res = sp.factor(sp.cancel((b_e - a_e * B_d / A_d) / b_o))

    th, bet, eps = sp.symbols('theta beta eps', positive=True)
    sc_s = sp.series(
        shift_const.subs({s: sp.sin(th), z: sp.exp(sp.I * eps * th), uK: sp.exp(sp.I * bet * th)}),
        th, 0, 3
    ).removeO()
    rr_s = sp.series(
        ratio_res.subs({s: sp.sin(th), z: sp.exp(sp.I * eps * th), uK: sp.exp(sp.I * bet * th)}),
        th, 0, 3
    ).removeO()
    assert sp.simplify(sc_s - 2 * sp.I * eps * th / (eps**2 - bet**2)) == 0
    assert sp.simplify(rr_s - (1 + eps**2 * th**2 / (eps**2 - bet**2))) == 0
    print("[PASS] Exact arbitrary-K symbolic continuum identity verified:")
    print("       shift =", sp.factor(sp.cancel(sc_s)), "+ O(theta^3)")
    print("       ratio =", sp.factor(sp.cancel(rr_s)), "+ O(theta^3)")

    f_A = sp.lambdify((s, z, uK), A_d, 'numpy')
    f_B = sp.lambdify((s, z, uK), B_d, 'numpy')
    f_ae = sp.lambdify((s, z, uK), a_e, 'numpy')
    f_be = sp.lambdify((s, z, uK), b_e, 'numpy')
    f_bo = sp.lambdify((s, z, uK), b_o, 'numpy')

    expected = [(0.4, 0.001567133), (0.2, 0.002040601), (0.1, 0.000852118), (0.05, 0.000266045)]
    for th_v, exp_P in expected:
        cv, sv = np.cos(th_v), np.sin(th_v)
        K, q = th_v, th_v
        E = np.arccos(cv * np.cos(K / 2 + q)) + np.arccos(cv * np.cos(K / 2 - q))
        zv = np.exp(1j * E) * (1.0 + 1e-11)
        uKv = np.exp(1j * K)
        Av, Bv = f_A(sv, zv, uKv), f_B(sv, zv, uKv)
        aev, bev, bov = f_ae(sv, zv, uKv), f_be(sv, zv, uKv), f_bo(sv, zv, uKv)
        disc = np.sqrt(Bv**2 - 4 * Av**2)
        w1, w2 = (-Bv + disc) / (2 * Av), (-Bv - disc) / (2 * Av)
        w_in, w_out = (w1, w2) if abs(w1) < abs(w2) else (w2, w1)
        I0 = 1.0 / (Av * (w_in - w_out))
        Fo = bov * I0
        Fe = (aev / Av) + (bev - aev * Bv / Av) * I0
        assert abs(Fo.imag) < 1e-9
        de = np.arctan2(1.0, (1.0 + Fe.imag) / Fe.real)
        do = np.arctan2(1.0, (1.0 + Fo.imag) / Fo.real)
        P_c = np.sin(de - do) ** 2
        assert abs(P_c - exp_P) < 1e-6
        print(f"  theta=K=q={th_v:4.2f}: P_central = {P_c:.9f} (P/theta^2 = {P_c / th_v**2:.6f})")
    print("[PASS] All arbitrary-K moving-packet checks passed.")


if __name__ == '__main__':
    main()
