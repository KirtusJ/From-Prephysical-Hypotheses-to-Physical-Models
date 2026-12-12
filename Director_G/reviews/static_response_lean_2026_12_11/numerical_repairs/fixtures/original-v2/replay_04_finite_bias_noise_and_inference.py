#!/usr/bin/env python3
"""
Replay 04: Finite-bias secant vs symmetric-difference estimators, perturbative K
truncation bias vs singular-ratio noise, compact p in [0, 1] spin-shape
parameterization (resolving min vs inf and overflow at g=1e160), permanent
harmonic-oscillator negative control, exact Clopper-Pearson 95% binomial CIs,
and raw trial-level storage for unified figure generation.

Saves:
  - results/replay_04_results.json
  - results/table2_raw_trials.npz
"""
import json
import os
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, beta as beta_dist


def exact_gs_response(H0, Q, E_arr):
    out = np.empty(len(E_arr), dtype=float)
    for idx, E in enumerate(E_arr):
        _, vecs = eigh(H0 - E * Q, subset_by_index=[0, 0])
        g0 = vecs[:, 0]
        out[idx] = float(np.real(np.vdot(g0, Q @ g0)))
    return out


def build_models(E_arr):
    """Evaluate exact static response <Q>(E) for 7 physical benchmarks (incl. harmonic)."""
    E = np.asarray(E_arr, dtype=float)
    s = np.sqrt(1.0 + 4.0 * E * E)
    y_spin = 2.0 * E / s
    y_th = y_spin * np.tanh(s)
    y_alias = 7.0 * E / s
    y_harm = 2.0 * E  # Exact harmonic oscillator linear response

    H_V = np.diag([0.0, 1.0, 2.5])
    Q_V = np.array([[0.0, 1.0, 0.7], [1.0, 0.0, 0.0], [0.7, 0.0, 0.0]])
    y_V = exact_gs_response(H_V, Q_V, E)

    def kerr_resp(alpha, N=30):
        n = np.arange(N, dtype=float)
        H = np.diag(n + 0.5 * alpha * n * (n - 1.0))
        a = np.diag(np.sqrt(np.arange(1, N, dtype=float)), k=1)
        Q = (a + a.T) / np.sqrt(2.0)
        return exact_gs_response(H, Q, E)

    return {
        "T=0 transverse spin": y_spin,
        "2-spin exact alias": y_alias,
        "Harmonic oscillator": y_harm,
        "Weak Kerr (a=0.1w)": kerr_resp(0.1),
        "3-level V-system": y_V,
        "Strong Kerr (a=w)": kerr_resp(1.0),
        "Thermal spin (bw=2)": y_th,
    }


def fit_K_odd_poly(E_app, y_meas, deg=5, rel_tol=1e-12):
    E_scale = np.max(np.abs(E_app))
    u = E_app / E_scale
    y_scale = np.max(np.abs(y_meas))
    y = y_meas / y_scale
    powers = list(range(1, deg + 1, 2))
    X = np.column_stack([u ** p for p in powers])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    a1, a3, a5 = coef[0], coef[1], coef[2]
    if abs(a3) < rel_tol * max(abs(a1), 1e-300):
        return np.nan
    return (10.0 / 3.0) * a1 * a5 / (a3 ** 2)


def _basis_fp(u, p):
    """Compact spin-shape family f_p(u) = u / sqrt(1 - p + p u^2) on p in [0, 1]."""
    if p >= 1.0:
        return np.sign(u)
    return u / np.sqrt((1.0 - p) + p * (u * u))


def spin_shape_fit_compact(E_app, y_meas):
    """
    Strictly (alpha, beta)-invariant compact spin-shape fit over p in [0, 1].
    Normalizes BOTH u = E_app / max(|E_app|) AND y_normed = y_meas / max(|y_meas|)
    to prevent overflow at arbitrary readout gain (e.g. alpha = 1e160) and attain
    exact minima on the compact closure [0, 1] (p=0 linear, p=1 saturated).
    Returns (delta_spin, rss, p_hat, regime).
    """
    E_scale = float(np.max(np.abs(E_app)))
    u = np.asarray(E_app, dtype=float) / E_scale
    y_raw = np.asarray(y_meas, dtype=float)
    y_scale = float(np.max(np.abs(y_raw)))
    if y_scale == 0.0:
        return 0.0, 0.0, 0.0, "linear_boundary"
    y = y_raw / y_scale
    y_l2 = float(np.linalg.norm(y))

    def obj(p):
        v = _basis_fp(u, p)
        a = float(np.dot(v, y) / np.dot(v, v))
        return float(np.linalg.norm(y - a * v))

    # Coarse grid covering linear boundary, interior, and extreme saturation (1 - p down to 1e-14)
    grid = np.concatenate([
        np.linspace(0.0, 0.99, 100),
        1.0 - np.geomspace(1e-2, 1e-14, 25),
        [1.0],
    ])
    vals = [obj(p) for p in grid]
    idx_best = int(np.argmin(vals))
    lo = float(grid[max(0, idx_best - 1)])
    hi = float(grid[min(len(grid) - 1, idx_best + 1)])
    res = minimize_scalar(obj, bounds=(lo, hi), method="bounded", options={"xatol": 1e-13})
    p_cand = [0.0, 1.0, float(grid[idx_best]), float(res.x)]
    p_opt = min(p_cand, key=obj)
    err_normed = obj(p_opt)
    delta = err_normed / y_l2
    rss = (err_normed * y_scale) ** 2
    if p_opt <= 1e-9:
        regime = "linear_boundary"
    elif p_opt >= 1.0 - 1e-9:
        regime = "saturated_boundary"
    else:
        regime = "interior_spin"
    return delta, rss, p_opt, regime


def clopper_pearson_95(k, n):
    lo = 0.0 if k == 0 else float(beta_dist.ppf(0.025, k, n - k + 1))
    hi = 1.0 if k == n else float(beta_dist.ppf(0.975, k + 1, n - k))
    return 100.0 * lo, 100.0 * hi


def main():
    os.makedirs("results", exist_ok=True)
    print("=== 1. Secant attenuation & tilted-port symmetric-difference check ===")
    for r in [0.10, 0.20]:
        u = 2.0 * r
        ratio = (1.0 - (1.0 + u * u) ** (-1.5)) / (1.5 * u * u)
        print(f"  E/w={r:.2f}: attenuation = {100*(1-ratio):.3f}%")

    def chi_tilted(E):
        s = np.sqrt((1.0 - 0.6 * E) ** 2 + 4.0 * E * E)
        return 2.0 / (s ** 3)
    chi0_t = chi_tilted(0.0)
    sym_1e3 = (chi_tilted(1e-3) + chi_tilted(-1e-3) - 2.0 * chi0_t) / (1e-6)
    assert abs(sym_1e3 - (-15.36)) < 1e-4
    print(f"  Tilted port (qz=0.3) symmetric est at E=1e-3: {sym_1e3:+.6f} (exact -15.36)")

    print("\n=== 2. Compact spin_shape_fit_compact regression (q=0, 4, 1e8, 1e12 & gain=1e160) ===")
    u_test = np.linspace(-1.0, 1.0, 21)
    for q_val in [0.0, 4.0, 1e8, 1e12]:
        y_q = u_test / np.sqrt(1.0 + q_val * u_test ** 2)
        d_q, _, p_q, reg_q = spin_shape_fit_compact(u_test, y_q)
        assert d_q < 1e-11, f"Compact fit failed at q={q_val}: delta={d_q}"
        print(f"  Exact spin q={q_val:<6g}: delta={d_q:.3e}, p_hat={p_q:.10f}, regime={reg_q}")

    # Extreme coordinate and readout gain invariance (including alpha = 1e160 overflow check)
    y_base = 2.0 * u_test / np.sqrt(1.0 + 4.0 * u_test ** 2)
    for scale_b, scale_a in [(1e-5, 3.7), (1.0, 1e160), (1e5, 1e-160)]:
        d_s, *_ = spin_shape_fit_compact(scale_b * u_test, scale_a * y_base)
        assert np.isfinite(d_s) and d_s < 1e-12
        print(f"  Scale test (beta={scale_b:.0e}, alpha={scale_a:.1e}): delta={d_s:.3e}")

    print("\n=== 3. Perturbative K: truncation bias & 500-trial MC (1e-4 noise) ===")
    u_cheb = np.cos(np.pi * np.arange(21) / 20.0)
    E_cheb = 0.20 * u_cheb
    mods_cheb = build_models(E_cheb)
    true_K = {
        "T=0 transverse spin": 5.0,
        "Thermal spin (bw=2)": 4.189158,
        "3-level V-system": 5.151684,
        "Strong Kerr (a=w)": 7.5,
        "Weak Kerr (a=0.1w)": 9.545455,
    }
    trunc_bias = {}
    for name in true_K:
        k5 = fit_K_odd_poly(E_cheb, mods_cheb[name], deg=5)
        k7 = fit_K_odd_poly(E_cheb, mods_cheb[name], deg=7)
        trunc_bias[name] = {"exact": true_K[name], "deg5": k5, "deg7": k7}
        print(f"  {name:22s}: exact={true_K[name]:6.3f}, deg5={k5:6.3f}, deg7={k7:6.3f}")

    rng = np.random.default_rng(2804)
    mc_k_out = {}
    for deg in [5, 7]:
        ests = {}
        for name in true_K:
            y0 = mods_cheb[name]
            sig = 1e-4 * np.max(np.abs(y0))
            ests[name] = np.array([fit_K_odd_poly(E_cheb, y0 + rng.normal(0.0, sig, len(y0)), deg=deg) for _ in range(500)])
        pairs = [
            ("Strong Kerr (a=w)", "T=0 transverse spin"),
            ("Weak Kerr (a=0.1w)", "T=0 transverse spin"),
            ("T=0 transverse spin", "Thermal spin (bw=2)"),
            ("3-level V-system", "T=0 transverse spin"),
        ]
        mc_k_out[f"deg{deg}"] = {f"{a} > {b}": 100.0 * float(np.mean(ests[a] > ests[b])) for a, b in pairs}
        print(f"  500-trial MC (deg={deg}): {mc_k_out[f'deg{deg}']}")

    print("\n=== 4. Compact delta_spin & Noise-standardized T_res (5,000 null / 2,000 test trials) ===")
    u_unif = np.linspace(-1.0, 1.0, 21)
    T_crit = float(chi2.ppf(0.95, df=19))
    raw_npz = {}
    power_out = {}

    for dkey, drive in [("full_1.00", 1.00), ("reduced_0.41", 0.41)]:
        print(f"\n  --- Drive {dkey} (E_max/w_min={drive:.2f}) ---")
        E_phys = drive * u_unif
        mods = build_models(E_phys)
        y_null = mods["T=0 transverse spin"]
        sig_null = 1e-3 * np.max(np.abs(y_null))
        null_deltas = np.empty(5000)
        for i in range(5000):
            null_deltas[i], *_ = spin_shape_fit_compact(E_phys, y_null + rng.normal(0.0, sig_null, len(y_null)))
        delta_crit = float(np.quantile(null_deltas, 0.95))
        power_out[dkey] = {"drive": drive, "delta_crit": delta_crit, "T_crit": T_crit, "models": {}}

        n_test = 2000
        for name, y0 in mods.items():
            clean_d, _, clean_p, clean_reg = spin_shape_fit_compact(E_phys, y0)
            sig = 1e-3 * np.max(np.abs(y0))
            ds = np.empty(n_test)
            Ts = np.empty(n_test)
            for i in range(n_test):
                d_val, rss, *_ = spin_shape_fit_compact(E_phys, y0 + rng.normal(0.0, sig, len(y0)))
                ds[i] = d_val
                Ts[i] = rss / (sig ** 2)
            k_d = int(np.sum(ds > delta_crit))
            k_T = int(np.sum(Ts > T_crit))
            ci_d = clopper_pearson_95(k_d, n_test)
            ci_T = clopper_pearson_95(k_T, n_test)
            q25, q50, q75 = [float(x) for x in np.quantile(ds, [0.25, 0.50, 0.75])]
            power_out[dkey]["models"][name] = {
                "clean_delta": clean_d,
                "clean_p": clean_p,
                "clean_regime": clean_reg,
                "median_delta": q50,
                "iqr_delta": [q25, q75],
                "rej_delta_pct": 100.0 * k_d / n_test,
                "rej_delta_ci95": list(ci_d),
                "rej_T_pct": 100.0 * k_T / n_test,
                "rej_T_ci95": list(ci_T),
            }
            safe_k = f"{dkey}__{name.replace(' ', '_').replace('=', '').replace('(', '').replace(')', '').replace('.', 'p')}"
            raw_npz[safe_k + "__delta"] = ds
            raw_npz[safe_k + "__Tres"] = Ts
            print(f"    {name:22s}: clean={clean_d:.5f} ({clean_reg[:6]}) | med={q50:.5f} | "
                  f"rej(d)={100*k_d/n_test:5.1f}% [{ci_d[0]:.1f},{ci_d[1]:.1f}] | "
                  f"rej(T)={100*k_T/n_test:5.1f}% [{ci_T[0]:.1f},{ci_T[1]:.1f}]")

    np.savez_compressed("results/table2_raw_trials.npz", **raw_npz)
    with open("results/replay_04_results.json", "w") as f:
        json.dump({"truncation_bias": trunc_bias, "mc_kurtosis": mc_k_out, "power_audit": power_out}, f, indent=2)
    print("\nSaved results/replay_04_results.json and results/table2_raw_trials.npz")


if __name__ == "__main__":
    main()
