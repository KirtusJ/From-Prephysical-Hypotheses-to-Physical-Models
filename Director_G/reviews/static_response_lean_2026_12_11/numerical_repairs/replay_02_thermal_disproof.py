#!/usr/bin/env python3
"""
Replay 02: Finite-temperature Kubo curvature decomposition (finite-dimensional),
55-digit zero-Curie 4-level disproof, full-cumulant block-matrix
coefficient evaluation for general (Q_nn != 0) ports, 65-digit verification of the
120-trial random Curie minimum, degenerate-subspace Curie check, and
two-sign tilted-port divergence (beta*w < and > 2 arctanh(1/sqrt(3))).

Saves structured outputs (including Figure 1 curve data) to
results/replay_02_results.json.
"""
import json
import os
import numpy as np
import mpmath as mp
from scipy.linalg import expm as scipy_expm

mp.mp.dps = 65


def rs_coeffs_mp(E_list, Q_mat, n, order=4):
    d = len(E_list)
    V = -Q_mat
    e = [E_list[n]]
    v = [mp.matrix([1 if i == n else 0 for i in range(d)])]
    for k in range(1, order + 1):
        ek = (V * v[k - 1])[n]
        e.append(ek)
        rhs = V * v[k - 1]
        for j in range(1, k):
            rhs -= e[j] * v[k - j]
        vk = mp.matrix([mp.mpf(0) if i == n else -rhs[i] / (E_list[i] - E_list[n]) for i in range(d)])
        v.append(vk)
    return e


def block_expm_thermal_general_np(E_arr, Q_mat, beta):
    """
    Floating-point block coefficient calculation for Hermitian Q (including Q_nn != 0).
    The coefficient identity is exact; scipy_expm and the resulting value are approximate.
    Requires strictly increasing finite real energies, finite Hermitian Q of matching
    size, beta>0, and resolved positive off-diagonal moments. Degenerate spectra
    and zero-normalization ratios are outside this helper's supported domain.
    Retains all odd and even Taylor coefficients a_1..a_4 of Z(E)/Z(0):
      chi_T''(0) / 24 = (1/beta) * (a4 - a1*a3 - a2^2/2 + a1^2*a2 - a1^4/4).
    """
    E_raw = np.asarray(E_arr)
    if E_raw.ndim != 1 or len(E_raw) < 2 or not np.isrealobj(E_raw) or not np.isfinite(E_raw).all():
        raise ValueError("E_arr must be a finite one-dimensional real array with at least two energies.")
    E_arr = E_raw.astype(float)
    if not np.all(np.diff(E_arr) > 0):
        raise ValueError("Energies must be strictly increasing; degeneracy and unordered inputs are not supported by this spectral-moment helper.")
    d = len(E_arr)
    Q_mat = np.asarray(Q_mat)
    if Q_mat.shape != (d, d) or not np.isfinite(Q_mat).all():
        raise ValueError("Q_mat must be finite and match the energy-array dimensions.")
    if not np.allclose(Q_mat, Q_mat.conj().T, rtol=1e-12, atol=1e-14):
        raise ValueError("Q_mat must be Hermitian to numerical input tolerance.")
    if not np.isrealobj(beta) or not np.isfinite(beta) or beta <= 0:
        raise ValueError("beta must be a positive finite real scalar.")
    E_shift = E_arr - np.min(E_arr)
    A = np.zeros((5 * d, 5 * d), dtype=np.result_type(E_arr, Q_mat, np.float64))
    for blk in range(5):
        for n in range(d):
            A[blk * d + n, blk * d + n] = -beta * E_shift[n]
        if blk < 4:
            A[blk * d:(blk + 1) * d, (blk + 1) * d:(blk + 2) * d] = beta * Q_mat
    B = scipy_expm(A)
    Z0 = float(np.sum(np.exp(-beta * E_shift)))
    traces = [np.trace(B[0:d, k * d:(k + 1) * d]) for k in range(5)]
    if any(abs(np.imag(z)) > 1e-10 * max(1.0, abs(np.real(z))) for z in traces):
        raise FloatingPointError("Hermitian thermal trace has an unresolved imaginary residue.")
    a = [float(np.real(z)) / Z0 for z in traces]
    chipp_over_24 = (a[4] - a[1] * a[3] - 0.5 * a[2] ** 2 + a[1] ** 2 * a[2] - 0.25 * a[1] ** 4) / beta
    weights = np.exp(-beta * E_shift) / Z0
    M1 = sum((weights[n] - weights[m]) * abs(Q_mat[n, m]) ** 2 / (E_arr[m] - E_arr[n])
             for n in range(d) for m in range(n + 1, d))
    M2 = sum((weights[n] - weights[m]) * abs(Q_mat[n, m]) ** 2 / (E_arr[m] - E_arr[n]) ** 2
             for n in range(d) for m in range(n + 1, d))
    normalization = M1 * M2
    if not np.isfinite(normalization) or M1 <= 0 or M2 <= 0 or normalization <= 0:
        raise ValueError("Positive off-diagonal thermal normalization is not resolved; a zero/diagonal port does not define this ratio.")
    if not np.isfinite(chipp_over_24):
        raise FloatingPointError("The thermal coefficient is outside the resolved finite floating-point range.")
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        ratio = chipp_over_24 / normalization
    if not np.isfinite(ratio):
        raise FloatingPointError("The thermal ratio is outside the resolved finite floating-point range; this is a numerical range failure, not evidence of a divergent exact ratio.")
    return ratio


def block_expm_thermal_general_mp(E_vals, Q_mat, beta):
    """65-digit arbitrary-precision general block-matrix exponential (all cumulant terms)."""
    E_list = [mp.mpf(x) for x in E_vals]
    b = mp.mpf(beta)
    d = len(E_list)
    E_min = min(E_list)
    E_sh = [en - E_min for en in E_list]
    Z0 = sum(mp.exp(-b * en) for en in E_sh)
    w = [mp.exp(-b * en) / Z0 for en in E_sh]
    A = mp.zeros(5 * d)
    for blk in range(5):
        for n in range(d):
            A[blk * d + n, blk * d + n] = -b * E_sh[n]
        if blk < 4:
            for n in range(d):
                for m in range(d):
                    A[blk * d + n, (blk + 1) * d + m] = b * Q_mat[n, m]
    B = mp.expm(A)
    a = [sum(B[n, k * d + n] for n in range(d)) / Z0 for k in range(5)]
    chipp_over_24 = (a[4] - a[1] * a[3] - mp.mpf("0.5") * a[2] ** 2 + a[1] ** 2 * a[2] - mp.mpf("0.25") * a[1] ** 4) / b
    M1 = sum((w[n] - w[m]) * abs(Q_mat[n, m]) ** 2 / (E_list[m] - E_list[n])
             for n in range(d) for m in range(n + 1, d))
    M2 = sum((w[n] - w[m]) * abs(Q_mat[n, m]) ** 2 / (E_list[m] - E_list[n]) ** 2
             for n in range(d) for m in range(n + 1, d))
    return chipp_over_24 / (M1 * M2)


def thermal_dual_route_mp(E_vals, Q_mat, beta):
    E_list = [mp.mpf(x) for x in E_vals]
    b = mp.mpf(beta)
    d = len(E_list)
    Z0 = sum(mp.exp(-b * en) for en in E_list)
    w = [mp.exp(-b * en) / Z0 for en in E_list]
    ec = [rs_coeffs_mp(E_list, Q_mat, n, 4) for n in range(d)]
    chi_n = [-2 * e[2] for e in ec]
    chipp_n = [-24 * e[4] for e in ec]
    chi_T = sum(w[n] * chi_n[n] for n in range(d))
    var_chi = sum(w[n] * (chi_n[n] - chi_T) ** 2 for n in range(d))
    chipp_T_rs = sum(w[n] * chipp_n[n] for n in range(d)) + 3 * b * var_chi
    M1 = sum((w[n] - w[m]) * abs(Q_mat[n, m]) ** 2 / (E_list[m] - E_list[n])
             for n in range(d) for m in range(n + 1, d))
    M2 = sum((w[n] - w[m]) * abs(Q_mat[n, m]) ** 2 / (E_list[m] - E_list[n]) ** 2
             for n in range(d) for m in range(n + 1, d))
    S_rs = chipp_T_rs / (24 * M1 * M2)
    S_blk = block_expm_thermal_general_mp(E_vals, Q_mat, beta)
    return {
        "S_rs": S_rs,
        "S_blk": S_blk,
        "method_diff": abs(S_rs - S_blk),
        "lin_diff": abs(chi_T - 2 * M1),
    }


def four_level_family_mp(E1, E2, E3):
    E1, E2, E3 = mp.mpf(E1), mp.mpf(E2), mp.mpf(E3)
    c = mp.sqrt((1 / E2 + 1 / E3) / (E2 ** 2 / (E2 - E1) + E3 ** 2 / (E3 - E1)))
    Q = mp.matrix([
        [0, 0, 1, 1],
        [0, 0, c * E2, -c * E3],
        [1, c * E2, 0, 0],
        [1, -c * E3, 0, 0],
    ])
    psi1_0 = c * E1 * (E3 - E2) / ((E2 - E1) * (E3 - E1))
    M1_0 = 1 / E2 + 1 / E3
    M2_0 = 1 / E2 ** 2 + 1 / E3 ** 2
    C_asymp = (psi1_0 ** 2) / (E1 * M1_0 * M2_0)
    return [mp.mpf(0), E1, E2, E3], Q, C_asymp


def main():
    os.makedirs("results", exist_ok=True)
    out = {}

    print("=== 1. 65-digit dual-route verification of 4-level zero-Curie thermal disproof ===")
    cases = [("1", "2", "10", "5"), ("1", "2", "10", "10"), ("0.2", "1", "10", "10"), ("1", "1.5", "10", "20")]
    benchmarks = []
    for E1, E2, E3, beta in cases:
        E_vals, Q_mat, C_asymp = four_level_family_mp(E1, E2, E3)
        res = thermal_dual_route_mp(E_vals, Q_mat, beta)
        asymp = -C_asymp * mp.exp(-mp.mpf(beta) * mp.mpf(E1))
        assert res["method_diff"] < mp.mpf("1e-55") and res["lin_diff"] < mp.mpf("1e-55")
        assert res["S_rs"] < -1
        benchmarks.append({
            "E": [0.0, float(E1), float(E2), float(E3)],
            "beta": float(beta),
            "S_Kubo": float(res["S_rs"]),
            "S_Kubo_str": mp.nstr(res["S_rs"], 16),
            "asymp": float(asymp),
            "method_diff": float(res["method_diff"]),
        })
        print(f"  E=(0,{E1},{E2},{E3}), beta={beta}: S_Kubo={mp.nstr(res['S_rs'], 16)}, method_diff={mp.nstr(res['method_diff'], 3)}")

    print("\n=== 2. Tilted 2-level spin (Q = sz + eps*sx): both divergence signs ===")
    # Sign transition at beta*w = 2*atanh(1/sqrt(3)) = ln(2 + sqrt(3)) ~ 1.316958
    tilted_rows = []
    for bw in ["1", "2"]:
        for eps in ["0.02", "0.001"]:
            Q_t = mp.matrix([[-1, mp.mpf(eps)], [mp.mpf(eps), 1]])
            S_t = block_expm_thermal_general_mp([0, 1], Q_t, bw)
            tilted_rows.append({"beta_w": float(bw), "eps": float(eps), "S_Kubo": float(S_t)})
            print(f"  beta*w={bw}, eps={eps}: S_Kubo = {mp.nstr(S_t, 10)}")
    assert tilted_rows[0]["S_Kubo"] < -1e5 and tilted_rows[2]["S_Kubo"] > 1e6

    print("\n=== 3. Full-cumulant 120-trial random Curie-weight (Q_nn != 0) survey (block expm + 65-digit check) ===")
    rng = np.random.default_rng(2703)
    min_S = 1e9
    min_trial = -1
    min_data = None
    viol_cnt = 0
    for idx in range(120):
        d = int(rng.integers(3, 6))
        E = np.concatenate([[0.0], np.cumsum(rng.uniform(0.5, 2.0, size=d - 1))])
        A = rng.normal(size=(d, d))
        Q = 0.5 * (A + A.T)
        beta_r = float(rng.uniform(0.5, 4.0))
        S_val = block_expm_thermal_general_np(E, Q, beta_r)
        if S_val < -1.0:
            viol_cnt += 1
        if S_val < min_S:
            min_S = S_val
            min_trial = idx
            min_data = (E, Q, beta_r)
    # 65-digit arbitrary-precision verification of the minimizing trial
    E_m, Q_m, b_m = min_data
    Q_m_mp = mp.matrix([[mp.mpf(float(Q_m[i, j])) for j in range(len(E_m))] for i in range(len(E_m))])
    S_min_mp = block_expm_thermal_general_mp([float(x) for x in E_m], Q_m_mp, float(b_m))
    assert abs(float(S_min_mp) - min_S) < 1e-11
    assert viol_cnt == 3 and min_trial == 48
    print(f"  120 random Q_nn!=0 trials: violations={viol_cnt}/120, min trial={min_trial}, "
          f"S_min(float64)={min_S:.7f}, S_min(65-digit)={mp.nstr(S_min_mp, 16)}")

    print("\n=== 4. Generate high-precision Figure 1 curve data (50+ digit) ===")
    E_fig, Q_fig, C_fig = four_level_family_mp("1", "2", "10")
    betas_A = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 7.0, 8.0, 10.0]
    S_4lvl_A = [float(block_expm_thermal_general_mp(E_fig, Q_fig, b)) for b in betas_A]
    betas_B = [float(x) for x in np.linspace(4.2, 10.0, 30)]
    S_4lvl_B = [float(block_expm_thermal_general_mp(E_fig, Q_fig, b)) for b in betas_B]
    asymp_B = [float(-C_fig * mp.exp(-mp.mpf(b))) for b in betas_B]

    out = {
        "four_level_benchmarks": benchmarks,
        "tilted_two_level": tilted_rows,
        "random_curie_120": {
            "violations": viol_cnt,
            "min_trial": min_trial,
            "min_S_float64": min_S,
            "min_S_65digit": mp.nstr(S_min_mp, 16),
        },
        "fig1_data": {
            "betas_A": betas_A,
            "S_4lvl_A": S_4lvl_A,
            "betas_B": betas_B,
            "S_4lvl_B": S_4lvl_B,
            "asymp_B": asymp_B,
        },
    }
    with open("results/replay_02_results.json", "w") as f:
        json.dump(out, f, indent=2)
    print("Saved results/replay_02_results.json")


if __name__ == "__main__":
    main()
