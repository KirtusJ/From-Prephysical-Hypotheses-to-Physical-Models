#!/usr/bin/env python3
"""
Replay 01: Single-port ground-state bounds, Krylov invariant-sector saturation,
certified vs uncertified threshold regression, complex Hermitian two-port
identity (independently verified via state-vector RS recursion), sharpened
matrix resonance floor, and explicit optimality construction.

Saves structured outputs to results/replay_01_results.json.
"""
import json
import os
import numpy as np
from numerical_contracts import positive_gap_check, select_frequency


def rs4_state_vector(H0, Q_in):
    """Independent state-vector Rayleigh-Schrodinger recursion up to 4th order."""
    H = 0.5 * (H0 + H0.conj().T)
    Q = 0.5 * (Q_in + Q_in.conj().T)
    evs, vecs = np.linalg.eigh(H)
    g0 = vecs[:, 0]
    dE = evs - evs[0]
    positive_gap_check(evs)
    Qc = Q - np.real(np.vdot(g0, Q @ g0)) * np.eye(H.shape[0])
    V_mat = -(vecs.conj().T @ Qc @ vecs)
    e = [0.0] * 5
    v = [np.zeros(H.shape[0], dtype=complex) for _ in range(5)]
    v[0][0] = 1.0
    for k in range(1, 5):
        Vv = V_mat @ v[k - 1]
        e[k] = float(np.real(Vv[0]))
        rhs = Vv.copy()
        for j in range(1, k):
            rhs -= e[j] * v[k - j]
        rhs[0] = 0.0
        vk = np.zeros(H.shape[0], dtype=complex)
        vk[1:] = -rhs[1:] / dE[1:]
        v[k] = vk
    return e[2], e[4]


def exact_single_port_rs4(H0, Q_in, certified_w_min=None):
    """
    Float64 evaluation of second/fourth-order invariants for a finite Hermitian model.
    No spectral-weight cutoff is used. Frequency evidence distinguishes an exact
    encoded diagonal gap, an estimated dense eigengap, and a conditional external
    FrequencyCertificate. The numerical response itself is not an enclosure.
    Requires a resolved positive ground-state response normalization.
    """
    H = 0.5 * (H0 + H0.conj().T)
    Q = 0.5 * (Q_in + Q_in.conj().T)
    evs, vecs = np.linalg.eigh(H)
    g0 = vecs[:, 0]
    dE = evs - evs[0]
    positive_gap_check(evs)
    Qc = Q - np.real(np.vdot(g0, Q @ g0)) * np.eye(H.shape[0])
    R = np.zeros_like(H, dtype=complex)
    for n in range(1, len(evs)):
        R += np.outer(vecs[:, n], vecs[:, n].conj()) / dE[n]
    q0 = Qc @ g0
    M1 = float(np.real(np.vdot(q0, R @ q0)))
    M2 = float(np.real(np.vdot(q0, R @ R @ q0)))
    normalization = M1 * M2
    if not np.isfinite(normalization) or M1 <= 0 or M2 <= 0 or normalization <= 0:
        raise ValueError("Positive ground-state response normalization is not resolved; a zero/diagonal port does not define these normalized ratios.")
    psi = Qc @ (R @ q0)
    W2 = float(np.real(np.vdot(psi, R @ psi)))
    chi0 = 2.0 * M1
    chi_pp = 24.0 * (W2 - M1 * M2)
    S = chi_pp / (24.0 * M1 * M2)
    w_gap = float(dE[1])
    w_use, frequency_evidence = select_frequency(H, evs, [Q], certified_w_min)
    S_floor = (w_use * chi_pp) / (6.0 * chi0 ** 2)
    return {
        "M1": M1, "M2": M2, "W2": W2, "chi0": chi0, "chi_pp": chi_pp,
        "S": S, "w_gap": w_gap, "w_used": w_use, "S_floor": S_floor,
        "frequency_evidence": frequency_evidence,
    }


def two_port_exact_corrected(H0, QA_in, QB_in, certified_w_min=None):
    """
    Exact two-port static response using real symmetrized spectral moments
    m_{k,ij} = Re <0| Q_{i,c} R^k Q_{j,c} |0>.
    Independently cross-checks chi_{BB}''(0) via state-vector RS recursion on
    directional perturbations s QA + t QB (not via the M1 M2 - W2 identity).
    """
    H = 0.5 * (H0 + H0.conj().T)
    evs, vecs = np.linalg.eigh(H)
    g0 = vecs[:, 0]
    dE = evs - evs[0]
    positive_gap_check(evs)
    QA = 0.5 * (QA_in + QA_in.conj().T)
    QB = 0.5 * (QB_in + QB_in.conj().T)
    QA = QA - np.real(np.vdot(g0, QA @ g0)) * np.eye(H.shape[0])
    QB = QB - np.real(np.vdot(g0, QB @ g0)) * np.eye(H.shape[0])
    R = np.zeros_like(H, dtype=complex)
    for n in range(1, len(evs)):
        R += np.outer(vecs[:, n], vecs[:, n].conj()) / dE[n]

    qA = QA @ g0
    qB = QB @ g0
    m1_AA = float(np.real(np.vdot(qA, R @ qA)))
    m1_BB = float(np.real(np.vdot(qB, R @ qB)))
    m1_AB = float(np.real(np.vdot(qA, R @ qB)))
    m2_AA = float(np.real(np.vdot(qA, R @ R @ qA)))
    m2_BB = float(np.real(np.vdot(qB, R @ R @ qB)))
    m2_AB = float(np.real(np.vdot(qA, R @ R @ qB)))

    psi_AA = QA @ (R @ qA)
    psi_BB = QB @ (R @ qB)
    psi_AB = QA @ (R @ qB) + QB @ (R @ qA)

    W2_AA = float(np.real(np.vdot(psi_AA, R @ psi_AA)))
    W2_BB = float(np.real(np.vdot(psi_BB, R @ psi_BB)))
    W2_AB = float(np.real(np.vdot(psi_AB, R @ psi_AB)))
    cross_term = float(np.real(np.vdot(psi_AA, R @ psi_BB)))

    D_AB = 4.0 * (m1_AA * m2_BB + m1_BB * m2_AA + 4.0 * m1_AB * m2_AB)
    chi_BB_pp = -D_AB + 4.0 * W2_AB + 8.0 * cross_term
    unnorm_lhs = chi_BB_pp + D_AB + 8.0 * np.sqrt(max(0.0, W2_AA * W2_BB))

    # Fully independent state-vector RS recursion for E^{(4)}(s, t)
    _, e4_pp = rs4_state_vector(H, QA + QB)
    _, e4_pm = rs4_state_vector(H, QA - QB)
    _, e4_10 = rs4_state_vector(H, QA)
    _, e4_01 = rs4_state_vector(H, QB)
    c22 = 0.5 * (e4_pp + e4_pm - 2.0 * e4_10 - 2.0 * e4_01)
    chi_BB_pp_indep = -4.0 * c22

    # A computed eigengap is only an estimate unless separate evidence is checked.
    w_use, frequency_evidence = select_frequency(H, evs, [QA_in, QB_in], certified_w_min)
    D_cs = (8.0 / w_use) * (m1_AA * m1_BB + 2.0 * abs(m1_AB) * np.sqrt(m1_AA * m1_BB))
    lam_p = m1_AA * m1_BB + 2.0 * m1_AB ** 2 + 3.0 * abs(m1_AB) * np.sqrt(m1_AA * m1_BB)
    lam_m = m1_AA * m1_BB + 2.0 * m1_AB ** 2 - 3.0 * abs(m1_AB) * np.sqrt(m1_AA * m1_BB)
    D_mat = (4.0 / w_use) * (lam_p + max(0.0, lam_m))

    return {
        "m1": [m1_AA, m1_BB, m1_AB],
        "m2": [m2_AA, m2_BB, m2_AB],
        "D_AB": D_AB,
        "chi_BB_pp": chi_BB_pp,
        "chi_BB_pp_indep": chi_BB_pp_indep,
        "unnorm_lhs": unnorm_lhs,
        "D_cs": D_cs,
        "D_mat": D_mat,
        "frequency_evidence": frequency_evidence,
        "Delta_dark": unnorm_lhs / D_AB if D_AB > 0 else None,
        "S_AB": chi_BB_pp / D_AB if D_AB > 0 else None,
    }


def main():
    os.makedirs("results", exist_ok=True)
    out = {}

    print("=== 1. Single-port V-system, Krylov sector & weak-line threshold regression ===")
    H_V = np.diag([0.0, 1.0, 2.5])
    Q_V = np.array([[0.0, 1.0, 0.7], [1.0, 0.0, 0.0], [0.7, 0.0, 0.0]])
    rV = exact_single_port_rs4(H_V, Q_V)
    assert abs(rV["S"] + 1.0) < 1e-14
    assert abs(rV["S_floor"] - (-1.0784 / 1.196)) < 1e-14
    print(f"3-level V-system: S={rV['S']:+.8f}, S_floor={rV['S_floor']:+.8f}")

    # Regression test: weak transition with weight 1e-26 (below naive 1e-24 cutoff)
    H_weak = np.diag([0.0, 1e-28, 1.0])
    Q_weak = np.array([[0.0, 1e-13, 1.0], [1e-13, 0.0, 0.0], [1.0, 0.0, 0.0]])
    rW = exact_single_port_rs4(H_weak, Q_weak)
    assert rW["S_floor"] >= -1.0 - 1e-12, f"False violation on weak line: {rW['S_floor']}"
    assert abs(rW["S_floor"] - (-100.0 / 101.0)) < 1e-12
    print(f"Weak-line regression (w1=1e-28, g1=1e-13): S_floor={rW['S_floor']:+.6f} (approximately -100/101={-100/101:+.6f})")

    # Degenerate star Krylov invariant-sector check
    H_star = np.diag([0.0, 1.0, 1.0])
    Q_star = np.array([[0.0, 0.6, 0.8], [0.6, 0.0, 0.0], [0.8, 0.0, 0.0]])
    rS = exact_single_port_rs4(H_star, Q_star)
    e_vec = Q_star[:, 0] / np.linalg.norm(Q_star[:, 0])
    leak = float(np.linalg.norm(Q_star @ e_vec - np.vdot(np.array([1, 0, 0]), Q_star @ e_vec) * np.array([1, 0, 0])))
    assert abs(rS["S_floor"] + 1.0) < 1e-14 and leak < 1e-15
    print(f"Degenerate star: S_floor={rS['S_floor']:+.8f}, Krylov leakage={leak:.2e}")

    print("\n=== 2. Complex Hermitian two-port Pauli example, negative D_AB & Remark 7 ===")
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    H_spin = np.diag([0.0, 1.0])
    # Verify exact unsymmetrized moment <0|sx R sy|0> = +i/w for H0 = diag(0, 1)
    R_spin = np.diag([0.0, 1.0])
    unsym_m1 = complex(np.vdot(sx @ np.array([1, 0]), R_spin @ (sy @ np.array([1, 0]))))
    assert abs(unsym_m1 - 1j) < 1e-15
    res_cx = two_port_exact_corrected(H_spin, sx, sy)
    assert abs(res_cx["chi_BB_pp"] + 8.0) < 1e-14 and abs(res_cx["unnorm_lhs"]) < 1e-14
    print(f"Pauli (sx, sy): unsym <0|sx R sy|0>={unsym_m1}, m1_AB={res_cx['m1'][2]:.1f}, chi_BB''={res_cx['chi_BB_pp']:+.6f}")

    H_neg = np.diag([0.0, 1.0, 100.0])
    qA_neg = np.array([[0, 1, 20], [1, 0, 0], [20, 0, 0]], dtype=float)
    qB_neg = np.array([[0, -1, 20], [-1, 0, 0], [20, 0, 0]], dtype=float)
    res_neg = two_port_exact_corrected(H_neg, qA_neg, qB_neg)
    assert abs(res_neg["D_AB"] + 4.48) < 1e-12 and abs(res_neg["unnorm_lhs"]) < 1e-12
    print(f"Real-moment negative D_AB: D_AB={res_neg['D_AB']:+.6f}, unnorm_lhs={res_neg['unnorm_lhs']:.2e}")

    I2 = np.eye(2)
    n_op = np.diag([0.0, 1.0])
    H_2spin = 1.5 * (np.kron(n_op, I2) + np.kron(I2, n_op))
    QA_45 = (np.kron(sx, I2) + np.kron(I2, sx)) / np.sqrt(2.0)
    QB_45 = (-np.kron(sx, I2) + np.kron(I2, sx)) / np.sqrt(2.0)
    r7_free = two_port_exact_corrected(H_2spin, QA_45, QB_45)
    r7_int = two_port_exact_corrected(H_2spin + 0.5 * np.kron(n_op, n_op), QA_45, QB_45)
    assert abs(r7_free["S_AB"] + 1.5) < 1e-14 and abs(r7_int["S_AB"] + 10.0 / 7.0) < 1e-14
    print(f"Remark 7 (w=1.5): free S_AB={r7_free['S_AB']:+.6f}, J_zz=0.5 S_AB={r7_int['S_AB']:+.6f}, Delta_dark={r7_int['Delta_dark']:.2e}")

    print("\n=== 3. 500 random complex Hermitian two-port systems (independent state-vector RS) ===")
    rng = np.random.default_rng(20261212)
    max_disc = 0.0
    viol_dark = viol_cs = viol_mat = 0
    for _ in range(500):
        dim = int(rng.integers(3, 8))
        gaps = np.cumsum(rng.uniform(0.3, 3.0, size=dim - 1))
        H = np.diag(np.concatenate([[0.0], gaps]))
        A = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
        B = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
        r = two_port_exact_corrected(H, A + A.conj().T, B + B.conj().T)
        scale = max(1.0, abs(r["chi_BB_pp"]), abs(r["D_AB"]))
        max_disc = max(max_disc, abs(r["chi_BB_pp"] - r["chi_BB_pp_indep"]) / scale)
        if r["unnorm_lhs"] < -1e-11 * scale:
            viol_dark += 1
        if r["D_AB"] > r["D_cs"] * (1.0 + 1e-12):
            viol_cs += 1
        if r["D_AB"] > r["D_mat"] * (1.0 + 1e-12):
            viol_mat += 1
    assert max_disc < 1e-12 and viol_dark == 0 and viol_cs == 0 and viol_mat == 0
    print(f"500 complex two-port trials: max normalized state-vector diff={max_disc:.3e}, violations=0")

    print("\n=== 4. Matrix-bound optimality construction (a=b=1, w_min=1) ===")
    # For normalized m1 = [[1, r], [r, 1]], w_min = 1:
    # - For 0 <= r <= 0.5: lam_- >= 0, optimal m2 = m1 (all spectral weight at w = 1).
    # - For 0.5 < r < 1: lam_- < 0, optimal X = m1^{-1/2} m2 m1^{-1/2} projects onto v_+ (the eigenvector of m1^{1/2} L m1^{1/2} with eigenvalue lam_+),
    #   leaving the v_- component at w_hi -> infinity (here w_hi = 1e7).
    opt_rows = []
    for r_val in [0.0, (np.sqrt(3.0) - 1.0) / 2.0, 0.5, 0.75, 1.0]:
        lp = 1.0 + 2.0 * r_val ** 2 + 3.0 * r_val
        lm = 1.0 + 2.0 * r_val ** 2 - 3.0 * r_val
        D_mat = 4.0 * (lp + max(0.0, lm))
        D_cs = 8.0 * (1.0 + 2.0 * r_val)
        if r_val <= 0.5 or r_val == 1.0:
            # Realize m2 = m1 at w=1 using 2 degenerate modes at w=1
            m1_mat = np.array([[1.0, r_val], [r_val, 1.0]])
            D_realized = 4.0 * (m1_mat[0, 0] * m1_mat[1, 1] * 2.0 + 4.0 * m1_mat[0, 1] ** 2)
        else:
            # Put v_+ spectral component at w = 1, v_- spectral component at w_hi = 1e7
            # Since m1 = [[1, r], [r, 1]], eigenvectors of m1^{1/2} L m1^{1/2} are (1,1)/sqrt(2) [lam_+] and (1,-1)/sqrt(2) [lam_-]!
            # So mode 1 at w=1 has qA=qB=sqrt((1+r)/2), mode 2 at w_hi has qA=-qB=sqrt(w_hi*(1-r)/2).
            w_hi = 1e7
            m2_AA = 0.5 * (1.0 + r_val) / 1.0 + 0.5 * (1.0 - r_val) / w_hi
            m2_BB = m2_AA
            m2_AB = 0.5 * (1.0 + r_val) / 1.0 - 0.5 * (1.0 - r_val) / w_hi
            D_realized = 4.0 * (1.0 * m2_BB + 1.0 * m2_AA + 4.0 * r_val * m2_AB)
        assert abs(D_realized - D_mat) < 1e-5, f"Optimality mismatch at r={r_val}"
        red_pct = 100.0 * (D_cs - D_mat) / D_cs
        opt_rows.append({"r": r_val, "D_mat": D_mat, "D_realized": D_realized, "D_cs": D_cs, "reduction_pct": red_pct})
        print(f"  r={r_val:.6f}: D_mat={D_mat:.6f}, D_realized={D_realized:.7f}, reduction vs CS={red_pct:.4f}%")

    print("\n=== 5. 5,000 random two-port spectra audit ===")
    max_ratio_mat = max_improv = 0.0
    viol_5k = 0
    for _ in range(5000):
        K = int(rng.integers(2, 10))
        w_spec = np.sort(rng.uniform(0.5, 10.0, size=K))
        w_min = w_spec[0]
        qA = rng.normal(size=K)
        qB = rng.normal(size=K)
        if rng.random() < 0.5:
            rho = rng.uniform(-0.98, 0.98)
            qB = rho * qA + np.sqrt(1 - rho ** 2) * qB
        m1_AA = float(np.sum(qA ** 2 / w_spec))
        m1_BB = float(np.sum(qB ** 2 / w_spec))
        m1_AB = float(np.sum(qA * qB / w_spec))
        m2_AA = float(np.sum(qA ** 2 / w_spec ** 2))
        m2_BB = float(np.sum(qB ** 2 / w_spec ** 2))
        m2_AB = float(np.sum(qA * qB / w_spec ** 2))
        D_AB = 4.0 * (m1_AA * m2_BB + m1_BB * m2_AA + 4.0 * m1_AB * m2_AB)
        D_cs = (8.0 / w_min) * (m1_AA * m1_BB + 2.0 * abs(m1_AB) * np.sqrt(m1_AA * m1_BB))
        lp = m1_AA * m1_BB + 2.0 * m1_AB ** 2 + 3.0 * abs(m1_AB) * np.sqrt(m1_AA * m1_BB)
        lm = m1_AA * m1_BB + 2.0 * m1_AB ** 2 - 3.0 * abs(m1_AB) * np.sqrt(m1_AA * m1_BB)
        D_mat = (4.0 / w_min) * (lp + max(0.0, lm))
        if D_AB > D_mat * (1.0 + 1e-12):
            viol_5k += 1
        max_ratio_mat = max(max_ratio_mat, D_AB / D_mat)
        max_improv = max(max_improv, (D_cs - D_mat) / D_cs)
    assert viol_5k == 0
    print(f"5,000 spectra: violations=0, max(D_AB/D_mat)={max_ratio_mat:.6f}, max reduction={100*max_improv:.4f}%")

    out = {
        "v_system": rV,
        "weak_line_regression": rW,
        "krylov_star_leakage": leak,
        "pauli_twoport": res_cx,
        "negative_DAB_example": res_neg,
        "remark7_free": r7_free,
        "remark7_int": r7_int,
        "complex_500_max_diff": max_disc,
        "matrix_optimality_table": opt_rows,
        "spectra_5000": {"violations": viol_5k, "max_ratio_mat": max_ratio_mat, "max_reduction_pct": 100 * max_improv},
    }
    with open("results/replay_01_results.json", "w") as f:
        json.dump(out, f, indent=2)
    print("Saved results/replay_01_results.json")


if __name__ == "__main__":
    main()
