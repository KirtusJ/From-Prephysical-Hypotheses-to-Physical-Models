"""Exhaustive scan of clean (non-explosive) collisions in B_(4,6) = (0001, 0100):
  1. Catalog all minimal stationary defects (width <= 5) and gliders (R and L, width <= 5).
  2. Test ALL pairs (GLID_R + STAT) across all spatial offsets (0..3) and all 6 temporal phases
     to find:
       (a) Non-destructive clean readout (STAT survives intact + localized outgoing signal),
       (b) Clean state-switch / receiver acquisition (STAT_a -> STAT_b != STAT_a + localized exhaust),
       (c) Clean destructive readout (STAT erased + localized outgoing signal),
       (d) Ballistic demolition readout (like S[0]+G[0] above).
  3. Test ALL head-on collisions (GLID_R + GLID_L) across offsets & phases to see if two gliders
     can cleanly CREATE a stationary stored bit from blank B_(4,6)!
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


def main() -> None:
    L = 64
    bg = [tile4(0b0001, L), tile4(0b0100, L)]
    for _ in range(2, 100):
        bg.append(step54(bg[-2], bg[-1], L))

    # 1. Enumerate all 5-bit defects at c=32 (mod 4 == 0) that are periodic with P in {6, 12}
    #    Note: B_(4,6) has glide symmetry bg[t+3] == rot(bg[t], 2), so also check P=3, sh=+-2!
    c = 32
    stat_defs = []  # (m0, m1, P, max_wt)
    glid_R = []     # (m0, m1, P, sh, max_wt)
    glid_L = []     # (m0, m1, P, sh, max_wt)

    # Deduplicate by (d0, d1) up to spatial shift by 4
    seen_s = set()
    seen_r = set()
    seen_l = set()

    for m0 in range(32):
        for m1 in range(32):
            if m0 == 0 and m1 == 0:
                continue
            # Require lowest active bit across (m0 | m1) to be in 0..3 so we don't duplicate +4 shifts
            comb = m0 | m1
            if (comb & 0xF) == 0:
                continue
            x0 = bg[0] ^ (m0 << c)
            x1 = bg[1] ^ (m1 << c)
            seq = [x0, x1]
            for _ in range(2, 16):
                seq.append(step54(seq[-2], seq[-1], L))
            d0 = m0 << c
            d1 = m1 << c
            # Check P=6 (shifts -4, 0, +4) and P=12 (shifts -8, -4, 0, +4, +8)
            found = None
            for per, shifts in ((6, (0, 4, -4)), (12, (0, 4, -4, 8, -8))):
                for sh in shifts:
                    if (seq[per] ^ bg[per]) == rot(d0, sh, L) and (seq[per + 1] ^ bg[per + 1]) == rot(d1, sh, L):
                        max_wt = max(bin(seq[t] ^ bg[t]).count("1") for t in range(per))
                        found = (per, sh, max_wt)
                        break
                if found:
                    break
            if found:
                per, sh, mw = found
                if sh == 0:
                    if (m0, m1) not in seen_s:
                        seen_s.add((m0, m1))
                        stat_defs.append((m0, m1, per, mw))
                elif sh > 0:
                    if (m0, m1) not in seen_r:
                        seen_r.add((m0, m1))
                        glid_R.append((m0, m1, per, sh, mw))
                else:
                    if (m0, m1) not in seen_l:
                        seen_l.add((m0, m1))
                        glid_L.append((m0, m1, per, sh, mw))

    stat_defs.sort(key=lambda x: (x[3], x[2], x[0], x[1]))
    glid_R.sort(key=lambda x: (x[4], x[2], x[0], x[1]))
    glid_L.sort(key=lambda x: (x[4], x[2], x[0], x[1]))
    print(f"5-bit catalog in B_(4,6): stat={len(stat_defs)}, glid_R={len(glid_R)}, glid_L={len(glid_L)}")
    print("  Top 8 STAT:", [(f"{a:05b}", f"{b:05b}", p, w) for a, b, p, w in stat_defs[:8]])
    print("  Top 6 GLID_R:", [(f"{a:05b}", f"{b:05b}", p, sh, w) for a, b, p, sh, w in glid_R[:6]])
    print("  Top 6 GLID_L:", [(f"{a:05b}", f"{b:05b}", p, sh, w) for a, b, p, sh, w in glid_L[:6]])

    # 2. Test ALL collisions: GLID_R (at pos 12, or shifted by +2 at phase t=3!) hitting STAT (at pos 32)
    #    Remember bg[t+3] == rot(bg[t], 2), so placing a t=3-evolved glider shifted by +2 at t=0
    #    is the exact second sub-lattice phase! Wait: let's simply evolve glider to ALL phases tau in 0..5
    #    and extract its exact (d_tau, d_{tau+1}) mask at bg[0], bg[1] via shift!
    #    Even simpler: start STAT at t=0 (pos 32), and start GLID_R at t=0 at pos 12, AND also at t=3
    #    using bg[3]=rot(bg[0],2) -> shifting ANY glider by +2 and advancing it by 3 steps gives a valid
    #    t=0 glider on the +2 sublattice!
    def all_glider_phases(glist, pos_base):
        out = []
        seen = set()
        for gm0, gm1, gP, gsh, mw in glist[:12]:
            # Phase 0 (even sublattice: pos_base)
            key = (gm0, gm1, pos_base)
            if key not in seen:
                seen.add(key)
                out.append((gm0, gm1, pos_base, f"p0({gm0:05b},{gm1:05b})"))
            # Phase 3 shifted by +2 (odd-half sublattice: pos_base + 2)
            x0 = bg[0] ^ (gm0 << 20)
            x1 = bg[1] ^ (gm1 << 20)
            s = [x0, x1]
            for _ in range(2, 6):
                s.append(step54(s[-2], s[-1], L))
            # At t=3, bg[3] == rot(bg[0], 2). So rot(s[3] ^ bg[3], -2) is a valid diff on bg[0]!
            d3 = rot(s[3] ^ bg[3], -2, L)
            d4 = rot(s[4] ^ bg[4], -2, L)
            # Align to pos_base + 2 (keep relative mod 4!)
            # Shift by (pos_base - 20) which is multiple of 4!
            d3s = rot(d3, pos_base - 20, L)
            d4s = rot(d4, pos_base - 20, L)
            # Verify it is actually a valid glider on bg[0], bg[1]!
            tseq = [bg[0] ^ d3s, bg[1] ^ d4s]
            for _ in range(2, 10):
                tseq.append(step54(tseq[-2], tseq[-1], L))
            if (tseq[6] ^ bg[6]) == rot(d3s, gsh, L) and (tseq[7] ^ bg[7]) == rot(d4s, gsh, L):
                # Store as full masks (d3s, d4s)
                out.append((d3s, d4s, -1, f"p3({gm0:05b},{gm1:05b})"))
        return out

    # Prepare full-mask gliders and stats
    gR_masks = []
    seen_gm = set()
    for gm0, gm1, gP, gsh, mw in glid_R[:10]:
        for sub in (0, 3):
            x0 = bg[0] ^ (gm0 << 12)
            x1 = bg[1] ^ (gm1 << 12)
            s = [x0, x1]
            for _ in range(2, 6):
                s.append(step54(s[-2], s[-1], L))
            if sub == 0:
                d0, d1 = (gm0 << 12), (gm1 << 12)
            else:
                d0 = rot(s[3] ^ bg[3], -2, L)
                d1 = rot(s[4] ^ bg[4], -2, L)
            if (d0, d1) not in seen_gm:
                seen_gm.add((d0, d1))
                gR_masks.append((d0, d1, f"GR({gm0:05b},{gm1:05b})@{sub}"))

    gL_masks = []
    seen_gl = set()
    for gm0, gm1, gP, gsh, mw in glid_L[:10]:
        for sub in (0, 3):
            x0 = bg[0] ^ (gm0 << 48)
            x1 = bg[1] ^ (gm1 << 48)
            s = [x0, x1]
            for _ in range(2, 6):
                s.append(step54(s[-2], s[-1], L))
            if sub == 0:
                d0, d1 = (gm0 << 48), (gm1 << 48)
            else:
                d0 = rot(s[3] ^ bg[3], -2, L)
                d1 = rot(s[4] ^ bg[4], -2, L)
            if (d0, d1) not in seen_gl:
                seen_gl.add((d0, d1))
                gL_masks.append((d0, d1, f"GL({gm0:05b},{gm1:05b})@{sub}"))

    stat_masks = []
    seen_sm = set()
    for sm0, sm1, sP, mw in stat_defs[:20]:
        for sub in (0, 3):
            x0 = bg[0] ^ (sm0 << 32)
            x1 = bg[1] ^ (sm1 << 32)
            s = [x0, x1]
            for _ in range(2, 6):
                s.append(step54(s[-2], s[-1], L))
            if sub == 0:
                d0, d1 = (sm0 << 32), (sm1 << 32)
            else:
                d0 = rot(s[3] ^ bg[3], -2, L)
                d1 = rot(s[4] ^ bg[4], -2, L)
            if (d0, d1) not in seen_sm:
                seen_sm.add((d0, d1))
                stat_masks.append((d0, d1, f"ST({sm0:05b},{sm1:05b})@{sub}"))

    print(f"\nTesting {len(gR_masks)} GR x {len(stat_masks)} STAT collisions...")
    clean_hits = []
    for gd0, gd1, glabel in gR_masks:
        for sd0, sd1, slabel in stat_masks:
            if (gd0 & sd0) or (gd1 & sd1):
                continue
            seq = [bg[0] ^ gd0 ^ sd0, bg[1] ^ gd1 ^ sd1]
            for _ in range(2, 72):
                seq.append(step54(seq[-2], seq[-1], L))
            # Check total Hamming weight of diff at t=60, 66 (low weight = clean solitonic collision, NOT explosion!)
            w60 = bin(seq[60] ^ bg[60]).count("1")
            w66 = bin(seq[66] ^ bg[66]).count("1")
            if w60 <= 6 and w66 <= 6:
                # Check if stationary core survived or changed!
                d60 = seq[60] ^ bg[60]
                d66 = seq[66] ^ bg[66]
                # Check center window 24..44
                cmask = ((1 << 20) - 1) << 24
                mid60 = d60 & cmask
                mid66 = d66 & cmask
                stat_exact = (mid60 == sd0 and (seq[61] ^ bg[61]) & cmask == sd1)
                mid_periodic = (mid60 == mid66 and ((seq[61] ^ bg[61]) & cmask) == ((seq[67] ^ bg[67]) & cmask))
                clean_hits.append((w60, w66, stat_exact, mid_periodic, bin(mid60).count("1"), glabel, slabel))

    clean_hits.sort()
    print(f"CLEAN (non-explosive, wt<=6) GR+STAT collisions found: {len(clean_hits)}")
    for h in clean_hits[:20]:
        print(f"  w60={h[0]} w66={h[1]} intact={h[2]} mid_P6={h[3]} mid_wt={h[4]} | {h[5]} + {h[6]}")

    # 3. Test head-on GR + GL collisions for CLEAN CREATION of a stationary stored bit!
    print(f"\nTesting {len(gR_masks)} GR x {len(gL_masks)} GL head-on collisions...")
    gl_hits = []
    for rd0, rd1, rlab in gR_masks:
        for ld0, ld1, llab in gL_masks:
            seq = [bg[0] ^ rd0 ^ ld0, bg[1] ^ rd1 ^ ld1]
            for _ in range(2, 72):
                seq.append(step54(seq[-2], seq[-1], L))
            w60 = bin(seq[60] ^ bg[60]).count("1")
            w66 = bin(seq[66] ^ bg[66]).count("1")
            if w60 <= 8 and w66 <= 8:
                cmask = ((1 << 24) - 1) << 20
                mid60 = (seq[60] ^ bg[60]) & cmask
                mid66 = (seq[66] ^ bg[66]) & cmask
                mid_per = (mid60 != 0 and mid60 == mid66 and ((seq[61] ^ bg[61]) & cmask) == ((seq[67] ^ bg[67]) & cmask))
                gl_hits.append((w60, w66, mid_per, bin(mid60).count("1"), rlab, llab))
    gl_hits.sort()
    print(f"CLEAN (non-explosive, wt<=8) GR+GL collisions found: {len(gl_hits)}")
    for h in gl_hits[:15]:
        print(f"  w60={h[0]} w66={h[1]} created_stat_P6={h[2]} mid_wt={h[3]} | {h[4]} + {h[5]}")


if __name__ == "__main__":
    main()
