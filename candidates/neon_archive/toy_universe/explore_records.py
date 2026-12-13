"""Exploratory measurement of internal record structure, slice-entropy profiles,
same-slice redundancy, past-vs-future record asymmetry, and retrocausal pre-correlation
across:
  - TLRU-bulk (free cylinder & closed torus)
  - TLRU-Janus (subcritical, critical, supercritical symmetric two-rim)
  - TLRU-PH (matching single-rim Past Hypothesis rivals)
  - DCA (first-order dissipative automaton rival with NO rim constraint)
"""
from __future__ import annotations

import math
from collections import Counter
from explore_rules import make_f_table, step_slice
from explore_janus_scaling import is_independent_ring


def step_first_order(curr: int, L: int, table: list[list[int]]) -> int:
    nxt = 0
    for i in range(L):
        l = (curr >> ((i - 1) % L)) & 1
        c = (curr >> i) & 1
        r = (curr >> ((i + 1) % L)) & 1
        if table[c][l + r]:
            nxt |= 1 << i
    return nxt


def shannon_entropy(counts: Counter) -> float:
    total = sum(counts.values())
    if total == 0:
        return 0.0
    h = 0.0
    for c in counts.values():
        if c > 0:
            p = c / total
            h -= p * math.log2(p)
    return h


def mutual_info(pairs: list[tuple[int, int]]) -> float:
    if not pairs:
        return 0.0
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    cxy = Counter(pairs)
    return shannon_entropy(cx) + shannon_entropy(cy) - shannon_entropy(cxy)


def window3(mask: int, i: int, L: int) -> int:
    l = (mask >> ((i - 1) % L)) & 1
    c = (mask >> i) & 1
    r = (mask >> ((i + 1) % L)) & 1
    return (l << 2) | (c << 1) | r


def analyze_ensemble(name: str, trajs: list[list[int]], L: int, T: int) -> None:
    if not trajs:
        print(f"  {name:18s}: EMPTY (0 trajectories)")
        return
    # Slice entropies H(S_t) for t=0..T-1
    h_slices = [shannon_entropy(Counter(seq[t] for seq in trajs)) for t in range(T)]
    # Same-slice spatial mutual info between site 0 and site d (averaged over translations by symmetry)
    # Use distance d=1 (adjacent) and d=L//2 (antipodal) on single bits, plus disjoint 2-bit blocks (0,1) vs (3,4)
    def spatial_mi_bit(t: int, d: int) -> float:
        pairs = [((seq[t] >> i) & 1, (seq[t] >> ((i + d) % L)) & 1) for seq in trajs for i in range(L)]
        return mutual_info(pairs)

    def spatial_mi_block2(t: int) -> float:
        # Disjoint 2-bit blocks: (i, i+1) vs (i+L//2, i+L//2+1)
        half = L // 2
        pairs = [
            (
                (((seq[t] >> i) & 1) << 1) | ((seq[t] >> ((i + 1) % L)) & 1),
                (((seq[t] >> ((i + half) % L)) & 1) << 1) | ((seq[t] >> ((i + half + 1) % L)) & 1),
            )
            for seq in trajs
            for i in range(L)
        ]
        return mutual_info(pairs)

    # Temporal record asymmetry at slice t with lag delta=1 and delta=2:
    # Local 3-site "record" motif R_t = window3(S_t, i) vs single-site "event" E_{t-delta} = bit i at t-delta
    # vs E_{t+delta} = bit i at t+delta.
    def rec_mi(t: int, dt: int) -> float:
        pairs = [(window3(seq[t], i, L), (seq[t + dt] >> i) & 1) for seq in trajs for i in range(L)]
        return mutual_info(pairs)

    # Report slice entropies, initial pre-correlation at t=1, interior spatial MI at t=2,3,
    # and record asymmetry I(R_t; E_{t-2}) - I(R_t; E_{t+2}) at t=2 (near rim 0) and t=T-3 (near rim T-1)
    h_str = " ".join(f"{h:.2f}" for h in h_slices)
    pre_d1 = spatial_mi_bit(1, 1)
    pre_ant = spatial_mi_bit(1, L // 2)
    sp2_d1 = spatial_mi_bit(2, 1)
    sp2_blk = spatial_mi_block2(2)
    sp_mid_blk = spatial_mi_block2(T // 2)
    im_t2_d2 = rec_mi(2, -2) if 2 >= 2 else 0.0
    ip_t2_d2 = rec_mi(2, +2) if 2 + 2 < T else 0.0
    im_t3_d2 = rec_mi(3, -2) if 3 >= 2 else 0.0
    ip_t3_d2 = rec_mi(3, +2) if 3 + 2 < T else 0.0
    im_t2_d1 = rec_mi(2, -1)
    ip_t2_d1 = rec_mi(2, +1)

    print(
        f"  {name:18s} | N={len(trajs):5d} | pre1(d1={pre_d1:.4f},ant={pre_ant:.4f}) "
        f"| sp2(d1={sp2_d1:.4f},blk={sp2_blk:.4f}) spMid={sp_mid_blk:.4f}"
    )
    print(
        f"                     | H(S_t)=[{h_str}]"
    )
    print(
        f"                     | t=2,d=1: I-={im_t2_d1:.4f} I+={ip_t2_d1:.4f} (asym={im_t2_d1-ip_t2_d1:+.4f}) "
        f"| t=2,d=2: I-={im_t2_d2:.4f} I+={ip_t2_d2:.4f} (asym={im_t2_d2-ip_t2_d2:+.4f}) "
        f"| t=3,d=2: I-={im_t3_d2:.4f} I+={ip_t3_d2:.4f} (asym={im_t3_d2-ip_t3_d2:+.4f})"
    )


def run_rule(rule_id: int, label: str, L: int = 6, T: int = 8) -> None:
    table = make_f_table(rule_id)
    n = 1 << L
    indep = {x for x in range(n) if is_independent_ring(x, L)}

    print(f"\n================ {label} (L={L}, T={T}) ================")
    # 1. TLRU-bulk (all 2^(2L) cylinders)
    all_cyl = []
    torus = []
    for s0 in range(n):
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, T + 2):
                seq.append(step_slice(seq[-2], seq[-1], L, table))
            all_cyl.append(seq[:T])
            # Closed torus of period T: S_T == S_0 and S_{T+1} == S_1
            if seq[T] == s0 and seq[T + 1] == s1:
                torus.append(seq[:T])

    # 2. Past Hypothesis & Janus variants
    ph_0 = [seq for seq in all_cyl if seq[0] == 0]
    janus_0 = [seq for seq in ph_0 if seq[T - 1] == 0]
    ph_sub = [seq for seq in ph_0 if seq[1] in indep]
    janus_sub = [seq for seq in ph_sub if seq[T - 1] == 0 and seq[T - 2] in indep]
    ph_s = [seq for seq in all_cyl if seq[0] in indep]
    janus_s = [seq for seq in ph_s if seq[T - 1] in indep]

    # 3. Rival R2: First-order Dissipative Automaton (DCA) with NO rim constraint
    dca = []
    for s0 in range(n):
        seq = [s0]
        for _ in range(1, T):
            seq.append(step_first_order(seq[-1], L, table))
        dca.append(seq)

    analyze_ensemble("TLRU-bulk (cyl)", all_cyl, L, T)
    analyze_ensemble("TLRU-torus", torus, L, T)
    analyze_ensemble("TLRU-PH-0", ph_0, L, T)
    analyze_ensemble("TLRU-Janus-0", janus_0, L, T)
    analyze_ensemble("TLRU-PH-sub", ph_sub, L, T)
    analyze_ensemble("TLRU-Janus-sub", janus_sub, L, T)
    analyze_ensemble("TLRU-PH-S", ph_s, L, T)
    analyze_ensemble("TLRU-Janus-S", janus_s, L, T)
    analyze_ensemble("Rival DCA (1st)", dca, L, T)


def main() -> None:
    run_rule(7, "Rule 54R / DCA-54", L=6, T=8)
    run_rule(5, "Rule 22R / DCA-22", L=6, T=8)
    run_rule(9, "Rule 90R / DCA-90 (linear)", L=6, T=8)


if __name__ == "__main__":
    main()
