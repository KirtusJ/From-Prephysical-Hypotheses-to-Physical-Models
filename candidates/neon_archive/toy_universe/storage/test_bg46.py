"""Inspect the (p=4, T_bg=6) periodic background bg=(0001, 0100) in 54R:
  1. Full background orbit (all 6 phases).
  2. All localized stationary defects (width <= 6) and all moving gliders (left & right).
  3. Collision table: incident right-moving glider G_R hitting stationary defect M_1
     at every relative phase/alignment (all 4 spatial offsets mod 4 and all 6 temporal phases mod 6),
     testing:
       - Delayed use (arbitrary delay 6*k): distinguishable outgoing signal?
       - Non-destructive vs destructive readout (does M_1 survive intact after query?)
       - Acquisition (can a glider collision CREATE M_1 from blank background, or flip a receiver R -> M_1?)
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tlru_verify import make_f_table, step_2nd_order

TAB54 = make_f_table(7)


def step54(prev: int, curr: int, L: int) -> int:
    return step_2nd_order(prev, curr, L, TAB54)


def tile4(pat: int, L: int) -> int:
    out = 0
    for i in range(L):
        if (pat >> (i % 4)) & 1:
            out |= 1 << i
    return out


def show_diff(x: int, bg: int, L: int, lo: int, hi: int) -> str:
    d = x ^ bg
    return "".join("#" if ((d >> i) & 1) else "." for i in range(lo, hi))


def main() -> None:
    L = 64  # wide ring (multiple of 4) so collisions never wrap
    all1 = (1 << L) - 1
    bg = [tile4(0b0001, L), tile4(0b0100, L)]
    for _ in range(2, 120):
        bg.append(step54(bg[-2], bg[-1], L))
    assert bg[6] == bg[0] and bg[7] == bg[1]

    print("=== Background B_(4,6): 6-step orbit (first 8 bits) ===")
    for t in range(6):
        print(f"  t={t}: {bg[t] & 0xFF:08b} (unit4={bg[t] & 0xF:04b})")

    # Find ALL 4-bit localized stationary defects and gliders at t=0
    c = 32  # multiple of 4
    stat_list = []
    glid_R = []
    glid_L = []
    for m0 in range(16):
        for m1 in range(16):
            if m0 == 0 and m1 == 0:
                continue
            x0 = bg[0] ^ (m0 << c)
            x1 = bg[1] ^ (m1 << c)
            seq = [x0, x1]
            for _ in range(2, 26):
                seq.append(step54(seq[-2], seq[-1], L))
            # Check if periodic at per=6 or per=12 with shift in {-8,-4,0,4,8}
            for per in (6, 12):
                found = False
                for sh in (-8, -4, 0, 4, 8):
                    d0 = seq[0] ^ bg[0]
                    d1 = seq[1] ^ bg[1]
                    sd0 = ((d0 << (sh % L)) | (d0 >> ((-sh) % L))) & all1
                    sd1 = ((d1 << (sh % L)) | (d1 >> ((-sh) % L))) & all1
                    if (seq[per] ^ bg[per]) == sd0 and (seq[per + 1] ^ bg[per + 1]) == sd1:
                        # Compute max diff span
                        max_w = max(
                            bin(seq[t] ^ bg[t]).count("1") for t in range(per)
                        )
                        if sh == 0:
                            stat_list.append((m0, m1, per, max_w))
                        elif sh > 0:
                            glid_R.append((m0, m1, per, sh, max_w))
                        else:
                            glid_L.append((m0, m1, per, sh, max_w))
                        found = True
                        break
                if found:
                    break

    print(f"\nFound at 4-bit window: stat={len(stat_list)}, glid_R={len(glid_R)}, glid_L={len(glid_L)}")
    for item in stat_list[:8]:
        print(f"  STAT: m0={item[0]:04b}, m1={item[1]:04b}, P={item[2]}, max_wt={item[3]}")
    for item in glid_R[:8]:
        print(f"  GLID_R: m0={item[0]:04b}, m1={item[1]:04b}, P={item[2]}, sh={item[3]:+d}, max_wt={item[4]}")
    for item in glid_L[:8]:
        print(f"  GLID_L: m0={item[0]:04b}, m1={item[1]:04b}, P={item[2]}, sh={item[3]:+d}, max_wt={item[4]}")

    if not stat_list or not glid_R:
        print("Need wider search for glid_L or stat")
        return

    # Inspect exact spacetime diagram of first stationary defect and first right glider
    sm0, sm1, sP, _ = stat_list[0]
    gm0, gm1, gP, gsh, _ = glid_R[0]
    print(f"\n=== Collision test: GLID_R ({gm0:04b},{gm1:04b}) hitting STAT ({sm0:04b},{sm1:04b}) ===")
    # Place glider at pos g_pos = 16 (multiple of 4), stationary defect at s_pos = 32 (multiple of 4)
    # Also test shifting glider by phase dt in 0..gP-1 (equivalently shifting s_pos by 4*k or starting glider at different phase)
    # Wait: glider moves +4 every 6 steps, so changing initial distance (s_pos - g_pos) by 4*k ONLY changes delay!
    # Wait: does the background have spatial period 4 and temporal period 6? Let's test BOTH:
    #   - glider placed at g_pos = 16 (distance 16 = 4*4 -> arrives around t = 24),
    #   - AND glider initialized at phases of the 6-step cycle (or different stat/glider variants)!
    for idx_s, (sm0, sm1, sP, _) in enumerate(stat_list[:4]):
        for idx_g, (gm0, gm1, gP, gsh, _) in enumerate(glid_R[:4]):
            x0 = bg[0] ^ (gm0 << 16) ^ (sm0 << 32)
            x1 = bg[1] ^ (gm1 << 16) ^ (sm1 << 32)
            seq = [x0, x1]
            for _ in range(2, 60):
                seq.append(step54(seq[-2], seq[-1], L))
            # Check state at t=48 (well after collision around t=24!)
            d48 = seq[48] ^ bg[48]
            d49 = seq[49] ^ bg[49]
            # Compare against NO-defect reference (glider alone at t=48 -> should be at 16 + 8*4 = 48!)
            r0 = bg[0] ^ (gm0 << 16)
            r1 = bg[1] ^ (gm1 << 16)
            rseq = [r0, r1]
            for _ in range(2, 60):
                rseq.append(step54(rseq[-2], rseq[-1], L))
            # Check what's left around site 32 (sites 28..38), left of 28 (sites 4..28), right of 38 (sites 38..60)
            left_wt = bin((d48 >> 4) & ((1 << 24) - 1)).count("1")
            mid_wt = bin((d48 >> 28) & ((1 << 10) - 1)).count("1")
            right_wt = bin((d48 >> 38) & ((1 << 22) - 1)).count("1")
            # Check if stationary defect survived intact at site 32!
            stat_intact = (
                ((d48 >> 32) & 0xF) == sm0 and ((d49 >> 32) & 0xF) == sm1
            )
            print(
                f"  S[{idx_s}]({sm0:04b},{sm1:04b}) + G[{idx_g}]({gm0:04b},{gm1:04b}) @ t=48: "
                f"L_wt={left_wt:2d} M_wt={mid_wt:2d} R_wt={right_wt:2d} stat_intact={stat_intact}"
            )
            if idx_s == 0 and idx_g == 0:
                print("    Spacetime diff diagram (sites 12..56, t=0..54 step 3):")
                for t in range(0, 55, 3):
                    print(f"    t={t:2d}: {show_diff(seq[t], bg[t], L, 12, 56)}")


if __name__ == "__main__":
    main()
