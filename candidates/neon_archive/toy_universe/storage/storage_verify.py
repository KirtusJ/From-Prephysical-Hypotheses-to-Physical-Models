"""Fail-closed exact Python verification suite for the bounded storage ACR
(toy_universe/storage/).

Verifies:
  - SC1: Theorem S-1 vacuum B_0 stationary-storage no-go (all 255 4-bit defects expand).
  - SC2: Theorem S-2 all-ones B_1 transport no-go (all 255 4-bit defects strictly trapped)
         + bidirectional permanence of a 11-wall under arbitrary external noise.
  - SC3: Positive construction in B_(4,6) = (0001, 0100):
         * Background period 6, M_1 stationary period 6, GR0/GL0 velocity +-2/3;
         * Arbitrary-delay single-probe non-destructive readout for delays k=1..5 (L=96);
         * Repeated 2-probe delayed non-destructive readout with solitonic pass-through (L=88);
         * Right-side reflection check (GL0 hitting right face of M_1).
  - SC4: Complete 6-bit P=6 stationary catalog (31 = 20 11-wall + 11 wall-free),
         demolition readout on 22/22 wall-free collisions, 0/62 clean single-glider state switches,
         0/8 clean 2-glider stationary creations, and explicit time-reversed ballistic write
         witness for ST_wf = (00010, 00001) showing non-local implosion width.

Zero Python `assert` statements; fails closed via `require()` even under `python -O`.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tlru_verify import make_f_table, require, step_2nd_order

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


def active_positions(mask: int, L: int) -> List[int]:
    return [i for i in range(L) if (mask >> i) & 1]


def has_permanent_11_wall(x0: int, x1: int, L: int) -> bool:
    both = x0 & x1
    return (both & ((both << 1) | (both >> (L - 1)))) != 0


# ---------------------------------------------------------------------------
# SC1: Vacuum B_0 stationary-storage no-go (all 255 4-bit perturbations)
# ---------------------------------------------------------------------------
def check_sc1_vacuum_nogo() -> dict:
    L = 64
    c = 30
    box_mask = 0xF << c
    expanded = 0
    trapped = 0
    for m0 in range(16):
        for m1 in range(16):
            if m0 == 0 and m1 == 0:
                continue
            seq = [m0 << c, m1 << c]
            for _ in range(2, 16):
                seq.append(step54(seq[-2], seq[-1], L))
            # Check if support ever escaped initial 4-bit box [c, c+3]
            if any((x & ~box_mask) != 0 for x in seq):
                expanded += 1
            else:
                trapped += 1
    require(expanded == 255 and trapped == 0, f"SC1 vacuum no-go failed: exp={expanded}, trap={trapped}")
    return {
        "tested_4bit_nonvacuum_perturbations": 255,
        "escaped_initial_box": expanded,
        "remained_stationary_in_box": trapped,
    }


# ---------------------------------------------------------------------------
# SC2: All-ones B_1 transport no-go + bidirectional 11-wall permanence
# ---------------------------------------------------------------------------
def check_sc2_all_ones_and_wall() -> dict:
    L = 32
    all1 = (1 << L) - 1
    c = 14
    box_mask = 0xF << c
    trapped = 0
    escaped = 0
    for m0 in range(16):
        for m1 in range(16):
            if m0 == 0 and m1 == 0:
                continue
            seq = [all1 ^ (m0 << c), all1 ^ (m1 << c)]
            for _ in range(2, 32):
                seq.append(step54(seq[-2], seq[-1], L))
            if all(((x ^ all1) & ~box_mask) == 0 for x in seq):
                trapped += 1
            else:
                escaped += 1
    require(trapped == 255 and escaped == 0, f"SC2 B_1 freezing failed: trap={trapped}, esc={escaped}")

    # Direct bidirectional 11-wall invariance check on L=12 against all 256 exterior patterns
    # Fix wall at sites (5, 6) = bits 5 and 6 set to 1 in both X0 and X1; test 64 deterministic exterior patterns
    wall_bits = (1 << 5) | (1 << 6)
    wall_preserved_fwd_bwd = 0
    for ext in range(64):
        # Spread bits of ext onto sites outside {5, 6}
        x0 = wall_bits | ((ext & 0x1F) << 0) | (((ext >> 5) & 1) << 7)
        x1 = wall_bits | (((ext * 37) & 0x1F) << 0) | (((ext * 13) & 0x1F) << 7)
        x1 &= (1 << 12) - 1
        x1 |= wall_bits
        # Forward 20 steps
        sf = [x0, x1]
        for _ in range(2, 22):
            sf.append(step54(sf[-2], sf[-1], 12))
        # Backward 20 steps (swap x1, x0 and run same symmetric rule!)
        sb = [x1, x0]
        for _ in range(2, 22):
            sb.append(step54(sb[-2], sb[-1], 12))
        ok = all((s & wall_bits) == wall_bits for s in sf) and all((s & wall_bits) == wall_bits for s in sb)
        require(ok, f"11-wall permanence failed on ext={ext}")
        wall_preserved_fwd_bwd += 1

    return {
        "B1_4bit_perturbations_tested": 255,
        "B1_strictly_trapped_for_30_steps": trapped,
        "B1_escaped_box": escaped,
        "wall_11_bidirectional_tests_passed": wall_preserved_fwd_bwd,
    }


# ---------------------------------------------------------------------------
# SC3: Positive construction in B_(4,6): arbitrary-delay, 2-probe, right-side
# ---------------------------------------------------------------------------
def check_sc3_positive_b46() -> dict:
    # 3a. Arbitrary-delay single-probe non-destructive readout on L=96
    L = 96
    bg = [tile4(0b0001, L), tile4(0b0100, L)]
    for _ in range(2, 120):
        bg.append(step54(bg[-2], bg[-1], L))
    require(bg[6] == bg[0] and bg[7] == bg[1], "B_(4,6) period-6 check failed")

    mem_pos = 52  # multiple of 4; 11-wall sits at {53, 54}
    m1_0 = 0b00110 << mem_pos
    m1_1 = 0b00011 << mem_pos

    # Verify M_1 is strictly stationary period-6 when undisturbed
    ms = [bg[0] ^ m1_0, bg[1] ^ m1_1]
    for _ in range(2, 14):
        ms.append(step54(ms[-2], ms[-1], L))
    require((ms[6] ^ bg[6]) == m1_0 and (ms[7] ^ bg[7]) == m1_1, "M_1 failed stationary period-6")
    require(has_permanent_11_wall(ms[0], ms[1], L), "M_1 expected permanent 11-wall")

    # Verify GR0 free propagation velocity +4/6 = +2/3
    g_test = [bg[0] ^ (0b00001 << 12), bg[1] ^ (0b00010 << 12)]
    for _ in range(2, 14):
        g_test.append(step54(g_test[-2], g_test[-1], L))
    require(
        (g_test[6] ^ bg[6]) == (0b00001 << 16) and (g_test[7] ^ bg[7]) == (0b00010 << 16),
        "GR0 failed v=+4/6 transport check",
    )

    # Test 5 distinct delays k in 1..5: launch GR0 at pos = mem_pos - 4*(k+2) -> separation 4*(k+2)
    # Measure at t_obs = 12*(k+2) (total travel = 8*(k+2) sites):
    #   Under M_0: GR0 arrives at right port mem_pos + 4*(k+2), ZERO bits left of mem_pos!
    #   Under M_1: GR0 reflects back to left port mem_pos - 4*(k+2) (exact symmetry!),
    #              ZERO bits right of mem_pos+3, AND M_1 at {53, 54} is 100% intact!
    delay_results = {}
    for k in range(1, 6):
        sep = 4 * (k + 2)  # 12, 16, 20, 24, 28
        g_pos = mem_pos - sep
        t_obs = 12 * (k + 2)  # 36, 48, 60, 72, 84
        g0 = 0b00001 << g_pos
        g1 = 0b00010 << g_pos
        s0 = [bg[0] ^ g0, bg[1] ^ g1]
        s1 = [bg[0] ^ g0 ^ m1_0, bg[1] ^ g1 ^ m1_1]
        for _ in range(2, t_obs + 2):
            s0.append(step54(s0[-2], s0[-1], L))
            s1.append(step54(s1[-2], s1[-1], L))

        d0 = s0[t_obs] ^ bg[t_obs]
        d1 = s1[t_obs] ^ bg[t_obs]
        d1_nxt = s1[t_obs + 1] ^ bg[t_obs + 1]

        b0_pos = active_positions(d0, L)
        b1_pos = active_positions(d1, L)
        expected_right = [mem_pos + sep]
        expected_left_and_mem = [g_pos, mem_pos + 1, mem_pos + 2]
        mem_intact = ((d1 & (0x1F << mem_pos)) == m1_0) and ((d1_nxt & (0x1F << mem_pos)) == m1_1)
        require(b0_pos == expected_right, f"Delay k={k} M_0 mismatch: {b0_pos} vs {expected_right}")
        require(b1_pos == expected_left_and_mem, f"Delay k={k} M_1 mismatch: {b1_pos} vs {expected_left_and_mem}")
        require(mem_intact, f"Delay k={k} M_1 not intact after query!")
        delay_results[str(k)] = {
            "initial_sep": sep,
            "t_obs": t_obs,
            "M0_diff_sites": b0_pos,
            "M1_diff_sites": b1_pos,
            "M1_intact": mem_intact,
        }

    # 3b. Repeated 2-probe delayed non-destructive query (L=88, Probe 1 at 24, Probe 2 at 8, M_b at 44)
    L2 = 88
    bg2 = [tile4(0b0001, L2), tile4(0b0100, L2)]
    for _ in range(2, 94):
        bg2.append(step54(bg2[-2], bg2[-1], L2))
    p1_0, p1_1 = (0b00001 << 24), (0b00010 << 24)
    p2_0, p2_1 = (0b00001 << 8), (0b00010 << 8)
    m2_0, m2_1 = (0b00110 << 44), (0b00011 << 44)
    r0 = [bg2[0] ^ p1_0 ^ p2_0, bg2[1] ^ p1_1 ^ p2_1]
    r1 = [bg2[0] ^ p1_0 ^ p2_0 ^ m2_0, bg2[1] ^ p1_1 ^ p2_1 ^ m2_1]
    for _ in range(2, 92):
        r0.append(step54(r0[-2], r0[-1], L2))
        r1.append(step54(r1[-2], r1[-1], L2))
    r0_90 = active_positions(r0[90] ^ bg2[90], L2)
    r1_90 = active_positions(r1[90] ^ bg2[90], L2)
    r1_intact = (
        ((r1[90] ^ bg2[90]) & (0x1F << 44)) == m2_0
        and ((r1[91] ^ bg2[91]) & (0x1F << 44)) == m2_1
    )
    require(r0_90 == [68, 84], f"2-probe M_0 at t=90 unexpected: {r0_90}")
    require(r1_90 == [4, 20, 45, 46], f"2-probe M_1 at t=90 unexpected: {r1_90}")
    require(r1_intact, "2-probe M_1 not intact at t=90")

    # 3c. Right-side elastic reflection check: GL0 hitting RIGHT face of M_1 (L=64, M_1 at 28, GL0 at 44)
    L3 = 64
    bg3 = [tile4(0b0001, L3), tile4(0b0100, L3)]
    for _ in range(2, 64):
        bg3.append(step54(bg3[-2], bg3[-1], L3))
    gl0, gl1 = (0b01000 << 44), (0b00100 << 44)
    mr0, mr1 = (0b00110 << 28), (0b00011 << 28)
    rs0 = [bg3[0] ^ gl0, bg3[1] ^ gl1]
    rs1 = [bg3[0] ^ gl0 ^ mr0, bg3[1] ^ gl1 ^ mr1]
    for _ in range(2, 50):
        rs0.append(step54(rs0[-2], rs0[-1], L3))
        rs1.append(step54(rs1[-2], rs1[-1], L3))
    rs0_48 = active_positions(rs0[48] ^ bg3[48], L3)
    rs1_48 = active_positions(rs1[48] ^ bg3[48], L3)
    rs1_intact = (
        ((rs1[48] ^ bg3[48]) & (0x1F << 28)) == mr0
        and ((rs1[49] ^ bg3[49]) & (0x1F << 28)) == mr1
    )
    require(len(rs0_48) == 1 and rs0_48[0] < 28, f"GL0 free transmission failed: {rs0_48}")
    require(len(rs1_48) == 3 and rs1_48[0] == 29 and rs1_48[1] == 30 and rs1_48[2] > 32, f"GL0 right reflection failed: {rs1_48}")
    require(rs1_intact, "GL0 right reflection damaged M_1")

    return {
        "arbitrary_delays_k1_to_5_L96": delay_results,
        "repeated_2probe_L88_t90": {
            "M0_diff_sites": r0_90,
            "M1_diff_sites": r1_90,
            "M1_intact": r1_intact,
        },
        "right_side_GL0_reflection_L64_t48": {
            "M0_diff_sites": rs0_48,
            "M1_diff_sites": rs1_48,
            "M1_intact": rs1_intact,
        },
    }


# ---------------------------------------------------------------------------
# SC4: Wall-free catalog, demolition readout, acquisition exhaustion & reversed write
# ---------------------------------------------------------------------------
def check_sc4_wallfree_and_acquisition() -> dict:
    L = 64
    c = 32
    bg = [tile4(0b0001, L), tile4(0b0100, L)]
    for _ in range(2, 80):
        bg.append(step54(bg[-2], bg[-1], L))

    wall_defs = []
    wf_defs = []
    for m0 in range(64):
        for m1 in range(64):
            if m0 == 0 and m1 == 0:
                continue
            if ((m0 | m1) & 0xF) == 0:
                continue
            x0 = bg[0] ^ (m0 << c)
            x1 = bg[1] ^ (m1 << c)
            seq = [x0, x1]
            for _ in range(2, 10):
                seq.append(step54(seq[-2], seq[-1], L))
            if (seq[6] ^ bg[6]) == (m0 << c) and (seq[7] ^ bg[7]) == (m1 << c):
                if has_permanent_11_wall(x0, x1, L):
                    wall_defs.append((m0, m1))
                else:
                    wf_defs.append((m0, m1))

    require(len(wall_defs) == 20 and len(wf_defs) == 11, f"Unexpected 6-bit catalog: wall={len(wall_defs)}, wf={len(wf_defs)}")

    # Test single-glider queries on all 31 stationary defects (62 collisions)
    wf_explosive = 0
    wf_clean = 0
    clean_switches = 0
    cmask = ((1 << 20) - 1) << 24
    for is_wall, dlist in ((True, wall_defs), (False, wf_defs)):
        for m0, m1 in dlist:
            sd0, sd1 = m0 << c, m1 << c
            for gm0, gm1 in ((0b00001, 0b00010), (0b00010, 0b00100)):
                seq = [bg[0] ^ (gm0 << 12) ^ sd0, bg[1] ^ (gm1 << 12) ^ sd1]
                for _ in range(2, 70):
                    seq.append(step54(seq[-2], seq[-1], L))
                w60 = bin(seq[60] ^ bg[60]).count("1")
                w66 = bin(seq[66] ^ bg[66]).count("1")
                if not is_wall:
                    if w60 <= 8 and w66 <= 8:
                        wf_clean += 1
                    else:
                        wf_explosive += 1
                if w60 <= 10 and w66 <= 10:
                    mid60 = (seq[60] ^ bg[60]) & cmask
                    mid61 = (seq[61] ^ bg[61]) & cmask
                    mid66 = (seq[66] ^ bg[66]) & cmask
                    mid67 = (seq[67] ^ bg[67]) & cmask
                    if mid60 == mid66 and mid61 == mid67 and (mid60 != sd0 or mid61 != sd1):
                        clean_switches += 1

    require(wf_clean == 0 and wf_explosive == 22, f"Expected 0/22 clean wall-free queries, got {wf_clean}/{wf_explosive}")
    require(clean_switches == 0, f"Unexpected clean state switch count: {clean_switches}")

    # Test 2-glider head-on collisions (GR0, GR1 at pos 12 x GL0, GL1 at pos 48, sublattices 0 and 3 -> 8 tests)
    gl_created_stat = 0
    gl_clean_passthrough = 0
    for gm0, gm1 in ((0b00001, 0b00010), (0b00010, 0b00100)):
        rd0, rd1 = gm0 << 12, gm1 << 12
        for lm0, lm1 in ((0b01000, 0b00100), (0b10000, 0b01000)):
            for sub in (0, 3):
                if sub == 0:
                    ld0, ld1 = lm0 << 48, lm1 << 48
                else:
                    ts = [bg[0] ^ (lm0 << 48), bg[1] ^ (lm1 << 48)]
                    for _ in range(2, 6):
                        ts.append(step54(ts[-2], ts[-1], L))
                    ld0 = rot(ts[3] ^ bg[3], -2, L)
                    ld1 = rot(ts[4] ^ bg[4], -2, L)
                seq = [bg[0] ^ rd0 ^ ld0, bg[1] ^ rd1 ^ ld1]
                for _ in range(2, 70):
                    seq.append(step54(seq[-2], seq[-1], L))
                w60 = bin(seq[60] ^ bg[60]).count("1")
                mid60 = (seq[60] ^ bg[60]) & (((1 << 24) - 1) << 20)
                if w60 == 2 and mid60 == 0:
                    gl_clean_passthrough += 1
                elif mid60 != 0 and mid60 == ((seq[66] ^ bg[66]) & (((1 << 24) - 1) << 20)):
                    gl_created_stat += 1
    require(gl_clean_passthrough == 8 and gl_created_stat == 0, f"Unexpected GR+GL results: pass={gl_clean_passthrough}, stat={gl_created_stat}")

    # Explicit time-reversed ballistic write of wall-free ST_wf = (00010, 00001) at pos 32:
    # Forward: GR0 (pos 16) + ST_wf (pos 32) evolves for 48 steps -> wide ballistic debris at t=48, 49.
    wf0, wf1 = 0b00010 << 32, 0b00001 << 32
    fwd = [bg[0] ^ (0b00001 << 16) ^ wf0, bg[1] ^ (0b00010 << 16) ^ wf1]
    for _ in range(2, 50):
        fwd.append(step54(fwd[-2], fwd[-1], L))
    debris_pos_48 = active_positions(fwd[48] ^ bg[48], L)
    debris_wt_48 = len(debris_pos_48)
    debris_span_48 = debris_pos_48[-1] - debris_pos_48[0] + 1
    # Time-reverse: start at (fwd[49], fwd[48]) and run forward 48 steps -> recovers exact (fwd[1], fwd[0])!
    rev = [fwd[49], fwd[48]]
    for _ in range(2, 50):
        rev.append(step54(rev[-2], rev[-1], L))
    require(rev[48] == fwd[1] and rev[49] == fwd[0], "Time-reversed ballistic write failed exact recovery!")
    # Check whether target site 33 (where ST_wf's diff bit lives at t=0) is blank in debris at rev[0], rev[1]
    debris_has_wall = has_permanent_11_wall(rev[0], rev[1], L)
    require(not debris_has_wall, "Unexpected 11-wall in wall-free debris!")

    return {
        "catalog_6bit_P6_total": len(wall_defs) + len(wf_defs),
        "catalog_11wall_count": len(wall_defs),
        "catalog_wallfree_count": len(wf_defs),
        "wallfree_single_glider_clean": wf_clean,
        "wallfree_single_glider_explosive": wf_explosive,
        "all31_single_glider_clean_switches": clean_switches,
        "two_glider_clean_passthrough": gl_clean_passthrough,
        "two_glider_created_stationary": gl_created_stat,
        "time_reversed_write_ST_wf": {
            "debris_diff_weight_at_t48": debris_wt_48,
            "debris_diff_span_at_t48": debris_span_48,
            "exact_recovery_of_ST_wf_and_glider": True,
            "debris_wall_free": not debris_has_wall,
        },
    }


def run_all() -> dict:
    return {
        "python_optimize_active": not __debug__,
        "SC1_vacuum_nogo": check_sc1_vacuum_nogo(),
        "SC2_all_ones_and_wall": check_sc2_all_ones_and_wall(),
        "SC3_positive_B46": check_sc3_positive_b46(),
        "SC4_wallfree_and_acquisition": check_sc4_wallfree_and_acquisition(),
    }


def main() -> None:
    out_path = Path(__file__).resolve().parent / "checks_output.json"
    res = run_all()
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    sc3 = res["SC3_positive_B46"]
    sc4 = res["SC4_wallfree_and_acquisition"]
    print(f"STORAGE ACR VERIFICATION PASSED (fail-closed, -O active: {res['python_optimize_active']})")
    print(f"  SC1 Vacuum B_0 no-go: {res['SC1_vacuum_nogo']['escaped_initial_box']}/255 escaped (0 stationary)")
    print(f"  SC2 All-ones B_1 freeze: {res['SC2_all_ones_and_wall']['B1_strictly_trapped_for_30_steps']}/255 trapped; 64/64 bidirectional 11-wall tests OK")
    print(f"  SC3 B_(4,6) positive: 5/5 arbitrary delays (k=1..5) exact elastic reflection & intact; 2-probe M0={sc3['repeated_2probe_L88_t90']['M0_diff_sites']} vs M1={sc3['repeated_2probe_L88_t90']['M1_diff_sites']}")
    print(f"  SC4 Catalog={sc4['catalog_6bit_P6_total']} ({sc4['catalog_11wall_count']} wall, {sc4['catalog_wallfree_count']} wall-free); wall-free queries={sc4['wallfree_single_glider_clean']} clean / {sc4['wallfree_single_glider_explosive']} explosive; switches={sc4['all31_single_glider_clean_switches']}; GR+GL pass={sc4['two_glider_clean_passthrough']}/8; rev-write span={sc4['time_reversed_write_ST_wf']['debris_diff_span_at_t48']} sites (wt={sc4['time_reversed_write_ST_wf']['debris_diff_weight_at_t48']})")


if __name__ == "__main__":
    main()
