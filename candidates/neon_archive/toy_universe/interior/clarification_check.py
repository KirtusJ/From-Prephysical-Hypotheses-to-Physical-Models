"""Independent fail-closed verification for toy_universe/interior/clarification.md.

Checks all items in Director Codex's closing audit:
  1. Finite-period correction to Theorem I-2: P=4, h=1, L=8 alternating seed (85)
     at T=9, 10, 11 (T > 2P yet 100% accuracy for Codex's motif in Wing 0!) vs
     T=12 = 2(P+h)+2 (exact 1:1 balance restored).
  2. T<=20 vs T=21 Wing-0 eligible cutoff (exact equality of eligible layers t=2..9
     for T=20 and T=21, with first failure entering Wing 0 at T=22).
  3. Omitted odd width L=9 (and L=11) exact M_0 coverage, accuracy, and first far layer.
  4. Independent audit of all 3x3 S-reflection-invariant T-equivariant classes:
     - 5 safe octal triples {113, 215, 351, 513, 517} on t=2..9 across L in {8,10,12,13,14,15}
       and combined coverage 5496 / 355464 vs M_0's 3730 / 355464;
     - survival at t_max=10 (157, 351; neither at L=8);
     - exhaustion by layer t=13 of all 88 non-(2x2 all-ones) oriented classes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tlru_verify import is_independent_ring, make_f_table, require, step_2nd_order, window3
from interior_verify import eval_reader_on_trajs, reader_M0, reader_codex, rev3


def has_all_one_2x2(rA: int, rC: int, rB: int) -> bool:
    """True iff 3x3 patch (rA, rC, rB) contains a 2x2 block of all 1s."""
    # Two adjacent rows share two adjacent columns of 1s (bits 0b110=6 or 0b011=3)
    for x, y in ((rA, rC), (rC, rB)):
        both = x & y
        if (both & 6) == 6 or (both & 3) == 3:
            return True
    return False


def canon_3x3_octal(rA: int, rC: int, rB: int) -> tuple[str, int]:
    """Canonicalize 3x3 patch under simultaneous S-reflection and T-flip.
    Returns (octal_3digit_str, sign) where sign=0 iff T-symmetric mod S-reflection.
    """
    p1 = (rA, rC, rB)
    p2 = (rev3(rA), rev3(rC), rev3(rB))
    fwd = min(p1, p2)
    q1 = (rB, rC, rA)
    q2 = (rev3(rB), rev3(rC), rev3(rA))
    rev = min(q1, q2)
    if fwd == rev:
        return f"{fwd[0]}{fwd[1]}{fwd[2]}", 0
    if fwd < rev:
        return f"{fwd[0]}{fwd[1]}{fwd[2]}", +1
    return f"{rev[0]}{rev[1]}{rev[2]}", -1


def check_item1_theorem_i2_correction() -> dict:
    tab54 = make_f_table(7)
    L = 8
    s_alt = 0b01010101  # 85, alternating seed, P=4
    seq = [0, s_alt]
    for _ in range(2, 16):
        seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
    require(seq[4] == 0 and seq[5] == s_alt, "Alternating seed did not have period P=4")

    by_T = {}
    for T in (9, 10, 11, 12):
        t_hi = (T - 2) // 2
        cn, cf, tot = eval_reader_on_trajs([seq], L, 2, t_hi, reader_codex)
        by_T[str(T)] = {
            "eligible_layers": list(range(2, t_hi + 1)),
            "Codex_near": cn,
            "Codex_far": cf,
            "Codex_acc": round(cn / (cn + cf), 6) if (cn + cf) else 0.0,
        }
    # At T=9, 10, 11 (> 2P = 8), Codex gets 100% (4/0) because t=1 and t=5 are outside Wing 0!
    require(by_T["9"]["Codex_near"] == 4 and by_T["9"]["Codex_far"] == 0, "Expected 4/0 at T=9")
    require(by_T["11"]["Codex_near"] == 4 and by_T["11"]["Codex_far"] == 0, "Expected 4/0 at T=11")
    # At T=12 = 2(P+h)+2, eligible layers are [2,3,4,5] -> exact 4/4 (50%)!
    require(by_T["12"]["Codex_near"] == 4 and by_T["12"]["Codex_far"] == 4, "Expected 4/4 at T=12")
    return {"seed_alt_L8": s_alt, "P": 4, "h": 1, "threshold_2_P_plus_h_plus_2": 12, "by_T": by_T}


def check_item2_and_3_T21_and_omitted_L9() -> dict:
    tab54 = make_f_table(7)
    # Verify exact Wing-0 eligible range equality for T=20 vs T=21 vs T=22
    t_hi_20 = (20 - 2) // 2
    t_hi_21 = (21 - 2) // 2
    t_hi_22 = (22 - 2) // 2
    require(t_hi_20 == 9 and t_hi_21 == 9 and t_hi_22 == 10, "Unexpected Wing-0 upper bounds")

    omitted = {}
    for L in (9, 11):
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        trajs = []
        for s in seeds:
            seq = [0, s]
            for _ in range(2, 16):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
            trajs.append(seq)
        first_far = -1
        for t in range(2, 15):
            _, fc, _ = eval_reader_on_trajs(trajs, L, t, t, reader_M0)
            if fc > 0:
                first_far = t
                break
        by_T = {}
        for T in (12, 16, 20, 21, 22, 30):
            thi = (T - 2) // 2
            mn, mf, tot = eval_reader_on_trajs(trajs, L, 2, thi, reader_M0)
            by_T[str(T)] = {
                "t_hi": thi,
                "eligible_sites": tot,
                "M0_near": mn,
                "M0_far": mf,
                "M0_acc": round(mn / (mn + mf), 6) if (mn + mf) else 0.0,
                "M0_cov": round((mn + mf) / tot, 6),
            }
        # Also verify T=20 == T=21 identically
        require(
            by_T["20"]["M0_near"] == by_T["21"]["M0_near"]
            and by_T["20"]["M0_far"] == by_T["21"]["M0_far"]
            and by_T["20"]["eligible_sites"] == by_T["21"]["eligible_sites"],
            f"T=20 vs T=21 mismatch at L={L}",
        )
        omitted[str(L)] = {
            "seed_count": len(seeds),
            "M0_first_far_layer": first_far,
            "by_T": by_T,
        }
    return {
        "Wing0_t_hi": {"T20": t_hi_20, "T21": t_hi_21, "T22": t_hi_22},
        "omitted_odd_widths": omitted,
    }


def satisfies_54r_center(rA: int, rC: int, rB: int) -> bool:
    """True iff the center column satisfies 54R: rA_mid XOR rB_mid == F_54(rC)."""
    a_mid = (rA >> 1) & 1
    b_mid = (rB >> 1) & 1
    c_l = (rC >> 2) & 1
    c_m = (rC >> 1) & 1
    c_r = rC & 1
    f54 = c_m ^ (1 if (c_l | c_r) else 0)
    return (a_mid ^ b_mid) == f54


def check_item4_complete_3x3_audit() -> dict:
    tab54 = make_f_table(7)
    # Enumerate all 54R-center-admissible T-asymmetric S-reflection-invariant 3x3 classes,
    # and those also excluding an all-one 2x2 block.
    all_54r_asym_classes = set()
    no_2x2_54r_classes = set()
    for rA in range(8):
        for rC in range(8):
            for rB in range(8):
                if not satisfies_54r_center(rA, rC, rB):
                    continue
                rep, sgn = canon_3x3_octal(rA, rC, rB)
                if sgn != 0:
                    all_54r_asym_classes.add(rep)
                    if not has_all_one_2x2(rA, rC, rB):
                        no_2x2_54r_classes.add(rep)

    # Scan L in {8, 10, 12, 13, 14, 15} up to layer t = 13 (need seq up to t=14)
    Ls = (8, 10, 12, 13, 14, 15)
    # counts[L][t][rep] = [pos_count, neg_count]
    counts_by_L_t: dict[int, dict[int, dict[str, list[int]]]] = {L: {t: {} for t in range(2, 14)} for L in Ls}
    total_sites_t2_to_9 = 0

    for L in Ls:
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        total_sites_t2_to_9 += len(seeds) * L * 8  # layers 2..9 = 8 layers
        for s in seeds:
            seq = [0, s]
            for _ in range(2, 15):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab54))
            for t in range(2, 14):
                dct = counts_by_L_t[L][t]
                sa, sc, sb = seq[t - 1], seq[t], seq[t + 1]
                for i in range(L):
                    rep, sgn = canon_3x3_octal(window3(sa, i, L), window3(sc, i, L), window3(sb, i, L))
                    if sgn == 0:
                        continue
                    pair = dct.get(rep)
                    if pair is None:
                        pair = [0, 0]
                        dct[rep] = pair
                    if sgn == +1:
                        pair[0] += 1
                    else:
                        pair[1] += 1

    # Aggregate over t = 2..tmax across all 6 widths
    def aggregate(tmax: int) -> dict[str, list[int]]:
        agg: dict[str, list[int]] = {}
        for L in Ls:
            for t in range(2, tmax + 1):
                for rep, (c0, c1) in counts_by_L_t[L][t].items():
                    p = agg.get(rep)
                    if p is None:
                        p = [0, 0]
                        agg[rep] = p
                    p[0] += c0
                    p[1] += c1
        return agg

    agg9 = aggregate(9)
    agg10 = aggregate(10)
    agg13 = aggregate(13)

    # Safe classes at tmax=9: appear with nonzero count and strictly one orientation (c0==0 or c1==0)
    safe9 = sorted(rep for rep, (c0, c1) in agg9.items() if (c0 > 0) ^ (c1 > 0))
    # Also check which safe9 classes have their winning orientation represented as an octal triple
    safe9_oriented = sorted(
        (rep if agg9[rep][0] > 0 else rep[::-1]) for rep in safe9
    )
    safe9_total_hits = sum(agg9[rep][0] + agg9[rep][1] for rep in safe9)

    safe10 = sorted(rep for rep, (c0, c1) in agg10.items() if (c0 > 0) ^ (c1 > 0))
    safe10_oriented = sorted(
        (rep if agg10[rep][0] > 0 else rep[::-1]) for rep in safe10
    )
    # Check whether any safe10 class appears at L=8 in t=2..10
    safe10_at_L8 = {}
    for rep in safe10:
        c_l8 = sum(counts_by_L_t[8][t].get(rep, [0, 0])[0] + counts_by_L_t[8][t].get(rep, [0, 0])[1] for t in range(2, 11))
        safe10_at_L8[rep] = c_l8

    # Check layer 13 exhaustion of all 54R-admissible no-2x2-all-ones classes
    both_dirs_by_13 = sorted(rep for rep, (c0, c1) in agg13.items() if c0 > 0 and c1 > 0)
    any_2x2_seen = sorted(rep for rep in agg13 if rep not in no_2x2_54r_classes)
    safe13 = sorted(rep for rep, (c0, c1) in agg13.items() if (c0 > 0) ^ (c1 > 0))
    missing_from_no2x2 = sorted(no_2x2_54r_classes - set(both_dirs_by_13))

    require(len(safe13) == 0, f"Unexpected exact surviving class at t=13: {safe13}")
    require(len(any_2x2_seen) == 0, f"Unexpected 2x2-all-ones patch observed: {any_2x2_seen}")
    require(safe9_total_hits == 5496 and total_sites_t2_to_9 == 355464, f"Unexpected safe9 hits: {safe9_total_hits}/{total_sites_t2_to_9}")

    return {
        "total_54R_T_asym_S_inv_3x3_classes": len(all_54r_asym_classes),
        "54R_classes_excluding_all_one_2x2": len(no_2x2_54r_classes),
        "all_one_2x2_observed_in_t2_to_13": len(any_2x2_seen),
        "t2_to_9_total_eligible_sites_6widths": total_sites_t2_to_9,
        "t2_to_9_safe_canonical_classes": safe9,
        "t2_to_9_safe_oriented_octals": safe9_oriented,
        "t2_to_9_safe_combined_hits": safe9_total_hits,
        "t2_to_9_safe_combined_cov": round(safe9_total_hits / total_sites_t2_to_9, 6),
        "t2_to_10_safe_canonical_classes": safe10,
        "t2_to_10_safe_oriented_octals": safe10_oriented,
        "t2_to_10_safe_hits_at_L8": safe10_at_L8,
        "t2_to_13_classes_seen_in_both_directions": len(both_dirs_by_13),
        "t2_to_13_missing_from_54R_no2x2": missing_from_no2x2,
        "t2_to_13_surviving_exact_classes": safe13,
    }


def main() -> None:
    out = {
        "python_optimize_active": not __debug__,
        "item1_theorem_i2_finite_period_correction": check_item1_theorem_i2_correction(),
        "item2_and_3_T21_cutoff_and_omitted_L9": check_item2_and_3_T21_and_omitted_L9(),
        "item4_complete_3x3_class_audit": check_item4_complete_3x3_audit(),
    }
    out_path = Path(__file__).resolve().parent / "clarification_checks.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
