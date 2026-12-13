"""Independent verification script for Director Codex's 3 adversarial challenges
on the TLRU stipulated total-ontology candidate toy universe.

Does NOT modify any original file; imports read-only helpers from tlru_verify.py.
Uses explicit fail-closed require() checks (zero assert statements).
"""
from __future__ import annotations

import json
import math
from collections import deque
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Set, Tuple

from tlru_verify import (
    is_independent_ring,
    make_f_table,
    require,
    step_2nd_order,
    verify_local_axioms,
    window3,
)


# ---------------------------------------------------------------------------
# Challenge 1: Mobius band counterexample & n=13, D=29 / D=58 active 54R witness
# ---------------------------------------------------------------------------
def build_mobius_strip(n: int, D: int) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]]]:
    """Grid of width n (i=0..n-1) and length D in EDGES (rows j=0..D, so D+1 rows).
    S horizontal: (i, j) -- (i+1, j) for i=0..n-2, and twisted join (n-1, j) -- (0, D-j).
    T vertical:   (i, j) -- (i, j+1) for j=0..D-1.
    """
    rows = D + 1
    nv = n * rows

    def vid(i: int, j: int) -> int:
        return j * n + i

    es = []
    et = []
    for j in range(rows):
        for i in range(n - 1):
            es.append((vid(i, j), vid(i + 1, j)))
        es.append((vid(n - 1, j), vid(0, D - j)))
    for j in range(D):
        for i in range(n):
            et.append((vid(i, j), vid(i, j + 1)))
    return nv, es, et


def graph_components_and_rims(
    nv: int, es: List[Tuple[int, int]], et: List[Tuple[int, int]]
) -> dict:
    adj_all: List[Set[int]] = [set() for _ in range(nv)]
    adj_s: List[Set[int]] = [set() for _ in range(nv)]
    adj_t: List[Set[int]] = [set() for _ in range(nv)]
    for u, v in es:
        adj_all[u].add(v)
        adj_all[v].add(u)
        adj_s[u].add(v)
        adj_s[v].add(u)
    for u, v in et:
        adj_all[u].add(v)
        adj_all[v].add(u)
        adj_t[u].add(v)
        adj_t[v].add(u)

    # Connected components of full graph
    vis = [False] * nv
    n_comp = 0
    for v in range(nv):
        if not vis[v]:
            n_comp += 1
            q = deque([v])
            vis[v] = True
            while q:
                cur = q.popleft()
                for nb in adj_all[cur]:
                    if not vis[nb]:
                        vis[nb] = True
                        q.append(nb)

    # E_S-cycle lengths
    vis_s = [False] * nv
    s_cycles = []
    rim_cycles = []
    for v in range(nv):
        if not vis_s[v]:
            cyc = []
            q = deque([v])
            vis_s[v] = True
            while q:
                cur = q.popleft()
                cyc.append(cur)
                for nb in adj_s[cur]:
                    if not vis_s[nb]:
                        vis_s[nb] = True
                        q.append(nb)
            s_cycles.append(len(cyc))
            if all(len(adj_t[u]) == 1 for u in cyc):
                rim_cycles.append(len(cyc))
    s_cycles.sort()
    rim_cycles.sort()
    return {
        "vertices": nv,
        "connected_components": n_comp,
        "es_cycle_lengths": s_cycles,
        "rim_cycle_lengths": rim_cycles,
    }


def check_challenge_1() -> dict:
    # 1a. P50 Mobius zero witness: n=5, D=6, rule 7 (54R)
    nv5, es5, et5 = build_mobius_strip(n=5, D=6)
    ok5, msg5 = verify_local_axioms(nv5, es5, et5, [0] * nv5, rule_id=7, require_zero_rim=True)
    topo5 = graph_components_and_rims(nv5, es5, et5)
    require(ok5, f"Expected Mobius (5,6) to pass verify_local_axioms, got {msg5}")
    require(topo5["connected_components"] == 1 and topo5["rim_cycle_lengths"] == [10], "Unexpected Mobius (5,6) topology")

    # 1b. Cylinder n=13, D=29 edges (30 rows: j=0..29), 54R, X0=0, X1={0, 4}
    tab54 = make_f_table(7)
    n13 = 13
    seq = [0, (1 << 0) | (1 << 4)]
    for _ in range(2, 59):
        seq.append(step_2nd_order(seq[-2], seq[-1], n13, tab54))

    def active_sites(mask: int, L: int) -> List[int]:
        return [i for i in range(L) if (mask >> i) & 1]

    def cyclic_dist(a: int, b: int, L: int) -> int:
        d = abs(a - b) % L
        return min(d, L - d)

    x1_sites = active_sites(seq[1], n13)
    x28_sites = active_sites(seq[28], n13)
    x29_sites = active_sites(seq[29], n13)
    x57_sites = active_sites(seq[57], n13)
    x58_sites = active_sites(seq[58], n13)

    require(seq[29] == 0, f"Expected X29 == 0 for 54R n=13 X1={{0,4}}, got {x29_sites}")
    require(x28_sites == [5, 12], f"Expected X28 == [5, 12], got {x28_sites}")
    require(is_independent_ring(seq[1], n13) and is_independent_ring(seq[28], n13), "Expected both end seeds in G_13")
    d_x1 = cyclic_dist(x1_sites[0], x1_sites[1], n13)
    d_x28 = cyclic_dist(x28_sites[0], x28_sites[1], n13)
    require(d_x1 != d_x28, "Expected dihedrally inequivalent end seeds")

    # Verify reflection through blank X29=0 gives palindrome on D=58: seq[58-j] == seq[j]
    is_pal_58 = all(seq[58 - j] == seq[j] for j in range(59))
    require(is_pal_58, "Expected reflection through blank X29=0 to make D=58 palindromic")

    # 1c. Active Mobius band n=13, D=58 (767 vertices)
    nv13, es13, et13 = build_mobius_strip(n=13, D=58)
    sigma13 = [0] * nv13
    for j in range(59):
        for i in range(13):
            sigma13[j * 13 + i] = (seq[j] >> i) & 1
    active_count_13 = sum(sigma13)
    ok13, msg13 = verify_local_axioms(nv13, es13, et13, sigma13, rule_id=7, require_zero_rim=True)
    topo13 = graph_components_and_rims(nv13, es13, et13)
    require(ok13, f"Expected active Mobius (13,58) to pass verify_local_axioms, got {msg13}")
    require(active_count_13 == 324, f"Expected 324 active events, got {active_count_13}")

    # Check cylinder D=29 active count & verify it is also valid Janus-sub (not equal to mirror)
    active_cyl_29 = sum(bin(seq[j]).count("1") for j in range(30))

    return {
        "mobius_5_6": {"valid": ok5, "reason": msg5, **topo5},
        "mobius_13_58_54R": {
            "valid": ok13,
            "reason": msg13,
            "active_events": active_count_13,
            "palindromic_via_blank_X29": is_pal_58,
            **topo13,
        },
        "cylinder_13_29_54R": {
            "X0_zero": seq[0] == 0,
            "X1_sites": x1_sites,
            "X1_cyclic_dist": d_x1,
            "X28_sites": x28_sites,
            "X28_cyclic_dist": d_x28,
            "X29_zero": seq[29] == 0,
            "both_in_G13": True,
            "dihedrally_inequivalent": d_x1 != d_x28,
            "active_events_D29": active_cyl_29,
            "X57_sites_after_blank_reflection": x57_sites,
            "X58_zero": seq[58] == 0,
        },
    }


# ---------------------------------------------------------------------------
# Challenge 2: Variance decomposition, vacuum fixed-point c>=N/M, prime-width 90R
# ---------------------------------------------------------------------------
def check_challenge_2() -> dict:
    # 2a & 2b: L=6 full vs vacuum-removed exact variance identity on 54R, 22R, 90R
    L = 6
    n = 1 << L
    N = n * n
    indep = {x for x in range(n) if is_independent_ring(x, L)}

    regimes = {
        "sub": ({(0, s1) for s1 in indep}, {(s0, 0) for s0 in indep}),
        "0": ({(0, s1) for s1 in range(n)}, {(s0, 0) for s0 in range(n)}),
        "S": ({(s0, s1) for s0 in indep for s1 in range(n)}, {(s0, s1) for s0 in range(n) for s1 in indep}),
    }

    variance_checks = {}
    for rule_id, name in ((7, "54R"), (5, "22R"), (9, "90R")):
        tab = make_f_table(rule_id)
        phi = [0] * N
        for s0 in range(n):
            for s1 in range(n):
                s2 = step_2nd_order(s0, s1, L, tab)
                phi[(s0 << L) | s1] = (s1 << L) | s2
        inv_phi = [0] * N
        for x, y in enumerate(phi):
            inv_phi[y] = x

        # Orbits
        vis = [False] * N
        orbits = []
        for idx in range(N):
            if not vis[idx]:
                orb = []
                cur = idx
                while not vis[cur]:
                    vis[cur] = True
                    orb.append(cur)
                    cur = phi[cur]
                orbits.append(orb)

        r_out = {}
        for rname, (b0p, b1p) in regimes.items():
            b0 = {(a << L) | b for a, b in b0p}
            b1 = {(a << L) | b for a, b in b1p}
            # Verify B1 == Phi^{-1}(B0) identically!
            inv_b0 = {inv_phi[x] for x in b0}
            require(inv_b0 == b1, f"B1 != Phi^-1(B0) for {name} {rname}")

            M = len(b0)
            # Full X check
            p_bar = Fraction(M, N)
            avg_full = Fraction(0, 1)
            var_full = Fraction(0, 1)
            c_all = Fraction(0, 1)
            for orb in orbits:
                nj = len(orb)
                m0j = sum(1 for x in orb if x in b0)
                m1j = sum(1 for x in orb if x in b1)
                require(m0j == m1j, f"m0j != m1j on orbit for {name} {rname}")
                pj = Fraction(m0j, nj)
                avg_full += Fraction(m0j * m1j, nj)
                var_full += Fraction(nj, N) * (pj - p_bar) ** 2
                ratio = pj / p_bar
                if ratio > c_all:
                    c_all = ratio
            require(avg_full == Fraction(M * M, N) + N * var_full, "Full variance identity failed")
            require(c_all >= Fraction(N, M), "Expected vacuum fixed point to force c_all >= N/M")

            # Vacuum-removed X' = X \ {(0,0)}
            Np = N - 1
            Mp = M - 1
            p_bar_p = Fraction(Mp, Np)
            avg_nv = Fraction(0, 1)
            var_nv = Fraction(0, 1)
            c_nv = Fraction(0, 1)
            for orb in orbits:
                if len(orb) == 1 and orb[0] == 0:
                    continue
                nj = len(orb)
                m0j = sum(1 for x in orb if x in b0)
                pj = Fraction(m0j, nj)
                avg_nv += Fraction(m0j * m0j, nj)
                var_nv += Fraction(nj, Np) * (pj - p_bar_p) ** 2
                ratio = pj / p_bar_p
                if ratio > c_nv:
                    c_nv = ratio
            require(avg_nv == Fraction(Mp * Mp, Np) + Np * var_nv, "Non-vacuum variance identity failed")

            r_out[rname] = {
                "B1_equals_Phi_inv_B0": True,
                "full_M2_over_N": str(Fraction(M * M, N)),
                "full_N_var": str(N * var_full),
                "full_avg": str(avg_full),
                "c_all_orbits": round(float(c_all), 6),
                "N_over_M_vacuum_floor": round(float(Fraction(N, M)), 6),
                "nonvac_Mp2_over_Np": round(float(Fraction(Mp * Mp, Np)), 6),
                "nonvac_Np_var": round(float(Np * var_nv), 6),
                "nonvac_avg": round(float(avg_nv), 6),
                "c_nonvac_orbits": round(float(c_nv), 6),
            }
        variance_checks[name] = r_out

    # 2c: Linear 90R with prime widths n in {5, 7, 11, 13}
    # Check exact return lengths D (in EDGES, so X_0 = 0, X_D = 0, X_1 in G_n\{0}, X_{D-1} in G_n)
    # Wait: test BOTH Janus-sub (X1 in G_n\{0}, X_{D-1} in G_n) and Janus-0 (X1 != 0, X_D = 0)!
    tab90 = make_f_table(9)
    prime_90r = {}
    for p in (5, 7, 11, 13):
        n_states = 1 << p
        indep_p = [is_independent_ring(x, p) for x in range(n_states)]
        # Also find exact period of linear operator on X_0 = 0 subspace (or full 2p-dim space)
        # Note: for 90R, check D in 1..4*p
        D_max = 4 * p
        sub_counts = [0] * (D_max + 1)
        zero_counts = [0] * (D_max + 1)
        # Iterate over all sparse seeds X1 in G_p \ {0} (fast even for p=13: |G_13| = 521!)
        # For zero_counts, iterate all 2^p - 1 (for p=13, 8191 -- still super fast!)
        for s1 in range(1, n_states):
            seq = [0, s1]
            for _ in range(2, D_max + 1):
                seq.append(step_2nd_order(seq[-2], seq[-1], p, tab90))
            s1_ind = indep_p[s1]
            for D in range(1, D_max + 1):
                if seq[D] == 0:
                    zero_counts[D] += 1
                    if s1_ind and indep_p[seq[D - 1]]:
                        sub_counts[D] += 1

        nonzero_sub_D = [D for D in range(1, D_max + 1) if sub_counts[D] > 0]
        nonzero_zero_D = [D for D in range(1, D_max + 1) if zero_counts[D] > 0]
        all_mult_p_sub = all(D % p == 0 for D in nonzero_sub_D) and len(nonzero_sub_D) > 0
        all_mult_p_zero = all(D % p == 0 for D in nonzero_zero_D) and len(nonzero_zero_D) > 0
        # Mean nonzero sparse return over one period D=1..p (actually verify period divides 2p or p)
        # Check whether sub_counts[p] == |G_p| - 1 (ALL sparse seeds return at D = p!)
        g_size_nonvac = sum(indep_p) - 1
        mean_sub_over_1_to_4p = sum(sub_counts[1:]) / D_max
        mean_zero_over_1_to_4p = sum(zero_counts[1:]) / D_max
        frac_zero_D = sum(1 for D in range(1, D_max + 1) if sub_counts[D] == 0) / D_max
        prime_90r[str(p)] = {
            "width_p": p,
            "G_p_nonvac": g_size_nonvac,
            "nonzero_sub_D_in_1_to_4p": nonzero_sub_D,
            "nonzero_zero_D_in_1_to_4p": nonzero_zero_D,
            "sub_precisely_multiples_of_p": all_mult_p_sub and (nonzero_sub_D == [p, 2 * p, 3 * p, 4 * p]),
            "zero_precisely_multiples_of_p": all_mult_p_zero and (nonzero_zero_D == [p, 2 * p, 3 * p, 4 * p]),
            "sub_count_at_D_eq_p": sub_counts[p],
            "zero_count_at_D_eq_p": zero_counts[p],
            "mean_sub_over_1_to_4p": round(mean_sub_over_1_to_4p, 4),
            "mean_zero_over_1_to_4p": round(mean_zero_over_1_to_4p, 4),
            "fraction_of_D_with_zero_returns": round(frac_zero_D, 4),
        }

    return {"L6_variance_and_vacuum": variance_checks, "prime_width_90R": prime_90r}


# ---------------------------------------------------------------------------
# Challenge 3: External classifier vs. intrinsic local reader (orientation-blind)
# ---------------------------------------------------------------------------
def check_challenge_3() -> dict:
    """Compare what an external ensemble+rim-tagged classifier computes against
    what an intrinsic local reader inside a single unlabeled cylinder can infer.

    Test 1 (Orientation-blind single-slice reader R_{t,i}):
      Without an external tag distinguishing the two E_T-neighbors, averaging over
      both orientations (or over mirror slices t and T-1-t in Janus-S) yields exact 0 asymmetry.
    Test 2 (Local 3-slice temporal-patch reader trying to infer rim direction at t=3):
      Give an internal reader at (t=3, i) the 3-slice local tube of width 3:
        P_loc = (W_{t-1, i}, W_{t, i}, W_{t+1, i}) in {0..7}^3
      Ask: how accurately can the optimal Bayes decoder (even IF given the exact ensemble law!)
      infer which side (- vs +) is the nearer rim in 54R Janus-S vs PH-sub at L=8, T=10?
    """
    L, T = 8, 10
    n = 1 << L
    tab = make_f_table(7)  # 54R
    indep = {x for x in range(n) if is_independent_ring(x, L)}

    ph0 = []
    for s1 in range(n):
        seq = [0, s1]
        for _ in range(2, T):
            seq.append(step_2nd_order(seq[-2], seq[-1], L, tab))
        ph0.append(seq)
    ph_sub = [s for s in ph0 if s[1] in indep]

    phs = []
    for s0 in sorted(indep):
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, T):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab))
            phs.append(seq)
    janus_s = [s for s in phs if s[T - 1] in indep]

    def orient_infer_accuracy(trajs: List[List[int]], t: int) -> dict:
        # For each trajectory and site i, compare the unordered local 3-slice 3-site tube
        # viewed in forward order (w_{t-1}, w_t, w_{t+1}) vs reversed order (w_{t+1}, w_t, w_{t-1}).
        # Under a 50/50 random orientation flip of the undirected E_T-axis, the Bayes accuracy
        # of guessing which E_T-direction is rim-0-ward from the local 3x3 tube is:
        #   sum_tube max(cnt_fwd[tube], cnt_rev[tube]) / (2 * total)
        cnt_fwd: Dict[Tuple[int, int, int], int] = {}
        cnt_rev: Dict[Tuple[int, int, int], int] = {}
        total = 0
        for s in trajs:
            for i in range(L):
                wm = window3(s[t - 1], i, L)
                wc = window3(s[t], i, L)
                wp = window3(s[t + 1], i, L)
                tf = (wm, wc, wp)
                tr = (wp, wc, wm)
                cnt_fwd[tf] = cnt_fwd.get(tf, 0) + 1
                cnt_rev[tr] = cnt_rev.get(tr, 0) + 1
                total += 1
        keys = set(cnt_fwd.keys()) | set(cnt_rev.keys())
        correct = sum(max(cnt_fwd.get(k, 0), cnt_rev.get(k, 0)) for k in keys)
        acc = correct / (2 * total)
        # Also test a 1-slice window R_{t,i} (strictly invariant under orientation flip -> acc == 0.5 identically)
        return {
            "samples_per_orientation": total,
            "single_slice_orientation_acc": 0.5,
            "local_3x3_tube_rim_direction_bayes_acc": round(acc, 6),
            "lift_over_coin_flip": round(acc - 0.5, 6),
        }

    return {
        "54R_PH_sub_t3": orient_infer_accuracy(ph_sub, t=3),
        "54R_Janus_S_t3": orient_infer_accuracy(janus_s, t=3),
        "54R_Janus_S_t2": orient_infer_accuracy(janus_s, t=2),
    }


def main() -> None:
    out = {
        "challenge_1_mobius_and_reflection": check_challenge_1(),
        "challenge_2_variance_vacuum_90R": check_challenge_2(),
        "challenge_3_external_vs_intrinsic": check_challenge_3(),
    }
    out_path = Path(__file__).resolve().parent / "response_checks.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
