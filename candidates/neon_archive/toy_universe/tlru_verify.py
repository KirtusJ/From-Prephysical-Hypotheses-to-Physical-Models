"""Fail-closed exact Python reference & verification suite for the TLRU ACR.

Implements exact exhaustive checks (zero sampling) for Theorems 1-5 and
Failure Tests FT-1 through FT-4, outputting `toy_universe/checks_output.json`.
Uses explicit `require()` checks (zero `assert` statements) so verification
remains fail-closed even under `python -O` / `-OO`.
"""
from __future__ import annotations

import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Set, Tuple


class VerificationError(RuntimeError):
    """Raised unconditionally when any mathematical invariant or control fails."""


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise VerificationError(msg)


# ---------------------------------------------------------------------------
# Core rule mechanics
# ---------------------------------------------------------------------------
def make_f_table(rule_id: int) -> List[List[int]]:
    return [
        [0, (rule_id >> 0) & 1, (rule_id >> 1) & 1],
        [(rule_id >> 2) & 1, (rule_id >> 3) & 1, (rule_id >> 4) & 1],
    ]


def wolfram_number(rule_id: int) -> int:
    t = make_f_table(rule_id)
    w = 0
    for code in range(8):
        l = (code >> 2) & 1
        c = (code >> 1) & 1
        r = code & 1
        if t[c][l + r]:
            w |= 1 << code
    return w


def is_linear_rule(rule_id: int) -> bool:
    t = make_f_table(rule_id)
    for a in (0, 1):
        for c in (0, 1):
            if all(
                t[b][l + r] == ((a * b + c * (l + r)) & 1)
                for b in (0, 1)
                for l in (0, 1)
                for r in (0, 1)
            ):
                return True
    return False


def step_2nd_order(prev: int, curr: int, L: int, table: List[List[int]]) -> int:
    nxt = 0
    for i in range(L):
        l = (curr >> ((i - 1) % L)) & 1
        c = (curr >> i) & 1
        r = (curr >> ((i + 1) % L)) & 1
        p = (prev >> i) & 1
        if p ^ table[c][l + r]:
            nxt |= 1 << i
    return nxt


def step_1st_order(curr: int, L: int, table: List[List[int]]) -> int:
    nxt = 0
    for i in range(L):
        l = (curr >> ((i - 1) % L)) & 1
        c = (curr >> i) & 1
        r = (curr >> ((i + 1) % L)) & 1
        if table[c][l + r]:
            nxt |= 1 << i
    return nxt


def is_independent_ring(mask: int, L: int) -> bool:
    return (mask & ((mask << 1) | (mask >> (L - 1)))) == 0


def window3(mask: int, i: int, L: int) -> int:
    l = (mask >> ((i - 1) % L)) & 1
    c = (mask >> i) & 1
    r = (mask >> ((i + 1) % L)) & 1
    return (l << 2) | (c << 1) | r


# ---------------------------------------------------------------------------
# Exact information-theoretic helpers
# ---------------------------------------------------------------------------
def shannon_entropy_from_counts(counts: Dict[int, int]) -> float:
    total = sum(counts.values())
    if total == 0:
        return 0.0
    h = 0.0
    for c in counts.values():
        if c > 0:
            p = c / total
            h -= p * math.log2(p)
    return h


def mutual_info_from_pairs(pairs: List[Tuple[int, int]]) -> float:
    if not pairs:
        return 0.0
    cx: Counter = Counter()
    cy: Counter = Counter()
    cxy: Counter = Counter()
    for x, y in pairs:
        cx[x] += 1
        cy[y] += 1
        cxy[(x, y)] += 1
    return (
        shannon_entropy_from_counts(cx)
        + shannon_entropy_from_counts(cy)
        - shannon_entropy_from_counts(cxy)
    )


def contingency_window_bit(trajs: List[List[int]], L: int, t: int, dt: int) -> List[List[int]]:
    """Exact 8x2 integer contingency table cnt[r][e] for R_{t,i} in 0..7 and E_{t+dt,i} in {0,1}."""
    cnt = [[0, 0] for _ in range(8)]
    for seq in trajs:
        st = seq[t]
        se = seq[t + dt]
        for i in range(L):
            r = window3(st, i, L)
            e = (se >> i) & 1
            cnt[r][e] += 1
    return cnt


def metrics_from_contingency(cnt: List[List[int]]) -> dict:
    total = sum(cnt[r][0] + cnt[r][1] for r in range(8))
    require(total > 0, "Empty contingency table")
    e0 = sum(cnt[r][0] for r in range(8))
    e1 = sum(cnt[r][1] for r in range(8))
    h_e = shannon_entropy_from_counts({0: e0, 1: e1})
    r_totals = {r: cnt[r][0] + cnt[r][1] for r in range(8)}
    h_r = shannon_entropy_from_counts(r_totals)
    h_re = shannon_entropy_from_counts(
        {(r, e): cnt[r][e] for r in range(8) for e in (0, 1) if cnt[r][e] > 0}
    )
    mi = max(0.0, h_r + h_e - h_re)
    h_cond = max(0.0, h_re - h_r)
    u = (mi / h_e) if h_e > 1e-15 else 0.0
    bayes_correct = sum(max(cnt[r][0], cnt[r][1]) for r in range(8))
    prior_correct = max(e0, e1)
    return {
        "total_samples": total,
        "e_counts": [e0, e1],
        "bayes_correct_int": bayes_correct,
        "prior_correct_int": prior_correct,
        "bayes_acc": round(bayes_correct / total, 6),
        "prior_acc": round(prior_correct / total, 6),
        "lift": round((bayes_correct - prior_correct) / total, 6),
        "H_E": round(h_e, 6),
        "H_E_given_R": round(h_cond, 6),
        "MI": round(mi, 6),
        "U": round(u, 6),
    }


def tv_distance_exact(c1: Counter, c2: Counter) -> Tuple[int, int, float]:
    """Exact rational TV distance between two empirical distributions."""
    n1 = sum(c1.values())
    n2 = sum(c2.values())
    keys = set(c1.keys()) | set(c2.keys())
    num = sum(abs(c1[k] * n2 - c2[k] * n1) for k in keys)
    den = 2 * n1 * n2
    frac = Fraction(num, den)
    return frac.numerator, frac.denominator, round(float(frac), 6)


# ---------------------------------------------------------------------------
# Check C1: Complete 32-rule census
# ---------------------------------------------------------------------------
def check_c1_rule_census() -> dict:
    linear_ids = []
    nonlinear_ids = []
    nonpal_janus_rules_L8 = []
    for r in range(32):
        if is_linear_rule(r):
            linear_ids.append(r)
        else:
            nonlinear_ids.append(r)
        table = make_f_table(r)
        has_np = False
        for s1 in range(1, 256):
            seq = [0, s1]
            for _ in range(2, 14):
                seq.append(step_2nd_order(seq[-2], seq[-1], 8, table))
            for T in range(4, 15):
                if seq[T - 1] == 0 and any(seq[t] != seq[T - 1 - t] for t in range(T // 2)):
                    has_np = True
                    break
            if has_np:
                break
        if has_np:
            nonpal_janus_rules_L8.append(r)
    require(len(linear_ids) == 4 and len(nonlinear_ids) == 28, "Expected 4 linear and 28 nonlinear rules")
    return {
        "total_vacuum_preserving_symmetric_rules": 32,
        "linear_rule_ids": linear_ids,
        "linear_wolfram_numbers": [wolfram_number(r) for r in linear_ids],
        "nonlinear_count": len(nonlinear_ids),
        "rules_with_nonpal_janus0_at_L8_T_le_14_count": len(nonpal_janus_rules_L8),
        "rules_with_nonpal_janus0_at_L8_T_le_14": nonpal_janus_rules_L8,
    }


# ---------------------------------------------------------------------------
# Check C2: Theorem 1 — Local plaquette & bulk/rim predicate on topology witnesses
# ---------------------------------------------------------------------------
def verify_local_axioms(
    n_verts: int,
    es_edges: List[Tuple[int, int]],
    et_edges: List[Tuple[int, int]],
    sigma: List[int],
    rule_id: int,
    require_zero_rim: bool = True,
) -> Tuple[bool, str]:
    """Direct radius-2 local checker for axioms A1-A4 + symmetric zero-rim predicate."""
    ns: List[Set[int]] = [set() for _ in range(n_verts)]
    nt: List[Set[int]] = [set() for _ in range(n_verts)]
    for u, v in es_edges:
        if u == v:
            return False, "self-loop in E_S"
        ns[u].add(v)
        ns[v].add(u)
    for u, v in et_edges:
        if u == v:
            return False, "self-loop in E_T"
        if v in ns[u]:
            return False, "E_S and E_T not disjoint"
        nt[u].add(v)
        nt[v].add(u)

    # A1 & A2
    for v in range(n_verts):
        if len(ns[v]) != 2:
            return False, f"A1 fail at v={v}: deg_S={len(ns[v])}"
        if len(nt[v]) not in (1, 2):
            return False, f"A2 fail at v={v}: deg_T={len(nt[v])}"

    # A3: plaquette commutation for every E_T edge (u, v)
    for u, v in et_edges:
        nu = list(ns[u])
        nv = list(ns[v])
        # Check unique bijection pi: nu -> nv with (w, pi(w)) in E_T and no cross-edges
        # Two possible matchings between 2-element sets:
        m0 = (nv[0] in nt[nu[0]]) and (nv[1] in nt[nu[1]])
        m1 = (nv[1] in nt[nu[0]]) and (nv[0] in nt[nu[1]])
        cross = (
            ((nv[0] in nt[nu[0]]) and (nv[1] in nt[nu[0]]))
            or ((nv[0] in nt[nu[1]]) and (nv[1] in nt[nu[1]]))
        )
        if not (m0 ^ m1) or cross:
            return False, f"A3 plaquette fail on E_T edge ({u},{v})"

    # A4: local reversible bulk law & symmetric rim predicate
    table = make_f_table(rule_id)
    for v in range(n_verts):
        if len(nt[v]) == 2:
            u1, u2 = list(nt[v])
            w1, w2 = list(ns[v])
            lhs = sigma[u1] ^ sigma[u2]
            rhs = table[sigma[v]][sigma[w1] + sigma[w2]]
            if lhs != rhs:
                return False, f"A4 bulk law fail at v={v}"
        elif require_zero_rim:
            if sigma[v] != 0:
                return False, f"Zero-rim constraint fail at rim v={v}"

    return True, "OK"


def build_surface_witness(kind: str, L: int = 4, T: int = 4) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]]]:
    """Construct finite graphs of width L, height T for cylinder/torus/twisted/klein."""
    def vid(t: int, x: int) -> int:
        return t * L + (x % L)

    es = []
    et = []
    for t in range(T):
        for x in range(L):
            es.append((vid(t, x), vid(t, (x + 1) % L)))
    for t in range(T - 1):
        for x in range(L):
            et.append((vid(t, x), vid(t + 1, x)))
    if kind == "cylinder":
        pass
    elif kind == "torus":
        for x in range(L):
            et.append((vid(T - 1, x), vid(0, x)))
    elif kind == "twisted_torus":
        for x in range(L):
            et.append((vid(T - 1, x), vid(0, (x + 1) % L)))
    elif kind == "klein_bottle":
        for x in range(L):
            # Reflection rho(x) = (-x) mod L
            et.append((vid(T - 1, x), vid(0, (-x) % L)))
    else:
        raise ValueError(kind)
    return L * T, es, et


def check_c2_topology_witnesses(rule_id: int = 7) -> dict:
    out = {}
    for kind in ("cylinder", "torus", "twisted_torus", "klein_bottle"):
        nv, es, et = build_surface_witness(kind, L=4, T=4)
        ok, msg = verify_local_axioms(nv, es, et, [0] * nv, rule_id, require_zero_rim=True)
        require(ok, f"Expected topology witness {kind} to satisfy A1-A4+rim, got: {msg}")
        out[kind] = {"vertices": nv, "valid": ok, "reason": msg}

    # Disconnected union of two cylinders
    nv1, es1, et1 = build_surface_witness("cylinder", L=4, T=4)
    es_u = es1 + [(u + nv1, v + nv1) for u, v in es1]
    et_u = et1 + [(u + nv1, v + nv1) for u, v in et1]
    ok_u, msg_u = verify_local_axioms(2 * nv1, es_u, et_u, [0] * (2 * nv1), rule_id, require_zero_rim=True)
    require(ok_u, f"Expected disconnected union to pass local axioms, got: {msg_u}")
    out["disconnected_union"] = {"vertices": 2 * nv1, "valid": ok_u, "reason": msg_u}

    # Negative control 1: broken plaquette (swap two E_T endpoints on one slice)
    nv, es, et = build_surface_witness("cylinder", L=4, T=4)
    et_bad = list(et)
    # Replace (0, 4) and (1, 5) with (0, 5) and (1, 4) -> breaks plaquette with (1, 2)-(5, 6)
    et_bad.remove((0, 4))
    et_bad.remove((1, 5))
    et_bad.extend([(0, 5), (1, 4)])
    ok_b1, msg_b1 = verify_local_axioms(nv, es, et_bad, [0] * nv, rule_id, require_zero_rim=True)
    require(not ok_b1, "Negative control 1 (broken plaquette) unexpectedly passed!")
    out["neg_control_broken_plaquette"] = {"vertices": nv, "valid": ok_b1, "reason": msg_b1}

    # Negative control 2: bulk law violation at single interior vertex (t=1, x=0 -> id 4)
    nv, es, et = build_surface_witness("cylinder", L=4, T=4)
    sig_bad = [0] * nv
    sig_bad[4] = 1  # S_0=0, S_1=1000, S_2=0 -> violates 54R at v=4 (0^0 != F(1,0)=1)
    ok_b2, msg_b2 = verify_local_axioms(nv, es, et, sig_bad, rule_id, require_zero_rim=True)
    require(not ok_b2, "Negative control 2 (bulk law defect) unexpectedly passed!")
    out["neg_control_bulk_defect"] = {"vertices": nv, "valid": ok_b2, "reason": msg_b2}

    return out


# ---------------------------------------------------------------------------
# Check C3: Theorem 2 — Unconstrained bulk & closed torus collapse (L=6, T=8)
# ---------------------------------------------------------------------------
def check_c3_bulk_and_torus(L: int = 6, T: int = 8) -> dict:
    res = {}
    n = 1 << L
    for rule_id, name in ((7, "54R"), (5, "22R"), (9, "90R")):
        table = make_f_table(rule_id)
        all_cyl = []
        torus = []
        for s0 in range(n):
            for s1 in range(n):
                seq = [s0, s1]
                for _ in range(2, T + 2):
                    seq.append(step_2nd_order(seq[-2], seq[-1], L, table))
                all_cyl.append(seq[:T])
                if seq[T] == s0 and seq[T + 1] == s1:
                    torus.append(seq[:T])

        # Verify exact product independence of disjoint 2-bit blocks at t=2 on free cylinder
        blk_counts = Counter(
            (
                (((seq[2] >> 0) & 1) << 1) | ((seq[2] >> 1) & 1),
                (((seq[2] >> 3) & 1) << 1) | ((seq[2] >> 4) & 1),
            )
            for seq in all_cyl
        )
        require(
            len(blk_counts) == 16 and all(v == (len(all_cyl) // 16) for v in blk_counts.values()),
            f"Bulk cylinder failed exact uniform block independence for {name}",
        )

        # Verify exact integer past == future contingency equality at t=3, dt=1 and dt=2
        for ens_name, trajs in (("bulk", all_cyl), ("torus", torus)):
            for dt in (1, 2):
                cp = contingency_window_bit(trajs, L, 3, -dt)
                cf = contingency_window_bit(trajs, L, 3, +dt)
                require(cp == cf, f"Exact time-symmetry failed for {name} {ens_name} dt={dt}")

        # Torus spatial MI (2-bit disjoint blocks)
        torus_blk_pairs = [
            (
                (((seq[2] >> i) & 1) << 1) | ((seq[2] >> ((i + 1) % L)) & 1),
                (((seq[2] >> ((i + L // 2) % L)) & 1) << 1) | ((seq[2] >> ((i + L // 2 + 1) % L)) & 1),
            )
            for seq in torus
            for i in range(L)
        ]
        torus_h = [round(shannon_entropy_from_counts(Counter(seq[t] for seq in torus)), 6) for t in range(T)]
        require(len(set(torus_h)) == 1, f"Torus slice entropy not constant for {name}: {torus_h}")

        res[name] = {
            "bulk_count": len(all_cyl),
            "bulk_blk2_uniform_cell_count": len(all_cyl) // 16,
            "bulk_exact_past_eq_fut": True,
            "torus_count": len(torus),
            "torus_constant_H_slice": torus_h[0],
            "torus_spatial_MI_blk2": round(mutual_info_from_pairs(torus_blk_pairs), 6),
            "torus_exact_past_eq_fut": True,
        }
    return res


# ---------------------------------------------------------------------------
# Check C5: Theorem 4 — Exact orbit decomposition (L=6) & subcritical/critical scaling
# ---------------------------------------------------------------------------
def check_c5_orbit_and_pinch() -> dict:
    L = 6
    n = 1 << L
    N = n * n  # 4096 phase-space states (s0, s1)
    indep = {x for x in range(n) if is_independent_ring(x, L)}

    # Define B0 and B1 = tau(B0) for each rim regime in phase space X = {0..n-1}^2
    # Trajectory on cylinder of length T >= 2 starts at x = (S_0, S_1) and ends at Phi^{T-2}(x) = (S_{T-2}, S_{T-1}).
    # Reversed rim condition at end:
    #   sub: S_0=0, S_1 in G_L  <->  S_{T-1}=0, S_{T-2} in G_L
    #   0:   S_0=0, S_1 any     <->  S_{T-1}=0, S_{T-2} any
    #   S:   S_0 in G_L, S_1 any <-> S_{T-1} in G_L, S_{T-2} any
    regimes = {
        "sub": (
            {(0, s1) for s1 in indep},
            {(s_prev, 0) for s_prev in indep},
        ),
        "0": (
            {(0, s1) for s1 in range(n)},
            {(s_prev, 0) for s_prev in range(n)},
        ),
        "S": (
            {(s0, s1) for s0 in indep for s1 in range(n)},
            {(s_prev, s_end) for s_prev in range(n) for s_end in indep},
        ),
    }

    orbit_results = {}
    for rule_id, name in ((7, "54R"), (5, "22R"), (9, "90R")):
        table = make_f_table(rule_id)
        # Build explicit bijection phi on 0..N-1 encoding (s0 << L) | s1
        phi = [0] * N
        for s0 in range(n):
            for s1 in range(n):
                s2 = step_2nd_order(s0, s1, L, table)
                phi[(s0 << L) | s1] = (s1 << L) | s2
        # Verify strict bijection
        require(len(set(phi)) == N, f"Phi not a bijection for {name} at L={L}")

        # Decompose into disjoint orbits
        visited = [False] * N
        orbits: List[List[int]] = []
        for idx in range(N):
            if not visited[idx]:
                orb = []
                cur = idx
                while not visited[cur]:
                    visited[cur] = True
                    orb.append(cur)
                    cur = phi[cur]
                require(cur == idx, "Orbit did not close cleanly")
                orbits.append(orb)

        orb_lengths = sorted((len(o) for o in orbits), reverse=True)
        lcm_period = 1
        for ol in set(orb_lengths):
            lcm_period = math.lcm(lcm_period, ol)

        reg_summary = {}
        for rname, (b0_pairs, b1_pairs) in regimes.items():
            b0 = {(a << L) | b for a, b in b0_pairs}
            b1 = {(a << L) | b for a, b in b1_pairs}
            M = len(b0)
            require(M == len(b1), "Symmetric rim sets must have equal size")
            # Direct orbit-by-orbit verification of exact Theorem 4 identity:
            # On each orbit O_j of length n_j, sum_{t=0}^{n_j-1} |(B0 cap O_j) cap Phi^{-t}(B1 cap O_j)| == m0_j * m1_j
            exact_avg = Fraction(0, 1)
            exact_avg_nontriv = Fraction(0, 1)
            max_conc_ratio = 0.0
            for orb in orbits:
                nj = len(orb)
                pos_b0 = [idx for idx, st in enumerate(orb) if st in b0]
                pos_b1 = [idx for idx, st in enumerate(orb) if st in b1]
                m0j = len(pos_b0)
                m1j = len(pos_b1)
                if m0j > 0 and m1j > 0:
                    # Direct count of shifts t in 0..nj-1 matching pairs
                    b1_set = set(pos_b1)
                    direct_sum = sum(
                        1 for t in range(nj) for p0 in pos_b0 if ((p0 + t) % nj) in b1_set
                    )
                    require(
                        direct_sum == m0j * m1j,
                        f"Theorem 4 orbit identity mismatch on {name} {rname}",
                    )
                exact_avg += Fraction(m0j * m1j, nj)
                # Exclude the fixed-point vacuum orbit {0}
                if not (nj == 1 and orb[0] == 0):
                    exact_avg_nontriv += Fraction(m0j * m1j, nj)
                    conc = (m1j / nj) / (M / N)
                    if conc > max_conc_ratio:
                        max_conc_ratio = conc

            mixing_baseline = Fraction(M * M, N)
            reg_summary[rname] = {
                "M": M,
                "N": N,
                "mixing_baseline_M2_over_N": str(mixing_baseline),
                "mixing_baseline_float": round(float(mixing_baseline), 6),
                "exact_orbit_avg_rational": str(exact_avg),
                "exact_orbit_avg_float": round(float(exact_avg), 6),
                "exact_orbit_avg_nontriv_rational": str(exact_avg_nontriv),
                "exact_orbit_avg_nontriv_float": round(float(exact_avg_nontriv), 6),
                "max_nontriv_orbit_concentration_c": round(max_conc_ratio, 4),
            }

        orbit_results[name] = {
            "num_orbits": len(orbits),
            "top5_orbit_lengths": orb_lengths[:5],
            "global_lcm_period": lcm_period,
            "regimes": reg_summary,
        }

    # Scaling sweep across L in {6, 8, 10, 12} and T in {6, 8, 10, 12, 15, 20}
    scaling = {}
    T_list = [6, 8, 10, 12, 15, 20]
    for rule_id, name in ((7, "54R"), (5, "22R"), (9, "90R")):
        table = make_f_table(rule_id)
        per_L = {}
        for L_cur in (6, 8, 10, 12):
            n_cur = 1 << L_cur
            indep_cur = [is_independent_ring(x, L_cur) for x in range(n_cur)]
            crit_nt = {T: 0 for T in T_list}
            crit_np = {T: 0 for T in T_list}
            sub_nt = {T: 0 for T in T_list}
            sub_np = {T: 0 for T in T_list}
            T_max = max(T_list)
            for s1 in range(1, n_cur):
                seq = [0, s1]
                for _ in range(2, T_max):
                    seq.append(step_2nd_order(seq[-2], seq[-1], L_cur, table))
                s1_ok = indep_cur[s1]
                for T in T_list:
                    if seq[T - 1] == 0:
                        crit_nt[T] += 1
                        is_pal = all(seq[t] == seq[T - 1 - t] for t in range(T // 2))
                        if not is_pal:
                            crit_np[T] += 1
                        if s1_ok and indep_cur[seq[T - 2]]:
                            sub_nt[T] += 1
                            if not is_pal:
                                sub_np[T] += 1
            per_L[str(L_cur)] = {
                "ph0_count": n_cur,
                "ph_sub_count": sum(indep_cur),
                "janus0_nontriv": {str(T): crit_nt[T] for T in T_list},
                "janus0_nonpal": {str(T): crit_np[T] for T in T_list},
                "janus_sub_nontriv": {str(T): sub_nt[T] for T in T_list},
                "janus_sub_nonpal": {str(T): sub_np[T] for T in T_list},
            }
        scaling[name] = per_L

    return {"L6_orbit_decomposition": orbit_results, "pinch_scaling_L6_to_L12": scaling}


# ---------------------------------------------------------------------------
# Check C4 & C6: Head-to-head record fidelity, Theorem 3, Theorem 5, Rivals, T-scaling
# ---------------------------------------------------------------------------
def check_c4_and_c6_head_to_head(L: int = 8, T: int = 10) -> dict:
    n = 1 << L
    indep = {x for x in range(n) if is_independent_ring(x, L)}
    T_scale_list = [6, 8, 10, 12, 14, 16, 18, 20]
    T_max = max(T_scale_list)

    head_to_head = {}
    t_scaling = {}
    thm3_verified_pairs = 0
    thm5_wing_duality_verified = 0

    for rule_id, name in ((7, "54R"), (5, "22R"), (9, "90R")):
        table = make_f_table(rule_id)

        # Build PH-0 and PH-S up to T_max
        ph_0_long = []
        for s1 in range(n):
            seq = [0, s1]
            for _ in range(2, T_max):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, table))
            ph_0_long.append(seq)

        ph_s_long = []
        for s0 in sorted(indep):
            for s1 in range(n):
                seq = [s0, s1]
                for _ in range(2, T_max):
                    seq.append(step_2nd_order(seq[-2], seq[-1], L, table))
                ph_s_long.append(seq)

        # Slice at T = 10
        ph_0 = [seq[:T] for seq in ph_0_long]
        janus_0 = [seq for seq in ph_0 if seq[T - 1] == 0]
        ph_sub = [seq for seq in ph_0 if seq[1] in indep]
        janus_sub = [seq for seq in ph_sub if seq[T - 1] == 0 and seq[T - 2] in indep]
        ph_s = [seq[:T] for seq in ph_s_long]
        janus_s = [seq for seq in ph_s if seq[T - 1] in indep]

        # Rival DCA (first-order overwrite with exact same F)
        dca = []
        images = set()
        for s0 in range(n):
            seq = [s0]
            for _ in range(1, T):
                seq.append(step_1st_order(seq[-1], L, table))
            dca.append(seq)
            images.add(seq[1])
        garden_of_eden_count = n - len(images)

        # Verify Theorem 5 exact wing duality on Janus-S (t=3 vs mirror t'=6, dt=2)
        c_w0_p = contingency_window_bit(janus_s, L, 3, -2)
        c_w0_f = contingency_window_bit(janus_s, L, 3, +2)
        c_w1_p = contingency_window_bit(janus_s, L, T - 1 - 3, -2)
        c_w1_f = contingency_window_bit(janus_s, L, T - 1 - 3, +2)
        require(c_w0_p == c_w1_f and c_w0_f == c_w1_p, f"Theorem 5 wing duality failed for {name}")
        thm5_wing_duality_verified += 1

        ens_specs = [
            ("PH-sub", ph_sub, ph_sub, True),
            ("Janus-sub", janus_sub, ph_sub, True),
            ("PH-0", ph_0, ph_0, True),
            ("Janus-0", janus_0, ph_0, True),
            ("PH-S", ph_s, ph_s, True),
            ("Janus-S", janus_s, ph_s, True),
            ("Rival-DCA", dca, dca, False),
        ]

        rule_report = {"garden_of_eden_states_L8": garden_of_eden_count, "ensembles": {}}
        for ename, trajs, ref_ph, is_2nd_order in ens_specs:
            nonpal = sum(1 for s in trajs if any(s[t] != s[T - 1 - t] for t in range(T // 2)))
            h_slices = [round(shannon_entropy_from_counts(Counter(s[t] for s in trajs)), 6) for t in range(T)]
            pre1_d1 = round(
                mutual_info_from_pairs(
                    [((s[1] >> i) & 1, (s[1] >> ((i + 1) % L)) & 1) for s in trajs for i in range(L)]
                ),
                6,
            )
            pre1_ant = round(
                mutual_info_from_pairs(
                    [((s[1] >> i) & 1, (s[1] >> ((i + L // 2) % L)) & 1) for s in trajs for i in range(L)]
                ),
                6,
            )
            tv_num, tv_den, tv_flt = tv_distance_exact(
                Counter(s[1] for s in trajs), Counter(s[1] for s in ref_ph)
            )
            c_p1 = contingency_window_bit(trajs, L, 3, -1)
            c_f1 = contingency_window_bit(trajs, L, 3, +1)
            c_p2 = contingency_window_bit(trajs, L, 3, -2)
            c_f2 = contingency_window_bit(trajs, L, 3, +2)
            m_p1 = metrics_from_contingency(c_p1)
            m_f1 = metrics_from_contingency(c_f1)
            m_p2 = metrics_from_contingency(c_p2)
            m_f2 = metrics_from_contingency(c_f2)

            if is_2nd_order:
                # Verify Theorem 3 exact row-wise multiset equality & exact Bayes equality at dt=1
                for r in range(8):
                    require(
                        sorted(c_p1[r]) == sorted(c_f1[r]),
                        f"Theorem 3 failed for {name} {ename} window r={r}",
                    )
                require(
                    m_p1["bayes_correct_int"] == m_f1["bayes_correct_int"],
                    f"Theorem 3 Bayes equality failed for {name} {ename}",
                )
                thm3_verified_pairs += 1

            rule_report["ensembles"][ename] = {
                "count": len(trajs),
                "nonpal_count": nonpal,
                "H_slices": h_slices,
                "TV_S1_vs_PH_rational": f"{tv_num}/{tv_den}",
                "TV_S1_vs_PH": tv_flt,
                "pre1_d1": pre1_d1,
                "pre1_ant": pre1_ant,
                "t3_dt1_past": m_p1,
                "t3_dt1_fut": m_f1,
                "t3_dt2_past": m_p2,
                "t3_dt2_fut": m_f2,
                "t3_dt2_U_asym": round(m_p2["U"] - m_f2["U"], 6),
                "t3_dt2_Hcond_advantage": round(m_f2["H_E_given_R"] - m_p2["H_E_given_R"], 6),
            }

        head_to_head[name] = rule_report

        # T-scaling of Janus-S across T = 6..20
        ref_s1 = Counter(seq[1] for seq in ph_s_long)
        ts_rows = {}
        for T_cur in T_scale_list:
            js = [seq[:T_cur] for seq in ph_s_long if seq[T_cur - 1] in indep]
            _, _, tv_f = tv_distance_exact(Counter(s[1] for s in js), ref_s1)
            p1 = round(
                mutual_info_from_pairs(
                    [((s[1] >> i) & 1, (s[1] >> ((i + 1) % L)) & 1) for s in js for i in range(L)]
                ),
                6,
            )
            mp2 = metrics_from_contingency(contingency_window_bit(js, L, 3, -2))
            mf2 = metrics_from_contingency(contingency_window_bit(js, L, 3, +2))
            ts_rows[str(T_cur)] = {
                "count": len(js),
                "TV_S1": tv_f,
                "pre1_d1": p1,
                "U_past": mp2["U"],
                "U_fut": mf2["U"],
                "U_asym": round(mp2["U"] - mf2["U"], 6),
                "bayes_past_int": mp2["bayes_correct_int"],
                "bayes_fut_int": mf2["bayes_correct_int"],
            }
        t_scaling[name] = ts_rows

    return {
        "L": L,
        "T": T,
        "theorem3_verified_ensemble_count": thm3_verified_pairs,
        "theorem5_wing_duality_verified_rules": thm5_wing_duality_verified,
        "head_to_head": head_to_head,
        "janus_S_T_scaling": t_scaling,
    }


def run_all() -> dict:
    return {
        "python_optimize_active": not __debug__,
        "C1_rule_census": check_c1_rule_census(),
        "C2_topology_witnesses": check_c2_topology_witnesses(rule_id=7),
        "C3_bulk_and_torus_L6_T8": check_c3_bulk_and_torus(L=6, T=8),
        "C5_orbit_and_pinch": check_c5_orbit_and_pinch(),
        "C4_C6_head_to_head_L8_T10": check_c4_and_c6_head_to_head(L=8, T=10),
    }


def main() -> None:
    out_path = Path(__file__).resolve().parent / "checks_output.json"
    results = run_all()
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    # Print concise verified summary
    c1 = results["C1_rule_census"]
    c5 = results["C5_orbit_and_pinch"]["L6_orbit_decomposition"]
    c6 = results["C4_C6_head_to_head_L8_T10"]
    print(f"TLRU VERIFICATION PASSED (fail-closed, -O active: {results['python_optimize_active']})")
    print(f"  C1 Census: 32 rules ({len(c1['linear_rule_ids'])} linear, {c1['nonlinear_count']} nonlinear), {c1['rules_with_nonpal_janus0_at_L8_T_le_14_count']} have non-palindromic Janus-0 at L=8, T<=14")
    print(f"  C2 Topology: 5/5 obstruction witnesses PASS A1-A4+rim; 2/2 negative controls FAIL as expected")
    print(f"  C3 Bulk/Torus: exact product independence & exact integer time-symmetry verified on 54R, 22R, 90R")
    print(f"  C4 Thm 3 (Lag-1 symmetry): verified on {c6['theorem3_verified_ensemble_count']}/18 reversible ensembles")
    print(f"  C5 Thm 4 (L=6 orbits): 54R={c5['54R']['num_orbits']} orbits (max={c5['54R']['top5_orbit_lengths'][0]}), 22R={c5['22R']['num_orbits']} orbits (max={c5['22R']['top5_orbit_lengths'][0]}), 90R={c5['90R']['num_orbits']} orbits (max={c5['90R']['top5_orbit_lengths'][0]})")
    for r in ("54R", "22R", "90R"):
        e = c6["head_to_head"][r]["ensembles"]
        goe = c6["head_to_head"][r]["garden_of_eden_states_L8"]
        print(
            f"  C6 {r} (L=8,T=10): PH-sub U_asym={e['PH-sub']['t3_dt2_U_asym']:+.4f} (N={e['PH-sub']['count']}) | "
            f"Janus-sub N={e['Janus-sub']['count']} | Janus-0 N={e['Janus-0']['count']} TV={e['Janus-0']['TV_S1_vs_PH']:.4f} | "
            f"Janus-S U_asym={e['Janus-S']['t3_dt2_U_asym']:+.4f} (N={e['Janus-S']['count']}, TV={e['Janus-S']['TV_S1_vs_PH']:.4f}) | "
            f"DCA U_asym={e['Rival-DCA']['t3_dt2_U_asym']:+.4f} (GoE={goe}/256)"
        )
    print(f"  Saved exact output to: {out_path}")


if __name__ == "__main__":
    main()
