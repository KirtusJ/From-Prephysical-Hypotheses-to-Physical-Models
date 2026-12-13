"""Exploratory study for the bounded interior-reader ACR (toy_universe/interior/).

Measures on 54R (and 22R comparison) across L in {8, 10, 12, 13}:
  1. Exact Blank-Rim Palindrome Periodicity P(a) for all sparse seeds a in G_L \ {0},
     verifying X_{P-t} == X_t identically for every seed!
  2. Performance of Codex's (111 / 010 / 000) 3x3 motif across ALL rim-blind
     interior Wing-0 layers (h < t < (T-1)/2) with NO edge-counting to the rim.
  3. Exhaustive scan of equivariant local motifs of shapes (h=1,w=1) [3x3],
     (h=1,w=2) [3x5], and (h=2,w=1) [5x3] across L=8, 10, 12, 13 and T=12, 16, 20, 40,
     checking transfer across widths L (no single-size fitting!) and collapse as T grows.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tlru_verify import is_independent_ring, make_f_table, step_2nd_order


def orbit_period_blank_rim(seed: int, L: int, table: list[list[int]], max_steps: int = 20000) -> int:
    """Find exact minimal period P of (0, seed) under 2nd-order RCA and verify X_{P-t} == X_t."""
    seq = [0, seed]
    for step in range(2, max_steps + 2):
        nxt = step_2nd_order(seq[-2], seq[-1], L, table)
        seq.append(nxt)
        if seq[step - 1] == 0 and seq[step] == seed:
            P = step - 1
            # Verify exact palindrome X_{P-t} == X_t for all 0 <= t <= P
            for t in range(P + 1):
                if seq[P - t] != seq[t]:
                    raise RuntimeError(f"Palindrome failed at L={L}, seed={seed}, P={P}, t={t}")
            return P
    return -1


def extract_patch(seq: list[int], t: int, i: int, L: int, h: int, w: int) -> tuple[int, ...]:
    """Return tuple of (2h+1) rows, each a (2w+1)-bit integer centered at (t, i)."""
    rows = []
    for dt in range(-h, h + 1):
        mask = seq[t + dt]
        row_bits = 0
        for dx in range(-w, w + 1):
            bit = (mask >> ((i + dx) % L)) & 1
            row_bits = (row_bits << 1) | bit
        rows.append(row_bits)
    return tuple(rows)


def flip_S(patch: tuple[int, ...], width_bits: int) -> tuple[int, ...]:
    out = []
    for r in patch:
        rev = 0
        for b in range(width_bits):
            rev = (rev << 1) | ((r >> b) & 1)
        out.append(rev)
    return tuple(out)


def flip_T(patch: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(reversed(patch))


def canonical_oriented_key(patch: tuple[int, ...], width_bits: int) -> tuple[tuple[int, ...], int]:
    """Canonicalize up to spatial reflection S and temporal flip T.
    Returns (canon_rep, sign) where:
      sign == 0  iff patch is T-symmetric (modulo S-reflection) -> MUST ABSTAIN!
      sign == +1 iff patch belongs to canon_rep's '+' orientation
      sign == -1 iff patch belongs to canon_rep's '-' orientation (T-flip of '+')
    """
    p_s = min(patch, flip_S(patch, width_bits))
    pt = flip_T(patch)
    pt_s = min(pt, flip_S(pt, width_bits))
    if p_s == pt_s:
        return p_s, 0
    if p_s < pt_s:
        return p_s, +1
    return pt_s, -1


def scan_periods(rule_id: int, name: str, L_list=(8, 10, 12, 13)) -> None:
    tab = make_f_table(rule_id)
    print(f"\n=== Blank-Rim Orbit Periods P(a) for {name} (sparse a in G_L \\ {{0}}) ===")
    for L in L_list:
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        periods = [orbit_period_blank_rim(s, L, tab) for s in seeds]
        # Verify all periods found
        unfound = sum(1 for p in periods if p < 0)
        valid_p = sorted(p for p in periods if p > 0)
        med = valid_p[len(valid_p) // 2]
        print(
            f"  L={L:2d} (|seeds|={len(seeds):3d}): unfound={unfound}, "
            f"min_P={valid_p[0]}, p10={valid_p[len(valid_p)//10]}, median_P={med}, "
            f"p90={valid_p[9*len(valid_p)//10]}, max_P={valid_p[-1]}"
        )


def test_motifs(rule_id: int, name: str, h: int, w: int, L_list=(8, 10, 12, 13), T_list=(12, 16, 20, 30, 60)):
    tab = make_f_table(rule_id)
    width_bits = 2 * w + 1
    # Codex's 3x3 motif: (111, 010, 000) -> (7, 2, 0) when h=1, w=1
    codex_key, codex_sign = canonical_oriented_key((7, 2, 0), 3) if (h == 1 and w == 1) else (None, 0)

    print(f"\n=== Rim-Blind Interior Scan: {name}, patch ({2*h+1}x{2*w+1}) ===")
    # Collect per-(L, T) counts of (canon_key -> [count_sign_pos, count_sign_neg]) on Wing 0: h < t < (T-1)/2
    stats: dict[tuple[int, int], dict] = {}
    for L in L_list:
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        T_max = max(T_list)
        trajs = []
        for s in seeds:
            seq = [0, s]
            for _ in range(2, T_max):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab))
            trajs.append(seq)

        for T in T_list:
            # Eligible rim-blind Wing-0 layers: t >= h + 1 and t < (T - 1) / 2
            # Wait: also ensure t + h < T - 1 (no visibility of far rim either!)
            # Since t < (T-1)/2, t + h < T - 1 holds automatically whenever T >= 2h + 3.
            t_lo = h + 1
            t_hi = (T - 2) // 2  # largest integer strictly less than (T-1)/2
            if t_hi < t_lo:
                continue
            counts: dict[tuple[int, ...], list[int]] = {}
            total_sites = 0
            for seq in trajs:
                for t in range(t_lo, t_hi + 1):
                    for i in range(L):
                        total_sites += 1
                        p = extract_patch(seq, t, i, L, h, w)
                        key, sgn = canonical_oriented_key(p, width_bits)
                        if sgn == 0:
                            continue
                        pair = counts.get(key)
                        if pair is None:
                            pair = [0, 0]
                            counts[key] = pair
                        if sgn == +1:
                            pair[0] += 1
                        else:
                            pair[1] += 1
            stats[(L, T)] = {"total_sites": total_sites, "counts": counts, "t_range": (t_lo, t_hi)}

    # Report Codex motif if 3x3
    if codex_key is not None:
        print("  [Codex 3x3 motif (111 / 010 / 000) across ALL rim-blind Wing-0 layers, NO edge count:]")
        for T in T_list:
            parts = []
            for L in L_list:
                if (L, T) not in stats:
                    continue
                st = stats[(L, T)]
                c = st["counts"].get(codex_key, [0, 0])
                near_c = c[0] if codex_sign == +1 else c[1]
                far_c = c[1] if codex_sign == +1 else c[0]
                tot = near_c + far_c
                acc = (near_c / tot) if tot else 0.0
                cov = tot / st["total_sites"]
                parts.append(f"L{L}:{near_c}/{tot}({acc:.3f},cov={cov:.3f})")
            if parts:
                print(f"    T={T:2d} (t={stats[(L_list[0], T)]['t_range'][0]}..{stats[(L_list[0], T)]['t_range'][1]}): " + " | ".join(parts))

    # Find top transferable motifs at T=16 and T=20 that have >=90% accuracy across ALL L in L_list
    for T_chk in (12, 16, 20, 30):
        if (L_list[0], T_chk) not in stats:
            continue
        all_keys = set(stats[(L_list[0], T_chk)]["counts"].keys())
        for L in L_list[1:]:
            all_keys &= set(stats[(L, T_chk)]["counts"].keys())
        good = []
        perfect = []
        for k in all_keys:
            # Check consistent winning orientation across all L
            accs = []
            covs = []
            dirs = set()
            for L in L_list:
                st = stats[(L, T_chk)]
                c0, c1 = st["counts"][k]
                tot = c0 + c1
                if c0 > c1:
                    dirs.add(+1)
                    accs.append(c0 / tot)
                elif c1 > c0:
                    dirs.add(-1)
                    accs.append(c1 / tot)
                else:
                    dirs.add(0)
                    accs.append(0.5)
                covs.append(tot / st["total_sites"])
            if len(dirs) == 1 and 0 not in dirs:
                min_acc = min(accs)
                min_cov = min(covs)
                if min_acc == 1.0:
                    perfect.append((min_cov, min_acc, k, next(iter(dirs))))
                if min_acc >= 0.85 and min_cov >= 0.005:
                    good.append((min_cov, min_acc, k, next(iter(dirs))))
        perfect.sort(reverse=True)
        good.sort(reverse=True)
        # Also compute best possible pooled Bayes accuracy across ALL non-T-symmetric patches at L=12
        st12 = stats[(12, T_chk)]
        tot_non_sym = sum(c0 + c1 for c0, c1 in st12["counts"].values())
        opt_correct = sum(max(c0, c1) for c0, c1 in st12["counts"].values())
        opt_acc = opt_correct / tot_non_sym if tot_non_sym else 0.5
        max_perf_cov = perfect[0][0] if perfect else 0.0
        print(
            f"  [T={T_chk:2d}, t={st12['t_range'][0]}..{st12['t_range'][1]}] "
            f"100%-acc cross-L motifs: {len(perfect)} (max min_cov={max_perf_cov:.4f}) | "
            f">=85%-acc & >=0.5%-cov motifs: {len(good)} | L=12 full-table Bayes acc={opt_acc:.4f} (cov={tot_non_sym/st12['total_sites']:.3f})"
        )
        if perfect:
            print(f"      Top 100%-acc motif: {perfect[0][2]} (dir={perfect[0][3]:+d}, min_cov={perfect[0][0]:.5f})")
        if good:
            print(f"      Top >=85%-acc motif: {good[0][2]} (dir={good[0][3]:+d}, min_acc={good[0][1]:.4f}, min_cov={good[0][0]:.4f})")


def main() -> None:
    scan_periods(7, "54R", L_list=(8, 10, 12, 13))
    test_motifs(7, "54R", h=1, w=1, L_list=(8, 10, 12, 13), T_list=(12, 16, 20, 30, 60))
    test_motifs(7, "54R", h=1, w=2, L_list=(8, 10, 12, 13), T_list=(12, 16, 20, 30))
    test_motifs(7, "54R", h=2, w=1, L_list=(8, 10, 12, 13), T_list=(12, 16, 20, 30))


if __name__ == "__main__":
    main()
