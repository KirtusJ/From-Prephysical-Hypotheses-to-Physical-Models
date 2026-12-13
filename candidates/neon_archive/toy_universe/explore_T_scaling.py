"""Check T-scaling (T = 6..20) of supercritical Janus-S vs PH-S at L=8
for Rule 54R, Rule 22R, and linear control Rule 90R:
  - Solution count |Janus-S(T)| vs random-mixing baseline |G_L|^2 = 2209
  - Retrocausal TV distance TV(S_1 in Janus-S vs PH-S) and TV((S_0, S_1))
  - Initial pre-correlation pre1(d1) and pre1(ant)
  - Wing-0 record asymmetry U_past - U_fut at t=3, dt=2
"""
from __future__ import annotations

from collections import Counter
from explore_rules import make_f_table, step_slice
from explore_janus_scaling import is_independent_ring
from explore_records import mutual_info
from explore_asymmetry import record_metrics, tv_distance


def run_t_scaling(rule_id: int, label: str, L: int = 8, T_list=(6, 8, 10, 12, 14, 16, 18, 20)):
    table = make_f_table(rule_id)
    n = 1 << L
    indep = {x for x in range(n) if is_independent_ring(x, L)}
    T_max = max(T_list)

    # Precompute all PH-S trajectories up to T_max
    ph_s = []
    for s0 in indep:
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, T_max):
                seq.append(step_slice(seq[-2], seq[-1], L, table))
            ph_s.append(seq)

    ref_s1 = Counter(seq[1] for seq in ph_s)
    ph_m_p = record_metrics(ph_s, L, t=3, dt=-2)
    ph_m_f = record_metrics(ph_s, L, t=3, dt=+2)
    print(f"\n=== {label} L={L} (|PH-S|={len(ph_s)}, |G_L|^2={len(indep)**2}) ===")
    print(f"  PH-S ref at t=3,dt=2: U_past={ph_m_p['U']:.4f} U_fut={ph_m_f['U']:.4f} (diff={ph_m_p['U']-ph_m_f['U']:+.4f})")
    print(f"  {'T':>3} | {'|Janus-S|':>9} | {'ratio':>6} | {'TV(S1)':>7} | {'pre1_d1':>7} | {'U_past':>7} | {'U_fut':>7} | {'U_asym':>7}")
    for T in T_list:
        js = [seq[:T] for seq in ph_s if seq[T - 1] in indep]
        tv = tv_distance(Counter(seq[1] for seq in js), ref_s1)
        pre1 = mutual_info([((seq[1] >> i) & 1, (seq[1] >> ((i + 1) % L)) & 1) for seq in js for i in range(L)])
        mp = record_metrics(js, L, t=3, dt=-2)
        mf = record_metrics(js, L, t=3, dt=+2)
        ratio = len(js) / (len(indep) ** 2)
        print(
            f"  {T:3d} | {len(js):9d} | {ratio:6.3f} | {tv:7.4f} | {pre1:7.4f} | "
            f"{mp['U']:7.4f} | {mf['U']:7.4f} | {mp['U'] - mf['U']:+7.4f}"
        )


def main() -> None:
    run_t_scaling(7, "Rule 54R", L=8)
    run_t_scaling(5, "Rule 22R", L=8)
    run_t_scaling(9, "Rule 90R (linear)", L=8)


if __name__ == "__main__":
    main()
