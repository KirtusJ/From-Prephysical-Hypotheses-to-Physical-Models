"""Exploratory scan of spatially & temporally periodic backgrounds in 54R,
stationary localized defects (stored distinctions), moving gliders (incident probes),
readout collisions, and receiver acquisition.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tlru_verify import make_f_table, step_2nd_order


TAB54 = make_f_table(7)


def step54(prev: int, curr: int, L: int) -> int:
    return step_2nd_order(prev, curr, L, TAB54)


def tile_pattern(pat: int, p: int, L: int) -> int:
    """Repeat p-bit pattern pat to fill L bits (L multiple of p)."""
    out = 0
    for i in range(L):
        if (pat >> (i % p)) & 1:
            out |= 1 << i
    return out


def diff_span(a: int, b: int, L: int) -> tuple[int, int, int]:
    """Return (weight, min_idx, max_idx) of a ^ b (assuming centered away from wrap)."""
    d = a ^ b
    if d == 0:
        return 0, -1, -1
    bits = [i for i in range(L) if (d >> i) & 1]
    return len(bits), bits[0], bits[-1]


def explore_all_ones_background(L: int = 32) -> None:
    print("=== 1. All-ones background B_1 (spatial period 1, temporal period 1) ===")
    all1 = (1 << L) - 1
    # Test all local perturbations of width <= 5 on (X0, X1) around center c = L // 2
    c = L // 2
    stationary = []
    gliders = []
    expanders = []

    # Check perturbations where X0 = all1 ^ (m0 << (c-2)), X1 = all1 ^ (m1 << (c-2)) for 4-bit masks m0, m1
    for m0 in range(16):
        for m1 in range(16):
            if m0 == 0 and m1 == 0:
                continue
            s0 = all1 ^ (m0 << (c - 2))
            s1 = all1 ^ (m1 << (c - 2))
            seq = [s0, s1]
            for _ in range(2, 24):
                seq.append(step54(seq[-2], seq[-1], L))
            # Check bounding box over t=0..23
            w_end, lo_end, hi_end = diff_span(seq[-1], all1, L)
            w_prev, lo_prev, hi_prev = diff_span(seq[-2], all1, L)
            max_span = max(
                (diff_span(x, all1, L)[2] - diff_span(x, all1, L)[1] + 1)
                for x in seq
                if x != all1
            )
            if max_span <= 6:
                # Check if strictly periodic (stationary) or translating (glider)
                found_per = None
                for p in range(1, 16):
                    for shift in range(-p, p + 1):
                        # shift seq[0], seq[1] by shift
                        sh0 = ((seq[0] << (shift % L)) | (seq[0] >> ((-shift) % L))) & all1
                        sh1 = ((seq[1] << (shift % L)) | (seq[1] >> ((-shift) % L))) & all1
                        if seq[p] == sh0 and seq[p + 1] == sh1:
                            found_per = (p, shift)
                            break
                    if found_per:
                        break
                if found_per:
                    p, sh = found_per
                    if sh == 0:
                        stationary.append((m0, m1, p, max_span))
                    else:
                        gliders.append((m0, m1, p, sh, max_span))
            else:
                expanders.append((m0, m1, max_span))

    print(f"  4-bit defects in B_1: stationary={len(stationary)}, gliders={len(gliders)}, expanders={len(expanders)}")
    if stationary:
        by_p = sorted(set((p, sp) for _, _, p, sp in stationary))
        print(f"  Stationary (period, max_span) types: {by_p[:12]}")
        # Show a few examples
        for ex in stationary[:5]:
            print(f"    stat example: m0={ex[0]:04b}, m1={ex[1]:04b}, P={ex[2]}, span={ex[3]}")
    if gliders:
        by_g = sorted(set((p, sh, sp) for _, _, p, sh, sp in gliders))
        print(f"  GLIDERS FOUND in B_1! (period, shift, span): {by_g[:12]}")
        for ex in gliders[:6]:
            print(f"    glider example: m0={ex[0]:04b}, m1={ex[1]:04b}, P={ex[2]}, shift={ex[3]}, span={ex[4]}")


def explore_small_periodic_backgrounds(L: int = 36) -> None:
    print("\n=== 2. Small spatially-periodic backgrounds (spatial period p in 2, 3, 4) ===")
    all1 = (1 << L) - 1
    for p in (2, 3, 4):
        seen_bg = set()
        for a in range(1 << p):
            for b in range(1 << p):
                s0 = tile_pattern(a, p, L)
                s1 = tile_pattern(b, p, L)
                # Find temporal period T_bg of background
                seq_bg = [s0, s1]
                T_bg = -1
                for t in range(2, 16):
                    seq_bg.append(step54(seq_bg[-2], seq_bg[-1], L))
                    if seq_bg[t - 1] == s0 and seq_bg[t] == s1:
                        T_bg = t - 1
                        break
                if T_bg < 1 or T_bg > 8:
                    continue
                # Canonicalize background orbit
                canon = min((seq_bg[t] & ((1 << p) - 1), seq_bg[t + 1] & ((1 << p) - 1)) for t in range(T_bg))
                if canon in seen_bg:
                    continue
                seen_bg.add(canon)
                # Test 3-bit localized perturbations at center c = L // 2
                c = L // 2
                n_stat = 0
                n_glid = 0
                glid_ex = None
                stat_ex = None
                for m0 in range(8):
                    for m1 in range(8):
                        if m0 == 0 and m1 == 0:
                            continue
                        x0 = s0 ^ (m0 << (c - 1))
                        x1 = s1 ^ (m1 << (c - 1))
                        seq = [x0, x1]
                        # Extend bg to 28 steps
                        bg = list(seq_bg)
                        while len(bg) < 28:
                            bg.append(step54(bg[-2], bg[-1], L))
                        for _ in range(2, 28):
                            seq.append(step54(seq[-2], seq[-1], L))
                        spans = [
                            (diff_span(seq[t], bg[t], L)[2] - diff_span(seq[t], bg[t], L)[1] + 1)
                            for t in range(28)
                            if seq[t] != bg[t]
                        ]
                        if not spans or max(spans) > 8:
                            continue
                        # Check periodicity with shift multiple of p
                        found = None
                        for per in range(T_bg, 20, T_bg):
                            for k in range(-per // p - 1, per // p + 2):
                                sh = k * p
                                d0 = seq[0] ^ bg[0]
                                d1 = seq[1] ^ bg[1]
                                sd0 = ((d0 << (sh % L)) | (d0 >> ((-sh) % L))) & all1
                                sd1 = ((d1 << (sh % L)) | (d1 >> ((-sh) % L))) & all1
                                if (seq[per] ^ bg[per]) == sd0 and (seq[per + 1] ^ bg[per + 1]) == sd1:
                                    found = (per, sh)
                                    break
                            if found:
                                break
                        if found:
                            per, sh = found
                            if sh == 0:
                                n_stat += 1
                                if stat_ex is None:
                                    stat_ex = (m0, m1, per, max(spans))
                            else:
                                n_glid += 1
                                if glid_ex is None:
                                    glid_ex = (m0, m1, per, sh, max(spans))
                if n_stat > 0 or n_glid > 0:
                    print(
                        f"  p={p} T_bg={T_bg} bg=({a:0{p}b},{b:0{p}b}): "
                        f"stat={n_stat} {stat_ex} | glid={n_glid} {glid_ex}"
                    )


def main() -> None:
    explore_all_ones_background(L=32)
    explore_small_periodic_backgrounds(L=36)


if __name__ == "__main__":
    main()
