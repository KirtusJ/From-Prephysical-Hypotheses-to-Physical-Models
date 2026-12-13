"""Fail-closed exact Python verification suite for the bounded interior-reader ACR
(toy_universe/interior/).

Verifies:
  - IC1: Exhaustive 512-patch equivariance of M_0 and Codex's motif + Perrin period-4 filter.
  - IC2: Exact Blank-Rim Palindrome Periodicity (Theorem I-2) on all 1,009 sparse seeds
         across L in {8, 10, 12, 13} + explicit L=8 s=5 glide-reflection counterexample.
  - IC3: Tier 2 positive construction M_0 across all 6 widths L in {8, 10, 12, 13, 14, 15}
         (3,214 seeds) at T in {12, 16, 20, 30} vs Codex's rim-blind motif.
  - IC4: Theorem I-1 full-period exact 50.0% obstruction over P_all = 3,360 layers at L=8.
  - IC5: Rivals & adverse controls (R1 time-reversed PH-sub, R2 equilibrium TLRU-bulk,
         A3 active Mobius n=13 D=58, A4 non-blank PH-S and Janus-S at L=8).

Zero Python `assert` statements; fails closed via `require()` even under `python -O`.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tlru_verify import is_independent_ring, make_f_table, require, step_2nd_order, window3


# ---------------------------------------------------------------------------
# Intrinsic 3x3 readers (output: +1 = SIDE_A / rim-0-ward, -1 = SIDE_B / far-ward, 0 = ABSTAIN)
# ---------------------------------------------------------------------------
def rev3(bits: int) -> int:
    return ((bits & 1) << 2) | (bits & 2) | ((bits >> 2) & 1)


def reader_M0(rA: int, rC: int, rB: int) -> int:
    """M_0: (101 / 001 / 111) or S-reflection (101 / 100 / 111) -> +1; T-flip -> -1; else 0."""
    if rA == 5 and rB == 7 and (rC == 1 or rC == 4):
        return +1
    if rA == 7 and rB == 5 and (rC == 1 or rC == 4):
        return -1
    return 0


def reader_codex(rA: int, rC: int, rB: int) -> int:
    """Codex 3x3 motif: (111 / 010 / 000) -> +1; T-flip (000 / 010 / 111) -> -1; else 0."""
    if rA == 7 and rC == 2 and rB == 0:
        return +1
    if rA == 0 and rC == 2 and rB == 7:
        return -1
    return 0


def eval_reader_on_trajs(
    trajs: List[List[int]],
    L: int,
    t_lo: int,
    t_hi: int,
    reader_fn,
) -> Tuple[int, int, int]:
    """Return (near_calls, far_calls, total_eligible_sites)."""
    near = 0
    far = 0
    total = len(trajs) * (t_hi - t_lo + 1) * L
    for seq in trajs:
        for t in range(t_lo, t_hi + 1):
            sa = seq[t - 1]
            sc = seq[t]
            sb = seq[t + 1]
            for i in range(L):
                v = reader_fn(window3(sa, i, L), window3(sc, i, L), window3(sb, i, L))
                if v == +1:
                    near += 1
                elif v == -1:
                    far += 1
    return near, far, total


# ---------------------------------------------------------------------------
# IC1: Exhaustive 512-patch equivariance + Perrin period-4 verification
# ---------------------------------------------------------------------------
def check_ic1_equivariance_and_perrin() -> dict:
    for rname, fn in (("M0", reader_M0), ("Codex", reader_codex)):
        active_patches = 0
        for rA in range(8):
            for rC in range(8):
                for rB in range(8):
                    v = fn(rA, rC, rB)
                    require(v in (-1, 0, +1), f"{rname} invalid output {v}")
                    # Temporal-flip equivariance
                    vt = fn(rB, rC, rA)
                    require(vt == -v, f"{rname} failed T-flip equivariance on {(rA,rC,rB)}")
                    # Spatial-reflection invariance
                    vs = fn(rev3(rA), rev3(rC), rev3(rB))
                    require(vs == v, f"{rname} failed S-reflection invariance on {(rA,rC,rB)}")
                    if v != 0:
                        active_patches += 1
        if rname == "M0":
            m0_active = active_patches
        else:
            codex_active = active_patches

    # Perrin maximal independent sets (no 11 and no 000 on ring) -> exact period 4 in 54R
    tab54 = make_f_table(7)
    perrin_counts = {}
    m0_fires_on_perrin = 0
    codex_p4_near = 0
    codex_p4_far = 0
    for L in (8, 10, 12, 13):
        n_states = 1 << L
        full_ones = n_states - 1
        mis = []
        for s in range(1, n_states):
            if not is_independent_ring(s, L):
                continue
            # Check no 000 on ring (equivalently every 0 has at least one 1 neighbor)
            no_000 = True
            for i in range(L):
                if ((s >> i) & 1) == 0:
                    l = (s >> ((i - 1) % L)) & 1
                    r = (s >> ((i + 1) % L)) & 1
                    if l == 0 and r == 0:
                        no_000 = False
                        break
            if no_000:
                mis.append(s)
                s2 = step_2nd_order(0, s, L, tab54)
                s3 = step_2nd_order(s, s2, L, tab54)
                s4 = step_2nd_order(s2, s3, L, tab54)
                require(s2 == full_ones and s3 == s and s4 == 0, f"Maximal IS failed period-4 at L={L}, s={s}")
                # Check M_0 abstains identically on one full period t=2..5 (using seq of length 7)
                seq = [0, s, s2, s3, s4, s, s2]
                mn, mf, _ = eval_reader_on_trajs([seq], L, 2, 5, reader_M0)
                m0_fires_on_perrin += mn + mf
                cn, cf, _ = eval_reader_on_trajs([seq], L, 2, 5, reader_codex)
                codex_p4_near += cn
                codex_p4_far += cf
        perrin_counts[str(L)] = len(mis)

    require(m0_fires_on_perrin == 0, "M_0 unexpectedly fired on a Perrin period-4 orbit!")
    require(codex_p4_near == codex_p4_far and codex_p4_near > 0, "Codex motif did not balance 1:1 on period-4!")

    return {
        "equivariance_512_patches_passed": True,
        "M0_active_3x3_patches_out_of_512": m0_active,
        "Codex_active_3x3_patches_out_of_512": codex_active,
        "perrin_period4_counts": perrin_counts,
        "M0_fires_on_all_perrin_orbits": m0_fires_on_perrin,
        "Codex_perrin_full_period_near": codex_p4_near,
        "Codex_perrin_full_period_far": codex_p4_far,
    }


# ---------------------------------------------------------------------------
# IC2: Theorem I-2 Blank-Rim Palindrome Periodicity & L=8 s=5 glide reflection
# ---------------------------------------------------------------------------
def check_ic2_periods_and_glide() -> dict:
    tab54 = make_f_table(7)
    summary = {}
    total_checked = 0
    l8_lcm = 1
    l8_unique_periods: List[int] = []

    for L in (8, 10, 12, 13):
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        periods = []
        for s in seeds:
            seq = [0, s]
            P = -1
            for step in range(2, 5000):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
                if seq[step - 1] == 0 and seq[step] == s:
                    P = step - 1
                    break
            require(P > 0, f"Period not found for L={L}, s={s}")
            for t in range(P + 1):
                require(seq[P - t] == seq[t], f"Palindrome X_{{P-t}}==X_t failed at L={L}, s={s}, t={t}")
            periods.append(P)
            total_checked += 1
        uniq = sorted(set(periods))
        if L == 8:
            l8_unique_periods = uniq
            l8_lcm = math.lcm(*uniq)
        summary[str(L)] = {
            "seed_count": len(seeds),
            "min_P": min(periods),
            "median_P": sorted(periods)[len(periods) // 2],
            "max_P": max(periods),
            "unique_period_count": len(uniq),
        }

    # Explicit glide-reflection witness: L=8, s=5 (00000101)
    seq5 = [0, 5]
    for _ in range(2, 30):
        seq5.append(step_2nd_order(seq5[-2], seq5[-1], 8, tab54))
    require(seq5[14] == 0 and seq5[28] == 0 and seq5[29] == 5, "s=5 period-28 / half-blank-14 failed")
    for t in range(15):
        shifted = ((seq5[t] << 4) | (seq5[t] >> 4)) & 0xFF
        require(seq5[14 - t] == shifted, f"Glide reflection X_{{14-t}}==shift4(X_t) failed at t={t}")
    # Check M_0 fires rim-ward at t=4 and far-rim-ward at t=10
    n4, f4, _ = eval_reader_on_trajs([seq5], 8, 4, 4, reader_M0)
    n10, f10, _ = eval_reader_on_trajs([seq5], 8, 10, 10, reader_M0)
    require(n4 == 2 and f4 == 0 and n10 == 0 and f10 == 2, f"Unexpected s=5 M_0 counts: t4=({n4},{f4}), t10=({n10},{f10})")

    return {
        "total_blank_rim_seeds_palindrome_verified": total_checked,
        "by_width": summary,
        "L8_unique_periods": l8_unique_periods,
        "L8_global_lcm_period": l8_lcm,
        "glide_witness_L8_s5": {
            "period_P": 28,
            "half_blank_t": 14,
            "glide_shift4_verified": True,
            "M0_at_t4_near": n4,
            "M0_at_t4_far": f4,
            "M0_at_t10_near": n10,
            "M0_at_t10_far": f10,
        },
    }


# ---------------------------------------------------------------------------
# IC3: Tier 2 positive sweep across L in {8, 10, 12, 13, 14, 15} & sharp t=10 failure
# ---------------------------------------------------------------------------
def check_ic3_positive_and_breakdown() -> dict:
    tab54 = make_f_table(7)
    L_list = (8, 10, 12, 13, 14, 15)
    T_list = (12, 16, 20, 30)
    out = {}
    t20_total_near = 0
    t20_total_far = 0

    for L in L_list:
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        trajs = []
        for s in seeds:
            seq = [0, s]
            for _ in range(2, 16):  # need up to t=14 + 1 = 15 for T=30
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
            trajs.append(seq)

        # Find exact first layer t where M_0 makes a far-rim call
        first_far_t = -1
        for t in range(2, 15):
            _, fc, _ = eval_reader_on_trajs(trajs, L, t, t, reader_M0)
            if fc > 0:
                first_far_t = t
                break
        require(first_far_t == 10, f"Expected M_0 first far-rim call at t=10 for L={L}, got {first_far_t}")

        per_T = {}
        for T in T_list:
            t_hi = (T - 2) // 2
            mn, mf, tot = eval_reader_on_trajs(trajs, L, 2, t_hi, reader_M0)
            cn, cf, _ = eval_reader_on_trajs(trajs, L, 2, t_hi, reader_codex)
            if T <= 20:
                require(mf == 0 and mn > 0, f"M_0 failed exactness at L={L}, T={T}: {mn}/{mf}")
            if T == 20:
                t20_total_near += mn
                t20_total_far += mf
            per_T[str(T)] = {
                "eligible_sites": tot,
                "M0_near": mn,
                "M0_far": mf,
                "M0_acc": round(mn / (mn + mf), 6) if (mn + mf) else 0.0,
                "M0_cov": round((mn + mf) / tot, 6),
                "Codex_near": cn,
                "Codex_far": cf,
                "Codex_acc": round(cn / (cn + cf), 6) if (cn + cf) else 0.0,
                "Codex_cov": round((cn + cf) / tot, 6),
            }
        out[str(L)] = {"seed_count": len(seeds), "M0_first_far_layer": first_far_t, "by_T": per_T}

    require(t20_total_far == 0 and t20_total_near == 3730, f"Unexpected pooled T=20 M_0 total: {t20_total_near}/{t20_total_far}")
    return {
        "widths_tested": list(L_list),
        "total_seeds_across_6_widths": sum(out[str(L)]["seed_count"] for L in L_list),
        "T20_pooled_M0_near": t20_total_near,
        "T20_pooled_M0_far": t20_total_far,
        "by_width": out,
    }


# ---------------------------------------------------------------------------
# IC4: Theorem I-1 Full-Period Exact 50.0% Obstruction at L=8 (P_all = 3,360)
# ---------------------------------------------------------------------------
def check_ic4_full_period_obstruction() -> dict:
    tab54 = make_f_table(7)
    L = 8
    P_all = 3360
    seeds = [x for x in range(1, 256) if is_independent_ring(x, L)]
    m0_near = m0_far = 0
    cx_near = cx_far = 0
    for s in seeds:
        # Compute one minimal period P(s), then scale exact counts by P_all // P(s)
        # AND directly verify P_all % P(s) == 0!
        seq = [0, s]
        P = -1
        for step in range(2, 64):
            seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
            if seq[step - 1] == 0 and seq[step] == s:
                P = step - 1
                break
        require(P > 0 and P_all % P == 0, f"Period mismatch at L=8, s={s}: P={P}")
        mult = P_all // P
        # Need layers t = 1..P (which covers one full period of P consecutive triples (t-1, t, t+1))
        seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
        mn, mf, _ = eval_reader_on_trajs([seq], L, 1, P, reader_M0)
        cn, cf, _ = eval_reader_on_trajs([seq], L, 1, P, reader_codex)
        require(mn == mf and cn == cf, f"Per-orbit period symmetry failed at s={s}")
        m0_near += mn * mult
        m0_far += mf * mult
        cx_near += cn * mult
        cx_far += cf * mult

    require(m0_near == m0_far and m0_near > 0, "Full-period M_0 symmetry failed")
    require(cx_near == cx_far and cx_near > 0, "Full-period Codex symmetry failed")
    total_sites = len(seeds) * L * P_all
    return {
        "L": L,
        "P_all": P_all,
        "total_period_sites": total_sites,
        "M0_near": m0_near,
        "M0_far": m0_far,
        "M0_exact_half": m0_near == m0_far,
        "Codex_near": cx_near,
        "Codex_far": cx_far,
        "Codex_exact_half": cx_near == cx_far,
    }


# ---------------------------------------------------------------------------
# IC5: Reversal/Reflection Rivals & Adverse Controls (R1, R2, A3, A4)
# ---------------------------------------------------------------------------
def check_ic5_rivals_and_controls() -> dict:
    tab54 = make_f_table(7)

    # R1: Time-reversed PH-sub at L=8, 10, 12, 13, T=20 (sparse rim at t=T-1 instead of t=0)
    r1_near = r1_far = 0
    for L in (8, 10, 12, 13):
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        rev_trajs = []
        for s in seeds:
            seq = [0, s]
            for _ in range(2, 20):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
            rev_trajs.append(list(reversed(seq)))
        # Inspect Wing-1 layers t=10..17 (the mirror of Wing-0 t=2..9, nearer to far rim t=19!)
        mn, mf, _ = eval_reader_on_trajs(rev_trajs, L, 10, 17, reader_M0)
        r1_near += mn
        r1_far += mf
    require(r1_near == 0 and r1_far == 1040, f"R1 reversal rival unexpected counts: {r1_near}/{r1_far}")

    # R2: Unconstrained equilibrium TLRU-bulk at L=6, T=20 (all 4,096 cylinders!)
    bulk_trajs = []
    for s0 in range(64):
        for s1 in range(64):
            seq = [s0, s1]
            for _ in range(2, 12):
                seq.append(step_2nd_order(seq[-2], seq[-1], 6, tab54))
            bulk_trajs.append(seq)
    r2_near, r2_far, r2_tot = eval_reader_on_trajs(bulk_trajs, 6, 2, 9, reader_M0)
    require(r2_near == r2_far and r2_near > 0, f"R2 bulk equilibrium failed exact 50%: {r2_near}/{r2_far}")

    # A3: Codex's active 54R Mobius strip (n=13, D=58, X0=0, X1={0,4})
    seq13 = [0, (1 << 0) | (1 << 4)]
    for _ in range(2, 59):
        seq13.append(step_2nd_order(seq13[-2], seq13[-1], 13, tab54))
    # All strictly interior rows j=2..56 (neither rim row j=0 nor j=58 visible in 3x3 window)
    a3_up, a3_down, a3_tot = eval_reader_on_trajs([seq13], 13, 2, 56, reader_M0)
    require(a3_up == a3_down and a3_up > 0, f"A3 Mobius band failed up==down symmetry: {a3_up}/{a3_down}")

    # A4: Non-blank rim PH-S and Janus-S at L=8, T=16 and T=20
    indep8 = [x for x in range(256) if is_independent_ring(x, 8)]
    indep8_set = set(indep8)
    phs_trajs = []
    for s0 in indep8:
        for s1 in range(256):
            seq = [s0, s1]
            for _ in range(2, 20):
                seq.append(step_2nd_order(seq[-2], seq[-1], 8, tab54))
            phs_trajs.append(seq)
    js16 = [s[:16] for s in phs_trajs if s[15] in indep8_set]
    js20 = [s for s in phs_trajs if s[19] in indep8_set]

    a4 = {}
    for label, tr, t_hi in (
        ("PH_S_T16", phs_trajs, 7),
        ("PH_S_T20", phs_trajs, 9),
        ("Janus_S_T16", js16, 7),
        ("Janus_S_T20", js20, 9),
    ):
        mn, mf, tot = eval_reader_on_trajs(tr, 8, 2, t_hi, reader_M0)
        a4[label] = {
            "count": len(tr),
            "M0_near": mn,
            "M0_far": mf,
            "M0_acc": round(mn / (mn + mf), 6) if (mn + mf) else 0.0,
            "M0_cov": round((mn + mf) / tot, 6),
        }

    return {
        "R1_reversed_PH_sub_L8_to_13_T20": {
            "calls_toward_rim0": r1_near,
            "calls_toward_far_rim": r1_far,
            "exact_100pct_inversion": (r1_near == 0 and r1_far == 1040),
        },
        "R2_equilibrium_bulk_L6_T20": {
            "eligible_sites": r2_tot,
            "M0_near": r2_near,
            "M0_far": r2_far,
            "exact_half": (r2_near == r2_far),
        },
        "A3_active_Mobius_n13_D58": {
            "eligible_interior_sites": a3_tot,
            "M0_calls_toward_j0": a3_up,
            "M0_calls_toward_j58": a3_down,
            "exact_balanced_single_rim": (a3_up == a3_down),
        },
        "A4_non_blank_rim_L8": a4,
    }


def run_all() -> dict:
    return {
        "python_optimize_active": not __debug__,
        "IC1_equivariance_and_perrin": check_ic1_equivariance_and_perrin(),
        "IC2_periods_and_glide": check_ic2_periods_and_glide(),
        "IC3_positive_and_breakdown": check_ic3_positive_and_breakdown(),
        "IC4_full_period_obstruction": check_ic4_full_period_obstruction(),
        "IC5_rivals_and_controls": check_ic5_rivals_and_controls(),
    }


def main() -> None:
    out_path = Path(__file__).resolve().parent / "checks_output.json"
    res = run_all()
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    ic1 = res["IC1_equivariance_and_perrin"]
    ic2 = res["IC2_periods_and_glide"]
    ic3 = res["IC3_positive_and_breakdown"]
    ic4 = res["IC4_full_period_obstruction"]
    ic5 = res["IC5_rivals_and_controls"]
    print(f"INTERIOR ACR VERIFICATION PASSED (fail-closed, -O active: {res['python_optimize_active']})")
    print(f"  IC1: 512/512 equivariance OK; M0 fires on Perrin period-4 = {ic1['M0_fires_on_all_perrin_orbits']} (Codex={ic1['Codex_perrin_full_period_near']}/{ic1['Codex_perrin_full_period_far']})")
    print(f"  IC2: {ic2['total_blank_rim_seeds_palindrome_verified']}/1009 seeds verified X_{{P-t}}==X_t; L=8 lcm={ic2['L8_global_lcm_period']}; glide s=5 flips M0 at t=10 ({ic2['glide_witness_L8_s5']['M0_at_t4_near']}/0 -> 0/{ic2['glide_witness_L8_s5']['M0_at_t10_far']})")
    print(f"  IC3: M0 at T=20 across L=8..15 ({ic3['total_seeds_across_6_widths']} seeds): {ic3['T20_pooled_M0_near']}/{ic3['T20_pooled_M0_near']+ic3['T20_pooled_M0_far']} (100.0% acc); first far call = t10 at all 6 widths")
    print(f"  IC4: Full period P_all={ic4['P_all']} at L=8: M0={ic4['M0_near']}/{ic4['M0_far']} (exact 50%), Codex={ic4['Codex_near']}/{ic4['Codex_far']} (exact 50%)")
    print(f"  IC5: R1 reversed={ic5['R1_reversed_PH_sub_L8_to_13_T20']['calls_toward_rim0']}/{ic5['R1_reversed_PH_sub_L8_to_13_T20']['calls_toward_far_rim']} | R2 bulk={ic5['R2_equilibrium_bulk_L6_T20']['M0_near']}/{ic5['R2_equilibrium_bulk_L6_T20']['M0_far']} | A3 Mobius={ic5['A3_active_Mobius_n13_D58']['M0_calls_toward_j0']}/{ic5['A3_active_Mobius_n13_D58']['M0_calls_toward_j58']}")
    for k, v in ic5["A4_non_blank_rim_L8"].items():
        print(f"       A4 {k}: {v['M0_near']}/{v['M0_near']+v['M0_far']} (acc={v['M0_acc']:.4f}, cov={v['M0_cov']:.4f})")


if __name__ == "__main__":
    main()
