"""Inspect the exact physics of the 34 clean GR+STAT collisions in B_(4,6):
  - Does GR reflect (turning into GL!), transmit with phase shift, or pass through unchanged?
  - Are there ANY collisions where STAT switches state cleanly (STAT_a -> STAT_b != STAT_a,
    i.e., TRUE ACQUISITION by a previously identical local receiver)?
  - Also test 2-glider (GR + GL) and 3-object (GR + GL + STAT) collisions for acquisition!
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


def rot(x: int, sh: int, L: int) -> int:
    sh %= L
    mask = (1 << L) - 1
    return ((x << sh) | (x >> (L - sh))) & mask


def show_diff(x: int, bg: int, lo: int, hi: int) -> str:
    d = x ^ bg
    return "".join("#" if ((d >> i) & 1) else "." for i in range(lo, hi))


def main() -> None:
    L = 64
    bg = [tile4(0b0001, L), tile4(0b0100, L)]
    for _ in range(2, 100):
        bg.append(step54(bg[-2], bg[-1], L))

    # Reference free glider GR0 = (00001, 00010) at pos 12
    g0 = 0b00001 << 12
    g1 = 0b00010 << 12
    free = [bg[0] ^ g0, bg[1] ^ g1]
    for _ in range(2, 72):
        free.append(step54(free[-2], free[-1], L))

    # Reference free glider GR1 = (00010, 00100) at pos 12
    # Test ST0 = (00110, 00011) at pos 32
    s0 = 0b00110 << 32
    s1 = 0b00011 << 32

    for name, gm0, gm1, sm0, sm1 in (
        ("GR0 + ST(00110,00011)", 0b00001, 0b00010, 0b00110, 0b00011),
        ("GR0 + ST(01100,11000)", 0b00001, 0b00010, 0b01100, 0b11000),
        ("GR1 + ST(00110,00011)", 0b00010, 0b00100, 0b00110, 0b00011),
        ("GR0 + ST(00110,01011)", 0b00001, 0b00010, 0b00110, 0b01011),
    ):
        gd0, gd1 = gm0 << 12, gm1 << 12
        sd0, sd1 = sm0 << 32, sm1 << 32
        seq = [bg[0] ^ gd0 ^ sd0, bg[1] ^ gd1 ^ sd1]
        for _ in range(2, 72):
            seq.append(step54(seq[-2], seq[-1], L))
        fseq = [bg[0] ^ gd0, bg[1] ^ gd1]
        for _ in range(2, 72):
            fseq.append(step54(fseq[-2], fseq[-1], L))

        d60 = seq[60] ^ bg[60]
        f60 = fseq[60] ^ bg[60]
        left_bits = [i for i in range(4, 28) if (d60 >> i) & 1]
        mid_bits = [i for i in range(28, 40) if (d60 >> i) & 1]
        right_bits = [i for i in range(40, 62) if (d60 >> i) & 1]
        free_bits = [i for i in range(L) if (f60 >> i) & 1]
        print(f"\n=== {name} ===")
        print(f"  At t=60: left={left_bits}, mid={mid_bits}, right={right_bits} | FREE_GLIDER={free_bits}")
        for t in range(0, 61, 3):
            print(f"  t={t:2d}: {show_diff(seq[t], bg[t], 8, 60)}")

    # Also scan ALL 6-bit stationary defects (not just intact ones!) for state-switching:
    # mid_P6 == True AND mid_wt > 0 AND NOT intact!
    print("\n=== Searching for CLEAN STATE-SWITCH (Receiver Acquisition: ST_a -> ST_b != ST_a) ===")
    c = 32
    stat_defs = []
    for m0 in range(64):
        for m1 in range(64):
            if m0 == 0 and m1 == 0:
                continue
            if ((m0 | m1) & 0xF) == 0:
                continue
            seq = [bg[0] ^ (m0 << c), bg[1] ^ (m1 << c)]
            for _ in range(2, 14):
                seq.append(step54(seq[-2], seq[-1], L))
            if (seq[6] ^ bg[6]) == (m0 << c) and (seq[7] ^ bg[7]) == (m1 << c):
                stat_defs.append((m0, m1))
    print(f"  Total 6-bit P=6 stationary defects in B_(4,6): {len(stat_defs)}")

    switches = []
    for sm0, sm1 in stat_defs:
        for gm0, gm1 in ((0b00001, 0b00010), (0b00010, 0b00100)):
            gd0, gd1 = gm0 << 12, gm1 << 12
            sd0, sd1 = sm0 << c, sm1 << c
            seq = [bg[0] ^ gd0 ^ sd0, bg[1] ^ gd1 ^ sd1]
            for _ in range(2, 72):
                seq.append(step54(seq[-2], seq[-1], L))
            w60 = bin(seq[60] ^ bg[60]).count("1")
            w66 = bin(seq[66] ^ bg[66]).count("1")
            if w60 <= 10 and w66 <= 10:
                cmask = ((1 << 20) - 1) << 24
                m60 = (seq[60] ^ bg[60]) & cmask
                m61 = (seq[61] ^ bg[61]) & cmask
                m66 = (seq[66] ^ bg[66]) & cmask
                m67 = (seq[67] ^ bg[67]) & cmask
                if m60 == m66 and m61 == m67 and (m60 != sd0 or m61 != sd1):
                    switches.append((w60, bin(m60).count("1"), gm0, gm1, sm0, sm1, m60 >> 24, m61 >> 24))
    print(f"  Clean state-switches (ST_a -> ST_b != ST_a, wt<=10): {len(switches)}")
    for sw in switches[:10]:
        print("   ", sw)


if __name__ == "__main__":
    main()
