"""Fail-closed exact Python verification suite for toy_universe/selection/.

Verifies:
  - SEL-1: TLRU-bulk (54R, L=6, T=6 vs T=7): unlabeled D6xZ2 class counts (237, 240),
           exact rational projective inconsistency TV(marg_6(mu_iso_7), mu_iso_6) = 39/395,
           spurious spatial MI under mu_iso vs exact 0 under mu_lab, and exact count of
           47 D6xZ2-invariant projective Phi-orbit families (simplex dim = 46).
  - SEL-2: Janus-S (54R, L=8, T=10): 176 unlabeled D8xZ2 classes, natural Bayes sign-flip
           between mu_lab (past > fut) and mu_iso (fut > past), 74/176 negative-U_asym classes,
           and explicit strictly positive D8xZ2-invariant mu_adv reversing U_asym to -0.7855.
  - SEL-3: Measure-free support invariance on 54R PH-sub (L=8, 7 D_8 classes):
           Acc(M_0) = 1.0000 identically for all positive measures at T=20,21;
           Acc(M_0) = 0.5000 identically for all positive measures over P_all=3360;
           explicit sensitivity range [0.502, 0.995] at T=30 across strictly positive D_8 measures.

Zero Python `assert` statements; fails closed via `require()` even under `python -O`.
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "interior"))
from tlru_verify import is_independent_ring, make_f_table, require, step_2nd_order, window3
from interior_verify import reader_M0

TAB54 = make_f_table(7)


def rot_ring(x: int, k: int, L: int) -> int:
    k %= L
    mask = (1 << L) - 1
    return ((x << k) | (x >> (L - k))) & mask


def rev_ring(x: int, L: int) -> int:
    out = 0
    for i in range(L):
        if (x >> i) & 1:
            out |= 1 << (L - 1 - i)
    return out


def canonical_cylinder(seq: Tuple[int, ...], L: int, include_tau: bool = True) -> Tuple[int, ...]:
    candidates = []
    seqs = (seq, tuple(reversed(seq))) if include_tau else (seq,)
    for s in seqs:
        for flip in (False, True):
            s2 = tuple(rev_ring(x, L) for x in s) if flip else s
            for k in range(L):
                candidates.append(tuple(rot_ring(x, k, L) for x in s2))
    return min(candidates)


def weighted_entropy(weights: Dict) -> float:
    tot = sum(weights.values())
    if tot <= 0:
        return 0.0
    h = 0.0
    for w in weights.values():
        if w > 0:
            p = float(w) / float(tot)
            h -= p * math.log2(p)
    return h


def weighted_record_metrics(
    trajs: List[Tuple[int, ...]],
    weights: List[Fraction],
    L: int,
    t: int,
    dt: int,
) -> dict:
    cnt = [[Fraction(0), Fraction(0)] for _ in range(8)]
    for seq, w in zip(trajs, weights):
        st = seq[t]
        se = seq[t + dt]
        for i in range(L):
            r = window3(st, i, L)
            e = (se >> i) & 1
            cnt[r][e] += w
    tot = sum(cnt[r][0] + cnt[r][1] for r in range(8))
    require(tot > 0, "Zero total weight")
    e0 = sum(cnt[r][0] for r in range(8))
    e1 = sum(cnt[r][1] for r in range(8))
    he = weighted_entropy({0: e0, 1: e1})
    hr = weighted_entropy({r: cnt[r][0] + cnt[r][1] for r in range(8)})
    hre = weighted_entropy({(r, e): cnt[r][e] for r in range(8) for e in (0, 1)})
    mi = max(0.0, hr + he - hre)
    u = mi / he if he > 1e-15 else 0.0
    bayes_frac = sum(max(cnt[r][0], cnt[r][1]) for r in range(8)) / tot
    return {
        "U": round(u, 6),
        "bayes_rational": f"{bayes_frac.numerator}/{bayes_frac.denominator}",
        "bayes_acc": round(float(bayes_frac), 6),
    }


def check_sel1_bulk_projective() -> dict:
    L = 6
    n = 64
    N = 4096
    cyl7 = []
    for s0 in range(n):
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, 7):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, TAB54))
            cyl7.append(tuple(seq))
    cyl6 = [s[:6] for s in cyl7]

    cls6 = defaultdict(list)
    for idx, s in enumerate(cyl6):
        cls6[canonical_cylinder(s, L, include_tau=True)].append(idx)
    cls7 = defaultdict(list)
    for idx, s in enumerate(cyl7):
        cls7[canonical_cylinder(s, L, include_tau=True)].append(idx)

    require(len(cls6) == 237 and len(cls7) == 240, f"Unexpected class counts: {len(cls6)}, {len(cls7)}")

    w6_iso = [Fraction(0)] * N
    for idxs in cls6.values():
        w = Fraction(1, len(cls6) * len(idxs))
        for idx in idxs:
            w6_iso[idx] = w
    w7_iso = [Fraction(0)] * N
    for idxs in cls7.values():
        w = Fraction(1, len(cls7) * len(idxs))
        for idx in idxs:
            w7_iso[idx] = w

    tv_proj = Fraction(1, 2) * sum(abs(w7_iso[i] - w6_iso[i]) for i in range(N))
    n_diff = sum(1 for i in range(N) if w7_iso[i] != w6_iso[i])
    require(tv_proj == Fraction(39, 395) and n_diff == 4096, f"Unexpected projective TV: {tv_proj}, diff={n_diff}")

    # Spatial MI_blk2 at t=2 under mu_iso(T=6) vs mu_lab
    blk_iso = defaultdict(Fraction)
    bx_iso = defaultdict(Fraction)
    by_iso = defaultdict(Fraction)
    for idx, s in enumerate(cyl6):
        w = w6_iso[idx]
        x = (((s[2] >> 0) & 1) << 1) | ((s[2] >> 1) & 1)
        y = (((s[2] >> 3) & 1) << 1) | ((s[2] >> 4) & 1)
        blk_iso[(x, y)] += w
        bx_iso[x] += w
        by_iso[y] += w
    mi_iso = weighted_entropy(bx_iso) + weighted_entropy(by_iso) - weighted_entropy(blk_iso)
    # Check exact non-uniformity of blk_iso cell (0,0) vs 1/16
    p00 = blk_iso[(0, 0)]
    require(p00 != Fraction(1, 16) and mi_iso > 0.005, f"Expected broken product independence under mu_iso: p00={p00}, mi={mi_iso}")

    # Exact count of D6xZ2-invariant projective Phi-orbit families on N=4096
    phi = [0] * N
    for s0 in range(n):
        for s1 in range(n):
            phi[(s0 << L) | s1] = (s1 << L) | step_2nd_order(s0, s1, L, TAB54)
    vis = [False] * N
    orbits = []
    for st in range(N):
        if not vis[st]:
            orb = []
            cur = st
            while not vis[cur]:
                vis[cur] = True
                orb.append(cur)
                cur = phi[cur]
            orbits.append(orb)

    orb_reps = set()
    for orb in orbits:
        best = 1 << 30
        for st in orb:
            a, b = st >> L, st & 63
            for aa, bb in ((a, b), (b, a)):
                for flip in (False, True):
                    a1 = rev_ring(aa, L) if flip else aa
                    b1 = rev_ring(bb, L) if flip else bb
                    for k in range(L):
                        code = (rot_ring(a1, k, L) << L) | rot_ring(b1, k, L)
                        if code < best:
                            best = code
        orb_reps.add(best)
    require(len(orbits) == 268 and len(orb_reps) == 47, f"Unexpected orbit family count: {len(orbits)}, {len(orb_reps)}")

    return {
        "L": L,
        "labeled_cylinders": N,
        "unlabeled_D6xZ2_classes_T6": len(cls6),
        "unlabeled_D6xZ2_classes_T7": len(cls7),
        "projective_TV_rational": f"{tv_proj.numerator}/{tv_proj.denominator}",
        "projective_TV_float": round(float(tv_proj), 6),
        "projective_differing_histories": n_diff,
        "mu_iso_T6_blk2_p00_rational": f"{p00.numerator}/{p00.denominator}",
        "mu_iso_T6_spatial_MI_blk2": round(mi_iso, 6),
        "phi_orbits_total": len(orbits),
        "projective_D6xZ2_orbit_families": len(orb_reps),
        "projective_simplex_dimension": len(orb_reps) - 1,
    }


def check_sel2_janus_S_sign_reversal() -> dict:
    L, T = 8, 10
    n = 256
    indep = {x for x in range(n) if is_independent_ring(x, L)}
    janus = []
    for s0 in sorted(indep):
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, T):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, TAB54))
            if seq[T - 1] in indep:
                janus.append(tuple(seq))

    cls = defaultdict(list)
    for idx, s in enumerate(janus):
        cls[canonical_cylinder(s, L, include_tau=True)].append(idx)
    require(len(janus) == 3965 and len(cls) == 176, f"Unexpected Janus-S size/classes: {len(janus)}, {len(cls)}")

    w_lab = [Fraction(1, len(janus))] * len(janus)
    w_iso = [Fraction(0)] * len(janus)
    for idxs in cls.values():
        w = Fraction(1, len(cls) * len(idxs))
        for idx in idxs:
            w_iso[idx] = w

    mp_lab = weighted_record_metrics(janus, w_lab, L, 3, -2)
    mf_lab = weighted_record_metrics(janus, w_lab, L, 3, +2)
    mp_iso = weighted_record_metrics(janus, w_iso, L, 3, -2)
    mf_iso = weighted_record_metrics(janus, w_iso, L, 3, +2)

    # Confirm exact natural Bayes sign flip between mu_lab (past > fut) and mu_iso (fut > past)!
    require(mp_lab["bayes_acc"] > mf_lab["bayes_acc"], "Expected mu_lab Bayes past > fut")
    require(mp_iso["bayes_acc"] < mf_iso["bayes_acc"], "Expected mu_iso Bayes fut > past (sign flip!)")

    # Find all negative-U_asym classes & pick deterministic strongest negative class (minimum canonical rep on tie)
    neg_count = 0
    best_key = None
    best_asym = 0.0
    for rep in sorted(cls.keys()):
        idxs = cls[rep]
        sub = [janus[i] for i in idxs]
        ws = [Fraction(1, len(idxs))] * len(idxs)
        up = weighted_record_metrics(sub, ws, L, 3, -2)["U"]
        uf = weighted_record_metrics(sub, ws, L, 3, +2)["U"]
        asym = up - uf
        if asym < -1e-6:
            neg_count += 1
            if asym < best_asym - 1e-12:
                best_asym = asym
                best_key = rep

    require(neg_count == 74 and best_key is not None, f"Unexpected neg_count={neg_count}")
    target_set = set(cls[best_key])
    # Strictly positive D8xZ2-invariant mu_adv: 99/100 on target class + 1/100 uniform mu_lab across all 3965
    w_adv = [
        Fraction(1, 100 * len(janus)) + (Fraction(99, 100 * len(target_set)) if i in target_set else Fraction(0))
        for i in range(len(janus))
    ]
    require(all(w > 0 for w in w_adv) and sum(w_adv) == 1, "mu_adv not a valid strictly positive probability measure")
    # Verify exact D8xZ2 invariance of w_adv (constant on every isomorphism class)
    for idxs in cls.values():
        w0 = w_adv[idxs[0]]
        require(all(w_adv[i] == w0 for i in idxs), "mu_adv failed D8xZ2 invariance")

    mp_adv = weighted_record_metrics(janus, w_adv, L, 3, -2)
    mf_adv = weighted_record_metrics(janus, w_adv, L, 3, +2)
    u_asym_adv = round(mp_adv["U"] - mf_adv["U"], 6)
    require(u_asym_adv < -0.5, f"Expected strong negative U_asym under mu_adv, got {u_asym_adv}")

    return {
        "labeled_count": len(janus),
        "unlabeled_D8xZ2_classes": len(cls),
        "simplex_dimension": len(cls) - 1,
        "mu_lab": {"past": mp_lab, "fut": mf_lab, "U_asym": round(mp_lab["U"] - mf_lab["U"], 6)},
        "mu_iso": {"past": mp_iso, "fut": mf_iso, "U_asym": round(mp_iso["U"] - mf_iso["U"], 6)},
        "natural_bayes_sign_flip_mu_lab_vs_mu_iso": True,
        "negative_U_asym_class_count": neg_count,
        "strongest_negative_class_size": len(target_set),
        "strongest_negative_class_rep_s0_s1": [best_key[0], best_key[1]],
        "mu_adv_strictly_positive_D8xZ2_inv": {
            "past": mp_adv,
            "fut": mf_adv,
            "U_asym": u_asym_adv,
            "sign_reversed_vs_mu_lab": True,
        },
    }


def check_sel3_support_invariance_and_sensitivity() -> dict:
    L = 8
    seeds = [x for x in range(1, 256) if is_independent_ring(x, L)]
    trajs = []
    periods = []
    for s in seeds:
        seq = [0, s]
        P = -1
        for step in range(2, 64):
            seq.append(step_2nd_order(seq[-2], seq[-1], L, TAB54))
            if P < 0 and seq[step - 1] == 0 and seq[step] == s:
                P = step - 1
        require(P > 0 and 3360 % P == 0, f"Unexpected period for s={s}")
        trajs.append(tuple(seq))
        periods.append(P)

    cls = defaultdict(list)
    for idx, s in enumerate(trajs):
        cls[canonical_cylinder(s[:16], L, include_tau=False)].append(idx)
    require(len(trajs) == 46 and len(cls) == 7, f"Unexpected PH-sub L=8 classes: {len(trajs)}, {len(cls)}")

    # Per-class M_0 counts at T=20 (t=2..9), T=30 (t=2..14), and full period P_all=3360
    per_class = {}
    t20_all_zero_far = True
    t20_firing_classes = 0
    fp_all_exact_half = True
    class_t30_rates = []
    for rep in sorted(cls.keys()):
        idxs = cls[rep]
        # Representative trajectory (all members of D_8 class have identical counts!)
        seq = trajs[idxs[0]]
        P = periods[idxs[0]]
        mult = 3360 // P

        def m0_counts(t_lo: int, t_hi: int) -> Tuple[int, int]:
            n_c = f_c = 0
            for t in range(t_lo, t_hi + 1):
                for i in range(L):
                    v = reader_M0(window3(seq[t - 1], i, L), window3(seq[t], i, L), window3(seq[t + 1], i, L))
                    if v == 1:
                        n_c += 1
                    elif v == -1:
                        f_c += 1
            return n_c, f_c

        n20, f20 = m0_counts(2, 9)
        n30, f30 = m0_counts(2, 14)
        nfp, ffp = m0_counts(1, P)
        nfp *= mult
        ffp *= mult
        if f20 != 0:
            t20_all_zero_far = False
        if n20 > 0:
            t20_firing_classes += 1
        if nfp != ffp:
            fp_all_exact_half = False
        if n30 + f30 > 0:
            class_t30_rates.append((n30 / (n30 + f30), rep[1], n30, f30, len(idxs)))
        per_class[f"seed_{rep[1]}"] = {
            "orbit_size": len(idxs),
            "period_P": P,
            "T20_near_far": [n20, f20],
            "T30_near_far": [n30, f30],
            "P3360_near_far": [nfp, ffp],
        }

    require(t20_all_zero_far and t20_firing_classes == 2, "Expected measure-free exact 1.000 at T=20")
    require(fp_all_exact_half, "Expected measure-free exact 0.500 over P_all=3360")
    class_t30_rates.sort()
    require(
        abs(class_t30_rates[0][0] - 0.5) < 1e-12 and abs(class_t30_rates[-1][0] - 1.0) < 1e-12,
        f"Expected T=30 per-class accuracy span [0.5, 1.0], got {class_t30_rates}",
    )

    # Explicit strictly positive D_8-invariant measures at T=30 pushing accuracy near 0.5 vs near 1.0
    # Mix 99/100 on low-acc class (seed 5: 2/2) + 1/100 uniform over 7 classes vs 99/100 on high-acc class (seed 1: 2/0)
    low_seed = class_t30_rates[0][1]
    high_seed = class_t30_rates[-1][1]
    def eval_t30_mixed(target_seed: int) -> Tuple[Fraction, float]:
        num = Fraction(0)
        den = Fraction(0)
        for rep, idxs in cls.items():
            w_cls = Fraction(1, 700) + (Fraction(99, 100) if rep[1] == target_seed else Fraction(0))
            info = per_class[f"seed_{rep[1]}"]
            n30, f30 = info["T30_near_far"]
            num += w_cls * n30
            den += w_cls * (n30 + f30)
        frac = num / den
        return frac, round(float(frac), 6)

    low_f, low_acc = eval_t30_mixed(low_seed)
    high_f, high_acc = eval_t30_mixed(high_seed)
    require(low_acc < 0.505 and high_acc > 0.995, f"Unexpected T=30 sensitivity span: {low_acc}..{high_acc}")

    return {
        "L": L,
        "labeled_seeds": len(trajs),
        "unlabeled_D8_classes": len(cls),
        "T20_measure_free_exact_100pct": t20_all_zero_far,
        "T20_firing_class_count": t20_firing_classes,
        "P3360_measure_free_exact_50pct": fp_all_exact_half,
        "T30_class_acc_min": class_t30_rates[0][0],
        "T30_class_acc_max": class_t30_rates[-1][0],
        "T30_strictly_positive_low_measure_acc": low_acc,
        "T30_strictly_positive_low_rational": f"{low_f.numerator}/{low_f.denominator}",
        "T30_strictly_positive_high_measure_acc": high_acc,
        "T30_strictly_positive_high_rational": f"{high_f.numerator}/{high_f.denominator}",
        "per_class": per_class,
    }


def run_all() -> dict:
    return {
        "python_optimize_active": not __debug__,
        "SEL1_bulk_projective_L6": check_sel1_bulk_projective(),
        "SEL2_janus_S_sign_reversal_L8_T10": check_sel2_janus_S_sign_reversal(),
        "SEL3_support_invariance_PH_sub_L8": check_sel3_support_invariance_and_sensitivity(),
    }


def main() -> None:
    out_path = Path(__file__).resolve().parent / "checks_output.json"
    res = run_all()
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    s1 = res["SEL1_bulk_projective_L6"]
    s2 = res["SEL2_janus_S_sign_reversal_L8_T10"]
    s3 = res["SEL3_support_invariance_PH_sub_L8"]
    print(f"SELECTION ACR VERIFICATION PASSED (fail-closed, -O active: {res['python_optimize_active']})")
    print(
        f"  SEL-1 Bulk L=6: D6xZ2 classes T6={s1['unlabeled_D6xZ2_classes_T6']}, T7={s1['unlabeled_D6xZ2_classes_T7']} | "
        f"proj TV={s1['projective_TV_rational']} ({s1['projective_TV_float']}) | mu_iso MI_blk2={s1['mu_iso_T6_spatial_MI_blk2']} | "
        f"projective orbit families={s1['projective_D6xZ2_orbit_families']} (dim={s1['projective_simplex_dimension']})"
    )
    print(
        f"  SEL-2 Janus-S L=8,T=10: {s2['unlabeled_D8xZ2_classes']} classes | "
        f"mu_lab U_asym={s2['mu_lab']['U_asym']:+.6f} Bayes={s2['mu_lab']['past']['bayes_acc']:.5f}/{s2['mu_lab']['fut']['bayes_acc']:.5f} | "
        f"mu_iso U_asym={s2['mu_iso']['U_asym']:+.6f} Bayes={s2['mu_iso']['past']['bayes_acc']:.5f}/{s2['mu_iso']['fut']['bayes_acc']:.5f} (SIGN FLIP!) | "
        f"mu_adv U_asym={s2['mu_adv_strictly_positive_D8xZ2_inv']['U_asym']:+.6f} ({s2['negative_U_asym_class_count']}/176 neg classes)"
    )
    print(
        f"  SEL-3 PH-sub L=8 ({s3['unlabeled_D8_classes']} classes): T20 exact 100% measure-free={s3['T20_measure_free_exact_100pct']} | "
        f"P3360 exact 50% measure-free={s3['P3360_measure_free_exact_50pct']} | "
        f"T30 strictly positive measure span=[{s3['T30_strictly_positive_low_measure_acc']}, {s3['T30_strictly_positive_high_measure_acc']}]"
    )


if __name__ == "__main__":
    main()
