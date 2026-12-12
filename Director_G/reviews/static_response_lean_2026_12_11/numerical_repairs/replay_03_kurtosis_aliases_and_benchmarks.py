#!/usr/bin/env python3
"""
Replay 03: Completely (alpha, beta)-invariant 6th-order kurtosis K, exact
complex Hermitian W2=0 verification, positive-Kerr analytic sweep, 50-digit
thermal spin kurtosis check, BOTH near-saturation instability counterexamples
(3-level hidden-gap K -> -inf AND 4-level fixed-gap K -> +inf), exact N-spin
multilevel response alias, transmon basis convergence, and Table 1 benchmarks.

Never uses a spectral-weight cutoff. Distinguishes exact encoded diagonal gaps,
uncertified dense eigengap estimates, and conditional external certificates.

Saves structured outputs to results/replay_03_results.json.
"""
import json
import math
import os
import numpy as np
import mpmath as mp
from numerical_contracts import positive_gap_check, select_frequency

mp.mp.dps = 50


def normalized_port_kurtosis(V_mat, dE):
    """Dimensionless K from a unit-scale port recurrence, with explicit failure status.

    No absolute physical-curvature threshold is used. A zero or unresolved
    normalized fourth coefficient does not establish a mathematically undefined
    ratio; it is reported as unresolved by this numerical procedure.

    Preconditions: V_mat is the finite centered Hermitian perturbation in a
    ground-first energy eigenbasis (V_mat[0,0]=0 up to input roundoff). dE is
    the matching vector of excitation energies, with dE[0]=0 and every
    dE[1:] finite and resolved positive. This is not a drop-in (H,Q) API;
    exact_rs_orders_2_4_6 constructs these arguments before calling it.
    """
    scale = float(np.max(np.abs(V_mat)))
    if not np.isfinite(scale) or scale <= 0:
        return None, {"status": "unresolved_zero_or_nonfinite_port", "port_scale": scale}
    V = V_mat / scale
    d = len(dE)
    coeff = [0.0] * 7
    vectors = [np.zeros(d, dtype=complex) for _ in range(7)]
    vectors[0][0] = 1.0
    for k in range(1, 7):
        action = V @ vectors[k - 1]
        coeff[k] = float(np.real(action[0]))
        rhs = action.copy()
        for j in range(1, k):
            rhs -= coeff[j] * vectors[k - j]
        vectors[k][1:] = -rhs[1:] / dE[1:]
    chi0, chipp, chi4 = -2 * coeff[2], -24 * coeff[4], -720 * coeff[6]
    meta = {"port_scale": scale, "normalized_chi_pp": chipp,
        "assurance": "floating normalized-port recurrence; no certified conditioning/error bound"}
    if not all(np.isfinite(x) for x in [chi0, chipp, chi4]) or chipp == 0:
        return None, {**meta, "status": "unresolved_zero_or_nonfinite_normalized_curvature"}
    a, ea = math.frexp(chi0)
    b, eb = math.frexp(chi4)
    c, ec = math.frexp(chipp)
    try:
        result = math.ldexp(a * b / (c * c), ea + eb - 2 * ec)
    except OverflowError:
        return None, {**meta, "status": "unresolved_ratio_outside_float_range"}
    if not np.isfinite(result):
        return None, {**meta, "status": "unresolved_ratio_outside_float_range"}
    return result, {**meta, "status": "finite_normalized_port_evaluation"}


def exact_rs_orders_2_4_6(H0, Q_in, certified_w_min=None):
    """Float64 second-, fourth-, sixth-order coefficients; no numerical enclosure claim."""
    H = 0.5 * (H0 + H0.conj().T)
    Q = 0.5 * (Q_in + Q_in.conj().T)
    evs, vecs = np.linalg.eigh(H)
    g0 = vecs[:, 0]
    dE = evs - evs[0]
    positive_gap_check(evs)
    Qc = Q - np.real(np.vdot(g0, Q @ g0)) * np.eye(H.shape[0])
    V_mat = -(vecs.conj().T @ Qc @ vecs)

    e = [0.0] * 7
    v = [np.zeros(H.shape[0], dtype=complex) for _ in range(7)]
    v[0][0] = 1.0
    for k in range(1, 7):
        Vv = V_mat @ v[k - 1]
        e[k] = float(np.real(Vv[0]))
        rhs = Vv.copy()
        for j in range(1, k):
            rhs -= e[j] * v[k - j]
        rhs[0] = 0.0
        vk = np.zeros(H.shape[0], dtype=complex)
        vk[1:] = -rhs[1:] / dE[1:]
        v[k] = vk

    q_eig = V_mat[:, 0]
    M1 = float(np.sum(np.abs(q_eig[1:]) ** 2 / dE[1:]))
    M2 = float(np.sum(np.abs(q_eig[1:]) ** 2 / dE[1:] ** 2))
    M3 = float(np.sum(np.abs(q_eig[1:]) ** 2 / dE[1:] ** 3))
    if M1 <= 0 or M2 <= 0:
        raise ValueError("A resolved nonzero ground-state port is required for these normalized ratios.")
    if not np.isfinite(M1 * M2) or M1 * M2 == 0:
        raise FloatingPointError("Physical-scale moments are outside the resolved floating-point range; use normalized_port_kurtosis separately for its dimensionless calculation.")

    chi0 = -2.0 * e[2]
    chipp = -24.0 * e[4]
    chi4 = -720.0 * e[6]
    S = chipp / (24.0 * M1 * M2)
    w_use, frequency_evidence = select_frequency(H, evs, [Q], certified_w_min)
    S_floor = (w_use * chipp) / (6.0 * chi0 ** 2)
    K, K_evaluation = normalized_port_kurtosis(V_mat, dE)
    return {
        "M1": M1, "M2": M2, "M3": M3,
        "chi0": chi0, "chipp": chipp, "chi4": chi4,
        "S": S, "w_used": w_use, "S_floor": S_floor, "K": K,
        "frequency_evidence": frequency_evidence,
        "K_evaluation": K_evaluation,
    }


def build_kerr(N, w, alpha):
    n = np.arange(N, dtype=float)
    H0 = np.diag(w * n + 0.5 * alpha * n * (n - 1.0))
    a = np.diag(np.sqrt(np.arange(1, N, dtype=float)), k=1)
    Q = (a + a.T) / np.sqrt(2.0)
    return H0, Q


def build_xxz_open(L, Jxy=1.0, Jz=1.5):
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    I2 = np.eye(2, dtype=complex)

    def op_at(op, site):
        res = np.array([[1.0 + 0j]])
        for i in range(L):
            res = np.kron(res, op if i == site else I2)
        return res

    H = np.zeros((2 ** L, 2 ** L), dtype=complex)
    for i in range(L - 1):
        H += Jxy * (op_at(sx, i) @ op_at(sx, i + 1) + op_at(sy, i) @ op_at(sy, i + 1))
        H += Jz * (op_at(sz, i) @ op_at(sz, i + 1))
    evs = np.linalg.eigvalsh(H)
    assert evs[1] - evs[0] > 1e-3
    return H, op_at(sx, 0)


def build_transmon(N_dim, EC=0.05, EJ=2.6):
    n_max = (N_dim - 1) // 2
    ns = np.arange(-n_max, n_max + 1, dtype=float)
    H = np.diag(4.0 * EC * ns ** 2).astype(complex)
    for i in range(N_dim - 1):
        H[i, i + 1] = -0.5 * EJ
        H[i + 1, i] = -0.5 * EJ
    Q_n = np.diag(ns).astype(complex)
    Q_sin = np.zeros((N_dim, N_dim), dtype=complex)
    for i in range(N_dim - 1):
        Q_sin[i, i + 1] = 0.5j
        Q_sin[i + 1, i] = -0.5j
    return H, Q_sin, Q_n


def main():
    os.makedirs("results", exist_ok=True)
    print("=== 1. Table 1 Physical Benchmarks (float64 RS 2/4/6; frequency evidence recorded) ===")
    H_spin = np.diag([0.0, 1.0])
    Q_spin = np.array([[0.0, 1.0], [1.0, 0.0]])
    H_V = np.diag([0.0, 1.0, 2.5])
    Q_V = np.array([[0.0, 1.0, 0.7], [1.0, 0.0, 0.0], [0.7, 0.0, 0.0]])
    H_xxz, Q_xxz = build_xxz_open(4, 1.0, 1.5)
    H_k1, Q_k1 = build_kerr(20, 1.0, 1.0)
    H_k01, Q_k01 = build_kerr(25, 1.0, 0.1)
    H_km, Q_km = build_kerr(12, 1.0, -0.05)
    H_tr, Q_sin, Q_n = build_transmon(25, 0.05, 2.6)
    sx = np.array([[0.0, 1.0], [1.0, 0.0]])
    n_op = np.diag([0.0, 1.0])
    I2 = np.eye(2)
    H_2alias = 1.0 * np.kron(n_op, I2) + 2.5 * np.kron(I2, n_op)
    Q_2alias = 1.0 * np.kron(sx, I2) + 2.5 * np.kron(I2, sx)

    benchmarks = [
        ("2-level transverse spin (T=0)", H_spin, Q_spin),
        ("3-level V-system (E=[0,1,2.5])", H_V, Q_V),
        ("2-spin exact alias (w=1,2.5; c=1)", H_2alias, Q_2alias),
        ("4-site open XXZ (Jxy=1, Jz=1.5)", H_xxz, Q_xxz),
        ("Positive Kerr (a/w=+1.0)", H_k1, Q_k1),
        ("Positive Kerr (a/w=+0.1)", H_k01, Q_k01),
        ("Truncated neg. Kerr (a/w=-0.05, N=12)", H_km, Q_km),
        ("Cosine transmon (EJ/EC=52, Q=sin phi)", H_tr, Q_sin),
        ("Cosine transmon (EJ/EC=52, Q=n)", H_tr, Q_n),
    ]
    bench_out = {}
    for name, H, Q in benchmarks:
        r = exact_rs_orders_2_4_6(H, Q)
        bench_out[name] = r
        print(f"  {name:38s}: S={r['S']:+8.5f}, S_floor={r['S_floor']:+8.5f}, K={r['K']:+13.5f}")

    print("\n=== 2. 100 random complex Hermitian 5-level W2=0 systems (||P_perp Q P_perp|| = 5) ===")
    rng = np.random.default_rng(2801)
    max_S_err = max_K_err = 0.0
    for _ in range(100):
        d = 5
        dE = np.cumsum(rng.uniform(0.5, 2.5, size=d - 1))
        H = np.diag(np.concatenate([[0.0], dE]))
        q0 = rng.normal(size=d - 1) + 1j * rng.normal(size=d - 1)
        u = q0 / dE
        u_hat = u / np.linalg.norm(u)
        P_null = np.eye(d - 1, dtype=complex) - np.outer(u_hat, u_hat.conj())
        A = rng.normal(size=(d - 1, d - 1)) + 1j * rng.normal(size=(d - 1, d - 1))
        B = 0.5 * (A + A.conj().T)
        B_proj = P_null @ B @ P_null
        nrm = np.linalg.norm(B_proj, ord=2)
        if nrm > 1e-12:
            B_proj = (5.0 / nrm) * B_proj
        Q = np.zeros((d, d), dtype=complex)
        Q[0, 1:] = q0.conj()
        Q[1:, 0] = q0
        Q[1:, 1:] = B_proj
        r = exact_rs_orders_2_4_6(H, Q)
        K_pred = 2.5 * (1.0 + r["M1"] * r["M3"] / (r["M2"] ** 2))
        max_S_err = max(max_S_err, abs(r["S"] + 1.0))
        max_K_err = max(max_K_err, abs(r["K"] - K_pred))
    assert max_S_err < 1e-13 and max_K_err < 1e-12
    print(f"  100 complex W2=0 trials: max|S+1|={max_S_err:.3e}, max|K-pred|={max_K_err:.3e}")

    print("\n=== 3. Positive-Kerr analytic law sweep (alpha/omega in [0.05, 5.0]) ===")
    max_kerr_err = 0.0
    for a_val in np.geomspace(0.05, 5.0, 20):
        Hk, Qk = build_kerr(25, 1.0, float(a_val))
        r = exact_rs_orders_2_4_6(Hk, Qk)
        K_exact = 5.0 * (2.0 + a_val) / (1.0 + a_val)
        max_kerr_err = max(max_kerr_err, abs(r["K"] - K_exact))
    assert max_kerr_err < 1e-11
    print(f"  20 positive-Kerr points: max error = {max_kerr_err:.3e}")

    print("\n=== 4. 50-digit thermal transverse-spin kurtosis K_spin(beta) verification ===")
    max_th_err = mp.mpf(0)
    for bw in ["0.2", "0.5", "1.0", "2.0", "5.0", "10.0"]:
        x = mp.mpf(bw) / 2
        def q_th(E):
            s = mp.sqrt(1 + 4 * E * E)
            return (2 * E / s) * mp.tanh(x * s)
        c = mp.taylor(q_th, 0, 5)
        K_taylor = (mp.mpf(10) / 3) * c[1] * c[5] / (c[3] ** 2)
        t = mp.tanh(x)
        sech2 = 1 / (mp.cosh(x) ** 2)
        K_closed = (mp.mpf(5) / 3) * t * (3 * t - 3 * x * sech2 - 2 * x * x * sech2 * t) / ((x * sech2 - t) ** 2)
        max_th_err = max(max_th_err, abs(K_taylor - K_closed))
    assert max_th_err < mp.mpf("1e-44")
    print(f"  Max 50-digit error across beta*w in [0.2, 10]: {mp.nstr(max_th_err, 3)}")

    print("\n=== 5. Two-sided near-saturation instability: (a) 3-level hidden-gap & (b) 4-level fixed-gap ===")
    eps = 0.01
    hidden_rows = []
    for b_val in [1.0, 0.01, 0.001, 1e-5]:
        H_c = np.diag([0.0, 1.0, b_val])
        Q_c = np.array([[0.0, 1.0, 0.0], [1.0, 0.0, np.sqrt(eps * b_val)], [0.0, np.sqrt(eps * b_val), 0.0]])
        r = exact_rs_orders_2_4_6(H_c, Q_c)
        K_form = 2.5 * ((1.0 - eps) * (2.0 - eps) - eps / b_val) / ((1.0 - eps) ** 2)
        assert abs(r["S"] - (-1.0 + eps)) < 1e-13 and abs(r["K"] - K_form) < 1e-10
        hidden_rows.append({"b": b_val, "S": r["S"], "K": r["K"]})
        print(f"  Hidden-gap 3-level (eps=0.01, b={b_val:<7g}): S={r['S']:+.6f}, K={r['K']:+12.6f}")

    # Fixed-gap 4-level chain: H0 = diag(0, 1, 1, 1), Q01=1, Q12=sqrt(eps), Q23=L
    fixed_rows = []
    for L_val in [1.0, 10.0, 100.0, 1000.0]:
        H_f = np.diag([0.0, 1.0, 1.0, 1.0])
        Q_f = np.array([
            [0.0, 1.0, 0.0, 0.0],
            [1.0, 0.0, np.sqrt(eps), 0.0],
            [0.0, np.sqrt(eps), 0.0, L_val],
            [0.0, 0.0, L_val, 0.0],
        ])
        r = exact_rs_orders_2_4_6(H_f, Q_f)
        K_form = 2.5 * ((1.0 - eps) * (2.0 - eps) + eps * (L_val ** 2 - 1.0)) / ((1.0 - eps) ** 2)
        assert abs(r["S"] - (-1.0 + eps)) < 1e-13 and abs(r["K"] - K_form) / max(1.0, abs(K_form)) < 1e-12
        fixed_rows.append({"L": L_val, "S": r["S"], "K": r["K"]})
        print(f"  Fixed-gap 4-level  (eps=0.01, L={L_val:<7g}): S={r['S']:+.6f}, K={r['K']:+12.4f} (gap=1.0)")

    # Exact zero-T mimic of K_spin(beta*w=2) = 4.189158459
    x2 = mp.mpf(1)
    t2, s2 = mp.tanh(x2), 1 / mp.cosh(x2) ** 2
    K_target = float((mp.mpf(5) / 3) * t2 * (3 * t2 - 3 * x2 * s2 - 2 * x2 * x2 * s2 * t2) / ((x2 * s2 - t2) ** 2))
    b_mimic = eps / ((1.0 - eps) * (2.0 - eps) - 0.4 * K_target * (1.0 - eps) ** 2)
    H_m = np.diag([0.0, 1.0, b_mimic])
    Q_m = np.array([[0.0, 1.0, 0.0], [1.0, 0.0, np.sqrt(eps * b_mimic)], [0.0, np.sqrt(eps * b_mimic), 0.0]])
    r_m = exact_rs_orders_2_4_6(H_m, Q_m)
    assert abs(r_m["K"] - K_target) < 1e-11
    print(f"  Zero-T thermal mimic: b={b_mimic:.12f}, K={r_m['K']:.9f}")

    print("\n=== 6. Exact 2-spin multilevel alias & transmon convergence ===")
    max_alias_diff = 0.0
    for Ev in np.linspace(-2.0, 2.0, 21):
        _, vecs = np.linalg.eigh(H_2alias - Ev * Q_2alias)
        q_2 = float(np.real(vecs[:, 0].conj().T @ Q_2alias @ vecs[:, 0]))
        q_1 = 2.0 * (1.0 + 2.5) * Ev / np.sqrt(1.0 + 4.0 * Ev ** 2)
        max_alias_diff = max(max_alias_diff, abs(q_2 - q_1))
    assert max_alias_diff < 1e-14
    print(f"  2-spin alias max curve diff = {max_alias_diff:.3e}")

    tr_conv = []
    for N_dim in [11, 15, 19, 25, 31, 41]:
        Ht, Qs, Qn = build_transmon(N_dim, 0.05, 2.6)
        rn = exact_rs_orders_2_4_6(Ht, Qn)
        rs = exact_rs_orders_2_4_6(Ht, Qs)
        tr_conv.append({"N": N_dim, "chipp_n": rn["chipp"], "K_n": rn["K"], "K_sin": rs["K"]})
        print(f"  Transmon N={N_dim:2d}: chi''_n={rn['chipp']:+.8f}, K_n={rn['K']:+14.2f}, K_sin={rs['K']:+.8f}")

    Ks = []
    for _ in range(1000):
        d = int(rng.integers(3, 6))
        dE = np.cumsum(rng.uniform(0.3, 2.5, size=d - 1))
        H = np.diag(np.concatenate([[0.0], dE]))
        A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        r = exact_rs_orders_2_4_6(H, A + A.conj().T)
        if r["K"] is not None and np.isfinite(r["K"]):
            Ks.append(r["K"])
    print(f"  1,000 random Hermitian systems: min K={min(Ks):.3e}, max K={max(Ks):.3e}")

    out = {
        "table1_benchmarks": bench_out,
        "dense_W2_zero_100": {"max_S_err": max_S_err, "max_K_err": max_K_err},
        "positive_kerr_20pt_max_err": max_kerr_err,
        "thermal_spin_K_50digit_max_err": float(max_th_err),
        "hidden_gap_3level": hidden_rows,
        "fixed_gap_4level": fixed_rows,
        "zero_T_thermal_mimic": {"b": b_mimic, "K": r_m["K"], "K_spin_bw2": K_target},
        "alias_2spin_max_diff": max_alias_diff,
        "transmon_convergence": tr_conv,
        "random_1000_K_range": [min(Ks), max(Ks)],
    }
    with open("results/replay_03_results.json", "w") as f:
        json.dump(out, f, indent=2)
    print("Saved results/replay_03_results.json")


if __name__ == "__main__":
    main()
