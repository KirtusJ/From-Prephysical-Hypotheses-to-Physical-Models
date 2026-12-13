"""Exact scaling test of the Two-Rim Phase-Space Pinch across subcritical,
critical, and supercritical symmetric rim constraints in 2nd-order RCAs.

Tests rules:
  - 22R (id=5):  F(b, s) = 1 iff b + s == 1  (nonlinear, totalistic)
  - 54R (id=7):  F(b, s) = b XOR (s >= 1)    (nonlinear, glider-rich)
  - 126R (id=15): F(b, s) = 1 iff 1 <= b+s <= 2 (nonlinear, totalistic)
  - 182R (id=23): F(b, s) = 1 iff (b,s) in {(0,1),(0,2),(1,0),(1,2)} (nonlinear)
  - 90R (id=9):  F(b, s) = s mod 2           (linear control)

Three symmetric rim regimes (all purely local, undirected, time-symmetric):
  - Subcritical (h = 0.694 < 1): S_0 = 0, S_1 in G_L (no adjacent 1s on ring)
                                 and S_{T-1} = 0, S_{T-2} in G_L.
  - Critical    (h = 1.000 = 1): S_0 = 0 and S_{T-1} = 0.
  - Supercritical (h = 1.694 > 1): S_0 in G_L and S_{T-1} in G_L (tested at L=6, 8).
"""
from __future__ import annotations

from explore_rules import make_f_table, step_slice


def is_independent_ring(mask: int, L: int) -> bool:
    """True iff no two cyclically adjacent bits are both 1."""
    return (mask & ((mask << 1) | (mask >> (L - 1)))) == 0


def test_critical_and_subcritical(rule_id: int, name: str, L_list=(6, 8, 10, 12), T_list=(6, 8, 10, 12, 15, 20)):
    table = make_f_table(rule_id)
    print(f"\n=== Rule {name} (id={rule_id}) ===")
    for L in L_list:
        n_states = 1 << L
        T_max = max(T_list)
        indep = [is_independent_ring(x, L) for x in range(n_states)]
        n_indep = sum(indep)
        # Precompute trajectories from S_0 = 0
        crit_nt = {T: 0 for T in T_list}
        crit_np = {T: 0 for T in T_list}
        sub_nt = {T: 0 for T in T_list}
        sub_np = {T: 0 for T in T_list}

        for s1 in range(1, n_states):  # exclude trivial all-zero s1=0
            seq = [0, s1]
            for _ in range(2, T_max):
                seq.append(step_slice(seq[-2], seq[-1], L, table))
            s1_ind = indep[s1]
            for T in T_list:
                if seq[T - 1] == 0:
                    crit_nt[T] += 1
                    is_pal = all(seq[t] == seq[T - 1 - t] for t in range(T // 2))
                    if not is_pal:
                        crit_np[T] += 1
                    if s1_ind and indep[seq[T - 2]]:
                        sub_nt[T] += 1
                        if not is_pal:
                            sub_np[T] += 1

        c_str = " ".join(f"T{T}:{crit_nt[T]}({crit_np[T]})" for T in T_list)
        s_str = " ".join(f"T{T}:{sub_nt[T]}({sub_np[T]})" for T in T_list)
        print(f"  L={L:2d} (2^L={n_states:4d}, |G_L|={n_indep:3d}) CRIT nt(np): {c_str}")
        print(f"                               SUB  nt(np): {s_str}")


def test_supercritical(rule_id: int, name: str, L: int = 6, T_list=(6, 8, 10, 12)):
    table = make_f_table(rule_id)
    n_states = 1 << L
    indep_list = [x for x in range(n_states) if is_independent_ring(x, L)]
    indep_set = set(indep_list)
    T_max = max(T_list)
    counts = {T: 0 for T in T_list}
    nonpal = {T: 0 for T in T_list}
    total_ph = len(indep_list) * n_states
    for s0 in indep_list:
        for s1 in range(n_states):
            seq = [s0, s1]
            for _ in range(2, T_max):
                seq.append(step_slice(seq[-2], seq[-1], L, table))
            for T in T_list:
                if seq[T - 1] in indep_set:
                    counts[T] += 1
                    if any(seq[t] != seq[T - 1 - t] for t in range(T // 2)):
                        nonpal[T] += 1
    expected = (len(indep_list) ** 2)  # since 4^L * (|G_L|/2^L)^2 = |G_L|^2
    s = " ".join(f"T{T}:{counts[T]}(np={nonpal[T]})" for T in T_list)
    print(f"  Supercrit {name:4s} L={L}: |PH|={total_ph}, E[Janus]=|G_L|^2={expected} -> {s}")


def main() -> None:
    rules = [(5, "22R"), (7, "54R"), (15, "126R"), (23, "182R"), (9, "90R")]
    for rid, name in rules:
        test_critical_and_subcritical(rid, name, L_list=(6, 8, 10, 12), T_list=(6, 8, 10, 12, 15, 20))
    print("\n=== Supercritical (S_0 in G_L and S_{T-1} in G_L) at L=6 ===")
    for rid, name in rules:
        test_supercritical(rid, name, L=6, T_list=(6, 8, 10, 12))


if __name__ == "__main__":
    main()
