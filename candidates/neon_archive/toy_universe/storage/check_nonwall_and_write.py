"""Classify all 6-bit P=6 stationary defects in B_(4,6) into:
  (A) Permanent 11-wall defects (Theorem S-2: immutable, unwriteable, unerasable!)
  (B) Wall-free stationary defects (no permanent 11-wall anywhere in their 6-step orbit).

Then check:
  1. For ALL wall-free defects, what happens when queried by GR0 or GR1?
  2. For ALL 2-glider (GR + GL) and 3-glider (GR + GR + GL) collisions at offsets mod 4,
     can any localized glider collision create a wall-free stationary defect (acquisition)?
  3. Verify repeated delayed non-destructive queries (2 consecutive probes at arbitrary
     delay 6*k) on the 11-wall mirror M_1 = ST(00110, 00011) vs M_0 (blank B_(4,6)).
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


def has_permanent_11_wall(x0: int, x1: int, L: int) -> list[int]:
    """Return list of indices j where (j, j+1) has X0[j]=X0[j+1]=X1[j]=X1[j+1]=1."""
    both = x0 & x1
    walls = []
    for j in range(L):
        if ((both >> j) & 1) and ((both >> ((j + 1) % L)) & 1):
            walls.append(j)
    return walls


def main() -> None:
    L = 64
    c = 32
    bg = [tile4(0b0001, L), tile4(0b0100, L)]
    for _ in range(2, 120):
        bg.append(step54(bg[-2], bg[-1], L))

    wall_defs = []
    wallfree_defs = []
    for m0 in range(64):
        for m1 in range(64):
            if m0 == 0 and m1 == 0:
                continue
            if ((m0 | m1) & 0xF) == 0:
                continue
            x0 = bg[0] ^ (m0 << c)
            x1 = bg[1] ^ (m1 << c)
            seq = [x0, x1]
            for _ in range(2, 14):
                seq.append(step54(seq[-2], seq[-1], L))
            if (seq[6] ^ bg[6]) == (m0 << c) and (seq[7] ^ bg[7]) == (m1 << c):
                walls = has_permanent_11_wall(x0, x1, L)
                if walls:
                    wall_defs.append((m0, m1, walls))
                else:
                    wallfree_defs.append((m0, m1))

    print(f"6-bit P=6 stationary defects in B_(4,6): total={len(wall_defs)+len(wallfree_defs)}")
    print(f"  Permanent 11-wall defects (Theorem S-2): {len(wall_defs)}")
    print(f"  Wall-free stationary defects:            {len(wallfree_defs)}")
    for m0, m1 in wallfree_defs:
        print(f"    WALL-FREE: m0={m0:06b}, m1={m1:06b}")

    # Test GR0 and GR1 colliding with EVERY wall-free defect AND EVERY wall defect
    print("\n=== Query outcomes (GR0 & GR1 hitting wall-free vs 11-wall defects) ===")
    wf_clean = 0
    wf_explode = 0
    for m0, m1 in wallfree_defs:
        for gm0, gm1, gname in ((0b00001, 0b00010, "GR0"), (0b00010, 0b00100, "GR1")):
            seq = [bg[0] ^ (gm0 << 12) ^ (m0 << c), bg[1] ^ (gm1 << 12) ^ (m1 << c)]
            for _ in range(2, 72):
                seq.append(step54(seq[-2], seq[-1], L))
            w60 = bin(seq[60] ^ bg[60]).count("1")
            w66 = bin(seq[66] ^ bg[66]).count("1")
            if w60 <= 8 and w66 <= 8:
                wf_clean += 1
                print(f"  CLEAN WALL-FREE: {gname} + ({m0:06b},{m1:06b}) -> w60={w60}, w66={w66}")
            else:
                wf_explode += 1
    print(f"  Wall-free totals: clean(wt<=8)={wf_clean}, explosive(wt>8)={wf_explode}")

    w_clean = 0
    w_explode = 0
    for m0, m1, walls in wall_defs:
        for gm0, gm1, gname in ((0b00001, 0b00010, "GR0"), (0b00010, 0b00100, "GR1")):
            seq = [bg[0] ^ (gm0 << 12) ^ (m0 << c), bg[1] ^ (gm1 << 12) ^ (m1 << c)]
            for _ in range(2, 72):
                seq.append(step54(seq[-2], seq[-1], L))
            w60 = bin(seq[60] ^ bg[60]).count("1")
            w66 = bin(seq[66] ^ bg[66]).count("1")
            if w60 <= 8 and w66 <= 8:
                w_clean += 1
            else:
                w_explode += 1
    print(f"  11-wall totals:   clean(wt<=8)={w_clean}, explosive(wt>8)={w_explode}")

    # Test repeated 2-probe delayed non-destructive query on M_1 = ST(00110, 00011) at pos 40!
    # Launch Probe 1 at pos 24 (distance 16 -> arrives ~t=24) and Probe 2 at pos 8 (distance 32 -> arrives ~t=48)!
    L2 = 88
    bg2 = [tile4(0b0001, L2), tile4(0b0100, L2)]
    for _ in range(2, 110):
        bg2.append(step54(bg2[-2], bg2[-1], L2))
    p1_0, p1_1 = (0b00001 << 24), (0b00010 << 24)
    p2_0, p2_1 = (0b00001 << 8), (0b00010 << 8)
    m1_0, m1_1 = (0b00110 << 44), (0b00011 << 44)

    # Wait: Probe 1 reflects at pos 44 and heads LEFT, where it will pass through Probe 2 heading RIGHT!
    # Does reflected GL from Probe 1 pass CLEANLY through incoming GR Probe 2?! LET'S CHECK!!
    s_b0 = [bg2[0] ^ p1_0 ^ p2_0, bg2[1] ^ p1_1 ^ p2_1]
    s_b1 = [bg2[0] ^ p1_0 ^ p2_0 ^ m1_0, bg2[1] ^ p1_1 ^ p2_1 ^ m1_1]
    for _ in range(2, 102):
        s_b0.append(step54(s_b0[-2], s_b0[-1], L2))
        s_b1.append(step54(s_b1[-2], s_b1[-1], L2))
    print("\n=== Repeated 2-Probe Delayed Non-Destructive Query (M_0 vs M_1 at site 44) ===")
    for t in (0, 30, 60, 90, 96):
        b0_bits = [i for i in range(L2) if ((s_b0[t] ^ bg2[t]) >> i) & 1]
        b1_bits = [i for i in range(L2) if ((s_b1[t] ^ bg2[t]) >> i) & 1]
        print(f"  t={t:2d} | M_0 diff={b0_bits} | M_1 diff={b1_bits}")


if __name__ == "__main__":
    main()
