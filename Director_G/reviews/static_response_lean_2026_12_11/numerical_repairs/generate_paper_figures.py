#!/usr/bin/env python3
"""
Portable figure generator for:
"What does static response curvature establish about a quantum system?"

Reads directly from saved numerical artifacts in results/ produced by
replay_02_thermal_disproof.py and replay_04_finite_bias_noise_and_inference.py
(zero duplicated simulation logic; exact 2,000-trial consistency with Table 2).

Usage:
  python3 generate_paper_figures.py [--results results] [--outdir .]
"""
import argparse
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 9.5,
    "axes.titlesize": 10.0,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})


def make_fig1(res2, out_dir):
    d = res2["fig1_data"]
    betas_A = np.array(d["betas_A"])
    S_4lvl_A = np.array(d["S_4lvl_A"])
    betas_B = np.array(d["betas_B"])
    S_4lvl_B = np.array(d["S_4lvl_B"])
    asymp_B = np.array(d["asymp_B"])

    b_smooth = np.linspace(0.2, 10.0, 200)
    x_s = 0.5 * b_smooth
    S_spin = (x_s / np.cosh(x_s) ** 2 - np.tanh(x_s)) / (np.tanh(x_s) ** 2)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.95))

    ax1.axhline(-1.0, color="#666666", ls=":", lw=1.0, label="Ground-state floor ($-1$)")
    ax1.plot(b_smooth, S_spin, color="#1f4e79", lw=1.8, label=r"Transverse 2-level spin $\mathcal{S}_{\mathrm{spin}}(\beta)$")
    ax1.plot(betas_A, S_4lvl_A, color="#a61c1c", ls="--", marker="o", ms=3.5, lw=1.4,
             label=r"4-level $P_\lambda Q_c P_\lambda=0$ ($E=[0,1,2,10]$)")
    ax1.set_xlabel(r"Inverse temperature $\beta E_1$ (or $\beta\omega$)")
    ax1.set_ylabel(r"Curvature ratio $\mathcal{S}_{\mathrm{Kubo}}(\beta)$")
    ax1.set_title("A  Thermal curvature vs. $-1$ floor", loc="left", fontweight="bold")
    ax1.set_ylim(-1.08, 0.05)
    ax1.legend(frameon=False, loc="upper right", fontsize=7.4)

    ax2.axhline(0.0, color="#666666", ls=":", lw=1.0)
    ax2.plot(betas_B, (S_4lvl_B + 1.0) * 1e4, color="#a61c1c", lw=1.8,
             label=r"Exact 65-digit $\mathcal{S}_{\mathrm{Kubo}}(\beta)+1$")
    ax2.fill_between(betas_B, (S_4lvl_B + 1.0) * 1e4, 0.0, where=(S_4lvl_B + 1.0) < 0,
                     color="#a61c1c", alpha=0.14)
    ax2.plot(betas_B, asymp_B * 1e4, color="#2b6e3f", ls="--", lw=1.5,
             label=r"Leading asymptote $-C e^{-\beta E_1}$")
    ax2.set_xlabel(r"Inverse temperature $\beta E_1$")
    ax2.set_ylabel(r"$(\mathcal{S}_{\mathrm{Kubo}}(\beta) + 1) \times 10^4$")
    ax2.set_title("B  Zero-Curie violation below $-1$", loc="left", fontweight="bold")
    ax2.set_ylim(-16.0, 8.0)
    ax2.legend(frameon=False, loc="lower right", fontsize=7.6)

    fig.tight_layout(w_pad=2.0)
    out_path = os.path.join(out_dir, "fig1_thermal_disproof.pdf")
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")


def make_fig2(res4, out_dir):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.3, 3.25), gridspec_kw={"width_ratios": [1.0, 1.22]})

    # Panel A: Uncalibrated kurtosis regimes (open interval (4,5); horizontal reference line for T=0 mimic)
    a_grid = np.linspace(0.05, 5.0, 200)
    K_kerr = 5.0 * (2.0 + a_grid) / (1.0 + a_grid)
    ax1.axhspan(4.0, 5.0, color="#1f4e79", alpha=0.14,
                label=r"Transverse spin thermal band $(4,5)$")
    ax1.axhline(5.0, color="#1f4e79", ls="--", lw=1.2, label=r"Monochromatic $W_2=0$ floor ($\mathcal{K}=5$)")
    ax1.axhline(4.18916, color="#d95f02", ls="-.", lw=1.2,
                label=r"$T=0$ 3-level mimic ($\mathcal{K}=4.189$, non-Kerr)")
    ax1.plot(a_grid, K_kerr, color="#8c1d18", lw=1.9, label=r"Positive Kerr $5(2\omega+\alpha)/(\omega+\alpha)$")
    pts_a = np.array([0.1, 1.0, 5.0])
    ax1.scatter(pts_a, 5.0 * (2.0 + pts_a) / (1.0 + pts_a), color="#8c1d18", s=24, zorder=4)
    ax1.set_xlabel(r"Positive Kerr anharmonicity $\alpha/\omega$")
    ax1.set_ylabel(r"Kurtosis ratio $\mathcal{K} = \chi(0)\chi^{(4)}(0)/(\chi''(0))^2$")
    ax1.set_title("A  Uncalibrated kurtosis regimes", loc="left", fontweight="bold")
    ax1.set_ylim(3.5, 10.6)
    ax1.set_xlim(-0.15, 5.2)
    ax1.legend(frameon=False, loc="upper right", fontsize=7.0)

    # Panel B: Directly read from replay_04_results.json (2,000 trials, exact match to Table 2)
    p_full = res4["power_audit"]["full_1.00"]["models"]
    p_red = res4["power_audit"]["reduced_0.41"]["models"]
    order = [
        ("T=0 transverse spin", "2-level spin\n($T=0$ null)"),
        ("2-spin exact alias", "2-spin exact\nalias"),
        ("Harmonic oscillator", "Harmonic osc.\n($p=0$ boundary)"),
        ("Weak Kerr (a=0.1w)", "Weak Kerr\n($\\alpha=0.1\\omega$)"),
        ("3-level V-system", "3-level V\n($\\omega=1,2.5$)"),
        ("Strong Kerr (a=w)", "Strong Kerr\n($\\alpha=\\omega$)"),
        ("Thermal spin (bw=2)", "Thermal spin\n($\\beta\\omega=2$)"),
    ]
    labels = [lbl for _, lbl in order]
    rej_full = [p_full[k]["rej_T_pct"] for k, _ in order]
    rej_red = [p_red[k]["rej_T_pct"] for k, _ in order]

    y_pos = np.arange(len(labels))
    bar_h = 0.36
    ax2.axvline(5.0, color="#666666", ls=":", lw=1.1, label="Nominal 5% FPR")
    ax2.barh(y_pos + bar_h / 2, rej_full, height=bar_h, color="#1f4e79",
             label=r"Full physical drive ($E_{\max}/\omega_{\min}=1.0$)")
    ax2.barh(y_pos - bar_h / 2, rej_red, height=bar_h, color="#c97a2b", alpha=0.85,
             label=r"Reduced drive ($E_{\max}/\omega_{\min}=0.41$)")
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels, fontsize=7.6)
    ax2.set_xlabel(r"Rejection rate ($T_{\mathrm{res}} > \chi^2_{19,0.95}$, %, 2,000 trials)")
    ax2.set_xlim(0, 108)
    ax2.set_title("B  Lack-of-fit power ($10^{-3}$ noise)", loc="left", fontweight="bold")
    ax2.legend(frameon=False, loc="lower right", fontsize=7.0)

    fig.tight_layout(w_pad=1.8)
    out_path = os.path.join(out_dir, "fig2_diagnostics_and_aliases.pdf")
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate manuscript PDF figures from saved replay results.")
    parser.add_argument("--results", default="results", help="Directory containing replay_02_results.json and replay_04_results.json.")
    parser.add_argument("--outdir", default=".", help="Output directory for PDF figures.")
    args = parser.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    with open(os.path.join(args.results, "replay_02_results.json")) as f:
        res2 = json.load(f)
    with open(os.path.join(args.results, "replay_04_results.json")) as f:
        res4 = json.load(f)
    make_fig1(res2, args.outdir)
    make_fig2(res4, args.outdir)


if __name__ == "__main__":
    main()
