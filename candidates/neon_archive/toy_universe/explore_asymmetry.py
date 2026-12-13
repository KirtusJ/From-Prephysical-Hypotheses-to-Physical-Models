"""Detailed exploration of internal record fidelity, Bayes accuracy lift,
uncertainty coefficient U(E|R), slice-entropy gradients, and retrocausal conspiracy
at L=8, T=10 across Rule 54R, Rule 22R, Rule 90R, and Rival DCA-54 / DCA-22.
"""
from __future__ import annotations

import math
from collections import Counter
from explore_rules import make_f_table, step_slice
from explore_janus_scaling import is_independent_ring
from explore_records import step_first_order, shannon_entropy, mutual_info, window3


def record_metrics(trajs: list[list[int]], L: int, t: int, dt: int) -> dict:
    """Compute exact H(E), H(E|R), I(R;E), U(E|R), Bayes accuracy, and lift over prior.
    R = 3-site symmetric window at (t, i), E = single bit at (t + dt, i).
    """
    pairs = [(window3(seq[t], i, L), (seq[t + dt] >> i) & 1) for seq in trajs for i in range(L)]
    n = len(pairs)
    ce = Counter(e for _, e in pairs)
    cr = Counter(r for r, _ in pairs)
    cre = Counter(pairs)
    he = shannon_entropy(ce)
    hr = shannon_entropy(cr)
    hre = shannon_entropy(cre)
    mi = hr + he - hre
    h_cond = hre - hr
    u = (mi / he) if he > 1e-15 else 0.0
    prior_acc = max(ce.values()) / n
    # Bayes accuracy: sum_r max_e count(r, e) / n
    bayes_correct = 0
    for r in cr:
        bayes_correct += max(cre[(r, 0)], cre[(r, 1)])
    bayes_acc = bayes_correct / n
    return {
        "H_E": he,
        "H_E_given_R": h_cond,
        "MI": mi,
        "U": u,
        "prior_acc": prior_acc,
        "bayes_acc": bayes_acc,
        "lift": bayes_acc - prior_acc,
    }


def tv_distance(c1: Counter, c2: Counter) -> float:
    n1 = sum(c1.values())
    n2 = sum(c2.values())
    keys = set(c1.keys()) | set(c2.keys())
    return 0.5 * sum(abs(c1[k] / n1 - c2[k] / n2) for k in keys)


def inspect_rule(rule_id: int, label: str, L: int = 8, T: int = 10) -> None:
    table = make_f_table(rule_id)
    n = 1 << L
    indep = {x for x in range(n) if is_independent_ring(x, L)}

    print(f"\n==================== {label} (L={L}, T={T}) ====================")
    # Build PH-0 (2^L = 256) and subsets
    ph_0 = []
    for s1 in range(n):
        seq = [0, s1]
        for _ in range(2, T):
            seq.append(step_slice(seq[-2], seq[-1], L, table))
        ph_0.append(seq)

    janus_0 = [seq for seq in ph_0 if seq[T - 1] == 0]
    janus_0_nt = [seq for seq in janus_0 if seq[1] != 0]
    ph_sub = [seq for seq in ph_0 if seq[1] in indep]
    janus_sub = [seq for seq in ph_sub if seq[T - 1] == 0 and seq[T - 2] in indep]

    # Supercritical S (|G_8| * 2^8 = 47 * 256 = 12032 trajectories -- fast!)
    ph_s = []
    for s0 in indep:
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, T):
                seq.append(step_slice(seq[-2], seq[-1], L, table))
            ph_s.append(seq)
    janus_s = [seq for seq in ph_s if seq[T - 1] in indep]

    # Rival DCA (first-order)
    dca = []
    for s0 in range(n):
        seq = [s0]
        for _ in range(1, T):
            seq.append(step_first_order(seq[-1], L, table))
        dca.append(seq)

    ensembles = [
        ("PH-0", ph_0, ph_0),
        ("Janus-0 (all)", janus_0, ph_0),
        ("PH-sub", ph_sub, ph_sub),
        ("Janus-sub", janus_sub, ph_sub),
        ("PH-S", ph_s, ph_s),
        ("Janus-S", janus_s, ph_s),
        ("Rival DCA", dca, dca),
    ]

    for name, trajs, ref_ph in ensembles:
        if len(trajs) <= 1:
            print(f"  {name:14s}: N={len(trajs)} (TRIVIAL/COLLAPSED)")
            continue
        h_slices = [shannon_entropy(Counter(seq[t] for seq in trajs)) for t in range(T)]
        dens = [sum(bin(seq[t]).count("1") for seq in trajs) / (len(trajs) * L) for t in range(T)]
        # Pre-correlation at t=1 (distance 1 and L//2)
        pre1_d1 = mutual_info([((seq[1] >> i) & 1, (seq[1] >> ((i + 1) % L)) & 1) for seq in trajs for i in range(L)])
        pre1_ant = mutual_info([((seq[1] >> i) & 1, (seq[1] >> ((i + L // 2) % L)) & 1) for seq in trajs for i in range(L)])
        # TV distance of S_1 marginal relative to matching PH reference
        tv_s1 = tv_distance(Counter(seq[1] for seq in trajs), Counter(seq[1] for seq in ref_ph))
        # Record fidelity at t=3, dt=2 (comparing t-2=1 vs t+2=5 — BOTH interior, non-zero!)
        m_past2 = record_metrics(trajs, L, t=3, dt=-2)
        m_fut2 = record_metrics(trajs, L, t=3, dt=+2)
        # Also at t=3, dt=1 (t-1=2 vs t+1=4)
        m_past1 = record_metrics(trajs, L, t=3, dt=-1)
        m_fut1 = record_metrics(trajs, L, t=3, dt=+1)
        print(f"  {name:14s} | N={len(trajs):5d} | TV(S1 vs PH)={tv_s1:.4f} | pre1(d1={pre1_d1:.4f}, ant={pre1_ant:.4f})")
        print(f"                 | H(S_t)=[{' '.join(f'{h:.2f}' for h in h_slices)}]")
        print(f"                 | rho(t)=[{' '.join(f'{d:.2f}' for d in dens)}]")
        print(
            f"                 | t=3,dt=1: H(E|R) past={m_past1['H_E_given_R']:.4f} fut={m_fut1['H_E_given_R']:.4f} "
            f"| U past={m_past1['U']:.4f} fut={m_fut1['U']:.4f} "
            f"| Acc past={m_past1['bayes_acc']:.4f}(+{m_past1['lift']:.4f}) fut={m_fut1['bayes_acc']:.4f}(+{m_fut1['lift']:.4f})"
        )
        print(
            f"                 | t=3,dt=2: H(E|R) past={m_past2['H_E_given_R']:.4f} fut={m_fut2['H_E_given_R']:.4f} "
            f"| U past={m_past2['U']:.4f} fut={m_fut2['U']:.4f} "
            f"| Acc past={m_past2['bayes_acc']:.4f}(+{m_past2['lift']:.4f}) fut={m_fut2['bayes_acc']:.4f}(+{m_fut2['lift']:.4f})"
        )


def main() -> None:
    inspect_rule(7, "Rule 54R / DCA-54", L=8, T=10)
    inspect_rule(5, "Rule 22R / DCA-22", L=8, T=10)
    inspect_rule(9, "Rule 90R / DCA-90 (linear)", L=8, T=10)


if __name__ == "__main__":
    main()
