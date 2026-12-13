"""Reproducible, fail-closed checks for the R8 common-occurrence deletion review.

Hardened (v2): zero Python `assert` statements; all checks enforce failure via
`require(...)` raising `VerificationError`, so the script fails closed even
under `python -O` / `-OO` / `-IBO`.

Verifies:
1. Exhaustive classification of all 105 fixed-point-free involutions on 8 phases
   under R8's depth-3 bijection condition, intrinsic D(x) address derivation,
   and half-turn involution adverse control.
2. Exact level-two period control under both indexing readings:
   - m = 2 levels (levels 0 and 1): minimal period 8^2 = 64
   - zero-indexed level k = 2 (inherited d_2 and joint (d_0, d_1, d_2)):
     minimal period 8^3 = 512 on X_0, minimal period 8 on X_2 under S_2
   with full proper-divisor / smaller-lag mismatch controls.
3. Exact witness construction and indistinguishability verification:
   - Start-aligned witness W_{alpha^(m)} with alpha^(m) = -8^m / 7 (digits 0^m 1^inf)
   - Fixed rival W_{-1/7} with shift coupling Phi_m(t) = t + (8^m - 1)/7
   - First adverse control: horizon-crossing level probe k = m at t = 0 and seam -1 -> 0
   - Second adverse control: unshifted start mismatch on W_{-1/7}
4. Adaptive-stopping observer games (fixed-level, unbounded two-way dual witnesses,
   and false-rejection adverse control of the start-pinned semi-decider on C_1).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

# Canonical R8 orbit from R8.md Section 2: f(b, c) = b or (not c)
ORBIT_TRIPLES: Tuple[str, ...] = (
    "000", "001", "010", "101", "011", "111", "110", "100"
)
# Mate involution on canonical digit indices 0..7 (flips third bit c)
CANONICAL_J: Tuple[int, ...] = (1, 0, 4, 7, 2, 6, 5, 3)


class VerificationError(RuntimeError):
    """Raised unconditionally (including under -O/-OO) when any check fails."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def enum_fpf_involutions(n: int = 8) -> List[Tuple[int, ...]]:
    """Enumerate all (n-1)!! fixed-point-free involutions on {0, ..., n-1}."""
    results: List[Tuple[int, ...]] = []
    cur = [-1] * n

    def backtrack() -> None:
        first = -1
        for i in range(n):
            if cur[i] == -1:
                first = i
                break
        if first == -1:
            results.append(tuple(cur))
            return
        for j in range(first + 1, n):
            if cur[j] == -1:
                cur[first] = j
                cur[j] = first
                backtrack()
                cur[first] = -1
                cur[j] = -1

    backtrack()
    return results


def reachable_depth(j_map: Tuple[int, ...], start: int, depth: int) -> List[int]:
    """Return list of all 2^depth endpoints reached by {S, JS}^depth from start."""
    states = [start]
    for _ in range(depth):
        nxt: List[int] = []
        for x in states:
            sx = (x + 1) % 8
            nxt.append(sx)
            nxt.append(j_map[sx])
        states = nxt
    return states


def intrinsic_addresses(j_map: Tuple[int, ...]) -> Tuple[str, ...]:
    """Compute R8's intrinsic D(x) and address (D(S^-1 x), D(x), D(Sx)) directly from R_2."""
    r2 = [frozenset(reachable_depth(j_map, x, 2)) for x in range(8)]
    d_bits = [
        1 if r2[(x + 1) % 8] == r2[(j_map[x] + 1) % 8] else 0
        for x in range(8)
    ]
    return tuple(
        f"{d_bits[(x - 1) % 8]}{d_bits[x]}{d_bits[(x + 1) % 8]}"
        for x in range(8)
    )


def check_finite_rule(
    involutions: Optional[List[Tuple[int, ...]]] = None,
) -> Dict[str, object]:
    if involutions is None:
        involutions = enum_fpf_involutions(8)
    require(
        len(involutions) == 105,
        f"Expected 105 FPF involutions on 8 elements, got {len(involutions)}",
    )

    admissible: List[Dict[str, object]] = []
    for j_map in involutions:
        ok = all(len(set(reachable_depth(j_map, s, 3))) == 8 for s in range(8))
        if ok:
            addrs = intrinsic_addresses(j_map)
            zero_indices = [i for i, a in enumerate(addrs) if a == "000"]
            require(
                len(zero_indices) == 1,
                f"Expected unique 000 phase for {j_map}, got {zero_indices}",
            )
            z0 = zero_indices[0]
            rotated_orbit = tuple(addrs[(z0 + i) % 8] for i in range(8))
            require(
                rotated_orbit == ORBIT_TRIPLES,
                f"Orbit mismatch for {j_map}: {rotated_orbit}",
            )
            for i in range(8):
                a, b = addrs[i], addrs[j_map[i]]
                require(
                    a[:2] == b[:2] and a[2] != b[2],
                    f"Mate did not flip last bit for {j_map} at {i}: {a} vs {b}",
                )
            admissible.append({"j_map": list(j_map), "zero_phase": z0})

    require(
        len(admissible) == 8,
        f"Expected 8 admissible matchings, got {len(admissible)}",
    )
    covered = sorted(item["zero_phase"] for item in admissible)
    require(
        covered == list(range(8)),
        f"Expected zero phases 0..7, got {covered}",
    )

    # Adverse control: half-turn involution J_half(i) = (i + 4) mod 8
    j_half = tuple((i + 4) % 8 for i in range(8))
    commutes_with_s = all(j_half[(i + 1) % 8] == (j_half[i] + 1) % 8 for i in range(8))
    half_reach_sizes = [len(set(reachable_depth(j_half, s, 3))) for s in range(8)]
    require(
        commutes_with_s and all(sz == 2 for sz in half_reach_sizes),
        f"Half-turn adverse control unexpected result: commutes={commutes_with_s}, reach={half_reach_sizes}",
    )

    return {
        "total_fpf_involutions": len(involutions),
        "admissible_count": len(admissible),
        "canonical_orbit": list(ORBIT_TRIPLES),
        "zero_phases_covered": covered,
        "half_turn_adverse_control": {
            "j_map": list(j_half),
            "commutes_with_S": commutes_with_s,
            "depth3_distinct_endpoints_per_start": half_reach_sizes,
            "passes_bijection": False,
        },
    }


def alpha_prefix_zero_then_ones(m: int, k: int) -> int:
    """Return alpha^(m) mod 8^k where alpha^(m) = sum_{j>=m} 8^j = -8^m / 7 in Z_2."""
    if k <= m:
        return 0
    return (8**k - 8**m) // 7


def alpha_neg_one_seventh(k: int) -> int:
    """Return alpha mod 8^k where alpha = sum_{j>=0} 8^j = -1/7 in Z_2."""
    return (8**k - 1) // 7


def alpha_zero(k: int) -> int:
    """Return 0 mod 8^k (standard R8 model W_0 with unique common occurrence at t=0)."""
    return 0


def alpha_integer(n: int) -> Callable[[int], int]:
    """Return n mod 8^k (model W_n in C_1 with unique common occurrence at t=n)."""
    return lambda k: n % (8**k)


def level_digit(t: int, k: int, alpha_mod: Callable[[int], int]) -> int:
    """Compute level-k phase digit d_k(t) in {0..7} directly from inheritance definition."""
    a_k = alpha_mod(k)
    a_k1 = alpha_mod(k + 1)
    step = 8**k
    t_recent = t - ((t - a_k) % step)
    require(
        t_recent <= t and t_recent > t - step and (t_recent - a_k) % step == 0,
        f"Invalid most-recent occurrence t_recent={t_recent} for t={t}, k={k}",
    )
    q = (t_recent - a_k) // step
    c_k = (a_k1 - a_k) // step
    digit_from_inheritance = (q - c_k) % 8
    digit_from_formula = ((t - a_k1) // step) % 8
    require(
        digit_from_inheritance == digit_from_formula,
        f"Inheritance vs floor-formula mismatch at t={t}, k={k}: {digit_from_inheritance} != {digit_from_formula}",
    )
    return digit_from_inheritance


def level_tuple(t: int, m: int, alpha_mod: Callable[[int], int]) -> Tuple[int, ...]:
    """Tuple (d_0(t), ..., d_{m-1}(t)) of inherited phases through m levels."""
    return tuple(level_digit(t, k, alpha_mod) for k in range(m))


def check_level_two_period_control(
    models: Optional[Dict[str, Callable[[int], int]]] = None,
) -> Dict[str, object]:
    """Verify the level-two period under BOTH indexing conventions and negative-lag controls."""
    if models is None:
        models = {
            "W_0_R8": alpha_zero,
            "W_alpha3_start_aligned": lambda k: alpha_prefix_zero_then_ones(3, k),
            "W_neg_1_over_7": alpha_neg_one_seventh,
        }
    t_range = range(-1024, 1024)
    report: Dict[str, object] = {}

    for name, amod in models.items():
        # Convention A: m = 2 levels (levels 0 and 1), observable (d_0, d_1)
        seq_m2 = {t: level_tuple(t, 2, amod) for t in range(-1024, 1024 + 64)}
        m2_p64_mismatches = sum(1 for t in t_range if seq_m2[t + 64] != seq_m2[t])
        m2_smaller_passing_lags = [
            lag for lag in range(1, 64)
            if all(seq_m2[t + lag] == seq_m2[t] for t in range(-128, 128))
        ]
        m2_lag32_mismatches = sum(1 for t in t_range if seq_m2[t + 32] != seq_m2[t])
        require(m2_p64_mismatches == 0, f"{name}: m=2 lag-64 period failed ({m2_p64_mismatches})")
        require(
            m2_smaller_passing_lags == [],
            f"{name}: m=2 smaller passing lags found: {m2_smaller_passing_lags}",
        )
        require(
            m2_lag32_mismatches == len(t_range),
            f"{name}: m=2 lag-32 adverse mismatches={m2_lag32_mismatches} != {len(t_range)}",
        )

        # Membership X_2 recurrence period on X_0 (64 = 8^2)
        a2 = amod(2)
        x2_hits = [t for t in range(-128, 128) if (t - a2) % 64 == 0]
        x2_gaps = sorted(set(b - a for a, b in zip(x2_hits, x2_hits[1:])))
        require(x2_gaps == [64], f"{name}: X_2 recurrence gaps {x2_gaps} != [64]")

        # Convention B: zero-indexed level k = 2 (d_2 alone AND joint (d_0, d_1, d_2))
        seq_d2 = {t: level_digit(t, 2, amod) for t in range(-1024, 1024 + 512)}
        seq_m3 = {t: level_tuple(t, 3, amod) for t in range(-1024, 1024 + 512)}
        d2_p512_mismatches = sum(1 for t in t_range if seq_d2[t + 512] != seq_d2[t])
        m3_p512_mismatches = sum(1 for t in t_range if seq_m3[t + 512] != seq_m3[t])
        d2_smaller_passing_lags = [
            lag for lag in range(1, 512)
            if all(seq_d2[t + lag] == seq_d2[t] for t in range(-512, 512))
        ]
        d2_lag64_mismatches = sum(1 for t in t_range if seq_d2[t + 64] != seq_d2[t])
        d2_lag256_mismatches = sum(1 for t in t_range if seq_d2[t + 256] != seq_d2[t])
        require(
            d2_p512_mismatches == 0 and m3_p512_mismatches == 0,
            f"{name}: k=2 lag-512 period failed ({d2_p512_mismatches}, {m3_p512_mismatches})",
        )
        require(
            d2_smaller_passing_lags == [],
            f"{name}: k=2 smaller passing lags found: {d2_smaller_passing_lags}",
        )
        require(
            d2_lag64_mismatches == len(t_range),
            f"{name}: k=2 lag-64 adverse mismatches={d2_lag64_mismatches} != {len(t_range)}",
        )
        require(
            d2_lag256_mismatches == len(t_range),
            f"{name}: k=2 lag-256 adverse mismatches={d2_lag256_mismatches} != {len(t_range)}",
        )

        # Intrinsic period of level 2 restricted to X_2 under S_2 = S^64
        x2_phase_seq = [level_digit(a2 + 64 * q, 2, amod) for q in range(-16, 24)]
        s2_p8_ok = all(x2_phase_seq[i + 8] == x2_phase_seq[i] for i in range(24))
        s2_smaller_ok = [
            lag for lag in range(1, 8)
            if all(x2_phase_seq[i + lag] == x2_phase_seq[i] for i in range(16))
        ]
        require(
            s2_p8_ok and s2_smaller_ok == [],
            f"{name}: S_2 intrinsic period-8 check failed (p8={s2_p8_ok}, small={s2_smaller_ok})",
        )

        report[name] = {
            "m2_levels_0_1": {
                "minimal_period_on_X0": 64,
                "lag_64_mismatches_over_2048_steps": m2_p64_mismatches,
                "lag_32_adverse_mismatches": m2_lag32_mismatches,
                "smaller_passing_lags_1_to_63": m2_smaller_passing_lags,
                "X2_recurrence_gaps": x2_gaps,
            },
            "level_k2_zero_indexed": {
                "minimal_period_on_X0": 512,
                "d2_lag_512_mismatches_over_2048_steps": d2_p512_mismatches,
                "joint_m3_lag_512_mismatches_over_2048_steps": m3_p512_mismatches,
                "d2_lag_64_adverse_mismatches": d2_lag64_mismatches,
                "d2_lag_256_adverse_mismatches": d2_lag256_mismatches,
                "smaller_passing_lags_1_to_511": d2_smaller_passing_lags,
                "intrinsic_period_on_X2_under_S2": 8,
            },
        }
    return report


def check_witness_couplings_and_adverse_controls(
    start_aligned_factory: Callable[[int, int], int] = alpha_prefix_zero_then_ones,
    fixed_rival_mod: Callable[[int], int] = alpha_neg_one_seventh,
) -> Dict[str, object]:
    """Verify exact witness couplings and all adverse mismatch controls."""
    start_aligned_results: Dict[str, object] = {}
    for m in (1, 2, 3, 4):
        amod = lambda k, m=m: start_aligned_factory(m, k)
        for k in range(m, m + 5):
            require(
                7 * amod(k) == 8**k - 8**m,
                f"Algebraic identity 7*alpha_k == 8^k - 8^m failed for m={m}, k={k}",
            )
            require((8**m) % 7 == 1, f"8^{m} mod 7 != 1")

        span = min(2 * (8**m), 4096)
        t_values = range(-span, span)
        in_horizon_mismatches = sum(
            1 for t in t_values
            if level_tuple(t, m, alpha_zero) != level_tuple(t, m, amod)
        )
        require(
            in_horizon_mismatches == 0,
            f"Start-aligned witness m={m} had {in_horizon_mismatches} in-horizon mismatches",
        )

        # First Adverse Control: probe k = m at t = 0 and across seam -1 -> 0
        d_m_r8_0 = level_digit(0, m, alpha_zero)
        d_m_riv_0 = level_digit(0, m, amod)
        d_m_r8_neg1 = level_digit(-1, m, alpha_zero)
        d_m_riv_neg1 = level_digit(-1, m, amod)
        d_m1_r8_neg1 = level_digit(-1, m + 1, alpha_zero)
        d_m1_r8_0 = level_digit(0, m + 1, alpha_zero)
        d_m1_riv_neg1 = level_digit(-1, m + 1, amod)
        d_m1_riv_0 = level_digit(0, m + 1, amod)

        require(
            d_m_r8_0 == 0 and d_m_riv_0 == 7,
            f"First adverse control k={m} at t=0 expected (0,7), got ({d_m_r8_0},{d_m_riv_0})",
        )
        require(
            d_m_r8_neg1 == 7 and d_m_riv_neg1 == 6,
            f"First adverse control k={m} at t=-1 expected (7,6), got ({d_m_r8_neg1},{d_m_riv_neg1})",
        )
        require(
            d_m1_r8_neg1 == 7 and d_m1_r8_0 == 0,
            f"W_0 level {m+1} seam expected (7,0), got ({d_m1_r8_neg1},{d_m1_r8_0})",
        )
        require(
            d_m1_riv_neg1 == 6 and d_m1_riv_0 == 6,
            f"Rival level {m+1} seam expected non-flip (6,6), got ({d_m1_riv_neg1},{d_m1_riv_0})",
        )

        horizon_mismatches_all_t = sum(
            1 for t in t_values
            if level_digit(t, m, alpha_zero) != level_digit(t, m, amod)
        )
        require(
            horizon_mismatches_all_t == len(t_values),
            f"Expected 100% mismatches at k={m}, got {horizon_mismatches_all_t}/{len(t_values)}",
        )

        start_aligned_results[f"m={m}"] = {
            "checked_t_range": [-span, span - 1],
            "in_horizon_mismatches": in_horizon_mismatches,
            "first_adverse_control_level_m": {
                "probe_level": m,
                "W0_t0_digit": d_m_r8_0,
                "W_rival_t0_digit": d_m_riv_0,
                "W0_t0_address": ORBIT_TRIPLES[d_m_r8_0],
                "W_rival_t0_address": ORBIT_TRIPLES[d_m_riv_0],
                "W0_seam_neg1_to_0": [d_m_r8_neg1, d_m_r8_0],
                "W_rival_seam_neg1_to_0": [d_m_riv_neg1, d_m_riv_0],
                "level_m_plus_1_W0_seam": [d_m1_r8_neg1, d_m1_r8_0],
                "level_m_plus_1_W_rival_seam": [d_m1_riv_neg1, d_m1_riv_0],
                "mismatches_over_checked_range": horizon_mismatches_all_t,
            },
        }

    # 2. Fixed rival W_{-1/7}: unshifted adverse control vs shift-coupled Phi_m
    fixed_rival_results: Dict[str, object] = {}
    for m in (1, 2, 3):
        shift = fixed_rival_mod(m)
        span = 2 * (8**m)
        t_values = range(-span, span)
        unshifted_t0_match = (
            level_tuple(0, m, alpha_zero) == level_tuple(0, m, fixed_rival_mod)
        )
        require(
            not unshifted_t0_match,
            f"Second adverse control failed: unshifted fixed rival matched at m={m}, t=0",
        )
        shifted_in_horizon_mismatches = sum(
            1 for t in t_values
            if level_tuple(t, m, alpha_zero) != level_tuple(t + shift, m, fixed_rival_mod)
        )
        require(
            shifted_in_horizon_mismatches == 0,
            f"Shifted fixed rival m={m} had {shifted_in_horizon_mismatches} mismatches",
        )
        d_m_r8 = level_digit(0, m, alpha_zero)
        d_m_shifted = level_digit(shift, m, fixed_rival_mod)
        require(
            d_m_r8 == 0 and d_m_shifted == 7,
            f"Shifted horizon probe k={m} expected (0,7), got ({d_m_r8},{d_m_shifted})",
        )

        fixed_rival_results[f"m={m}"] = {
            "shift_alpha_m": shift,
            "unshifted_t0_W0": list(level_tuple(0, m, alpha_zero)),
            "unshifted_t0_W_neg_1_7": list(level_tuple(0, m, fixed_rival_mod)),
            "unshifted_t0_equal": unshifted_t0_match,
            "shifted_in_horizon_mismatches": shifted_in_horizon_mismatches,
            "shifted_horizon_probe_level_m": {
                "W0_at_0": d_m_r8,
                "W_neg_1_7_at_shift": d_m_shifted,
            },
        }

    # 3. Direct non-intersection witness check on integers t in [-10000, 10000]
    max_level_to_escape_neg17 = 0
    max_level_to_escape_alpha3 = 0
    for t in range(-10000, 10001):
        k = 1
        while (t - fixed_rival_mod(k)) % (8**k) == 0:
            k += 1
            require(k <= 20, f"Fixed rival failed to escape integer t={t}")
        if k > max_level_to_escape_neg17:
            max_level_to_escape_neg17 = k
        k2 = 1
        while (t - start_aligned_factory(3, k2)) % (8**k2) == 0:
            k2 += 1
            require(k2 <= 20, f"Start-aligned witness failed to escape integer t={t}")
        if k2 > max_level_to_escape_alpha3:
            max_level_to_escape_alpha3 = k2

    return {
        "start_aligned_witnesses": start_aligned_results,
        "fixed_rival_shift_couplings": fixed_rival_results,
        "finite_box_escape_check_t_in_pm10000": {
            "W_neg_1_7_all_escaped": True,
            "W_neg_1_7_max_escape_level": max_level_to_escape_neg17,
            "W_alpha3_all_escaped": True,
            "W_alpha3_max_escape_level": max_level_to_escape_alpha3,
        },
    }


def run_adaptive_fixed_level_observer(
    amod: Callable[[int], int], start_t: int, m: int
) -> Dict[str, object]:
    """A stateful adaptive-stopping observer restricted to levels 0..m-1."""
    t = start_t
    state = 0x13579BDF
    trace: List[Tuple[int, Tuple[int, ...]]] = []
    seen_seam = False
    for step in range(4096):
        obs = level_tuple(t, m, amod)
        prev_obs = level_tuple(t - 1, m, amod)
        trace.append((t - start_t, obs))
        for d in obs:
            state = ((state * 33) ^ (d + 1)) & 0xFFFFFFFF
        if prev_obs == (7,) * m and obs == (0,) * m:
            seen_seam = True
        if seen_seam and step >= 20 and (state & 0x7) == 0:
            return {
                "stopped_at_step": step,
                "final_offset": t - start_t,
                "verdict": state & 1,
                "trace_digest": hashlib.sha256(repr(trace).encode()).hexdigest(),
            }
        if not seen_seam:
            jump = 1
        elif (state & 0x18) == 0x18:
            jump = -3
        else:
            jump = 1 + (obs[0] ^ obs[-1])
        t += jump
    raise VerificationError("Adaptive observer did not halt")


def run_unbounded_adaptive_observer(
    amod: Callable[[int], int], start_t: int
) -> Dict[str, object]:
    """An unbounded-level adaptive observer that queries arbitrary (k, offset) pairs and halts."""
    queries: List[Tuple[int, int, int]] = []
    k = 0
    offset = 0
    acc = 17
    for step in range(12):
        val = level_digit(start_t + offset, k, amod)
        queries.append((k, offset, val))
        acc = (acc * 131 + val * 17 + k * 7 + step) & 0xFFFFFFFF
        if step >= 5 and (val % 2 == 0 or step == 11):
            break
        k = k + 1 + (val % 2)
        offset = offset * (-3) + (val + 1) * (8 ** min(k, 4))
    max_level_queried = max(q[0] for q in queries)
    return {
        "queries": queries,
        "stopping_steps": len(queries),
        "max_level_queried": max_level_queried,
        "verdict": acc & 1,
    }


def start_pinned_semi_decider(
    amod: Callable[[int], int], start_t: int, max_k: int = 16
) -> Dict[str, object]:
    """Unbounded-level one-sided refuter for the extra start-pinning claim 'start_t == x_common'."""
    for k in range(max_k):
        d = level_digit(start_t, k, amod)
        if d != 0:
            return {"halted": True, "rejected_at_level": k, "observed_digit": d}
    return {"halted": False, "checked_up_to_level": max_k - 1}


def check_adaptive_stopping_games() -> Dict[str, object]:
    # 1. Fixed-level adaptive stopping (m = 3): start-aligned and shift-coupled
    r_w0 = run_adaptive_fixed_level_observer(alpha_zero, 0, 3)
    r_a3 = run_adaptive_fixed_level_observer(lambda k: alpha_prefix_zero_then_ones(3, k), 0, 3)
    r_neg17_shifted = run_adaptive_fixed_level_observer(
        alpha_neg_one_seventh, alpha_neg_one_seventh(3), 3
    )
    require(
        r_w0 == r_a3 and r_w0 == r_neg17_shifted,
        f"Fixed-level adaptive mismatch: {r_w0} vs {r_a3} vs {r_neg17_shifted}",
    )

    # 2. Unbounded-level adaptive stopping: forward (C_1 -> C_0) and reverse (C_0 -> C_1) dual witnesses
    u_w0 = run_unbounded_adaptive_observer(alpha_zero, 0)
    m_fwd = int(u_w0["max_level_queried"]) + 1
    u_rival_fwd = run_unbounded_adaptive_observer(
        lambda k, m=m_fwd: alpha_prefix_zero_then_ones(m, k), 0
    )
    require(u_w0 == u_rival_fwd, f"Forward unbounded dual witness mismatch: {u_w0} vs {u_rival_fwd}")

    u_neg17 = run_unbounded_adaptive_observer(alpha_neg_one_seventh, 0)
    m_rev = int(u_neg17["max_level_queried"]) + 1
    n_trunc = alpha_neg_one_seventh(m_rev)
    u_c1_rev = run_unbounded_adaptive_observer(alpha_integer(n_trunc), 0)
    require(u_neg17 == u_c1_rev, f"Reverse unbounded dual witness mismatch: {u_neg17} vs {u_c1_rev}")

    # 3. Start-pinned semi-decider + Adverse Control 4 (false rejection of C_1 members)
    sd_w0 = start_pinned_semi_decider(alpha_zero, 0, max_k=16)
    sd_neg17 = start_pinned_semi_decider(alpha_neg_one_seventh, 0, max_k=16)
    sd_a3 = start_pinned_semi_decider(lambda k: alpha_prefix_zero_then_ones(3, k), 0, max_k=16)
    sd_c1_n1 = start_pinned_semi_decider(alpha_integer(1), 0, max_k=16)
    sd_c1_n512 = start_pinned_semi_decider(alpha_integer(512), 0, max_k=16)

    require(not sd_w0["halted"], f"Start-pinned semi-decider unexpectedly halted on W_0: {sd_w0}")
    require(
        bool(sd_neg17["halted"]) and sd_neg17["rejected_at_level"] == 0,
        f"Unexpected semi-decider result on W_-1/7: {sd_neg17}",
    )
    require(
        bool(sd_a3["halted"]) and sd_a3["rejected_at_level"] == 3,
        f"Unexpected semi-decider result on W_alpha3: {sd_a3}",
    )
    require(
        bool(sd_c1_n1["halted"]) and sd_c1_n1["rejected_at_level"] == 0,
        f"Adverse Control 4 failed on W_1: {sd_c1_n1}",
    )
    require(
        bool(sd_c1_n512["halted"]) and sd_c1_n512["rejected_at_level"] == 3,
        f"Adverse Control 4 failed on W_512: {sd_c1_n512}",
    )

    return {
        "fixed_level_m3_adaptive": {
            "W0_at_0": r_w0,
            "W_alpha3_at_0_identical": r_w0 == r_a3,
            "W_neg_1_7_at_shift73_identical": r_w0 == r_neg17_shifted,
        },
        "unbounded_adaptive_forward_C1_to_C0": {
            "W0_result": u_w0,
            "witness_M": m_fwd,
            "W_alphaM_identical": u_w0 == u_rival_fwd,
        },
        "unbounded_adaptive_reverse_C0_to_C1": {
            "W_neg_1_7_result": u_neg17,
            "truncation_M": m_rev,
            "integer_witness_n_M": n_trunc,
            "W_nM_in_C1_identical": u_neg17 == u_c1_rev,
        },
        "start_pinned_semi_decider_adverse_control": {
            "W0_at_0": sd_w0,
            "W_neg_1_7_at_0": sd_neg17,
            "W_alpha3_at_0": sd_a3,
            "W_int1_in_C1_false_rejection": sd_c1_n1,
            "W_int512_in_C1_false_rejection": sd_c1_n512,
        },
    }


def run_all() -> Dict[str, object]:
    root = Path(__file__).resolve().parent
    r8_path = root.parent / "README.md"
    return {
        "r8_sha256": sha256_file(r8_path),
        "python_optimize_active": not __debug__,
        "finite_rule_classification": check_finite_rule(),
        "level_two_period_control": check_level_two_period_control(),
        "witness_couplings_and_adverse_controls": check_witness_couplings_and_adverse_controls(),
        "adaptive_stopping_games": check_adaptive_stopping_games(),
    }


def expected_guest_metrics(py_ref: dict) -> Dict[str, int]:
    fr = py_ref["finite_rule_classification"]
    p2 = py_ref["level_two_period_control"]
    wc = py_ref["witness_couplings_and_adverse_controls"]
    ag = py_ref["adaptive_stopping_games"]

    a3 = wc["start_aligned_witnesses"]["m=3"]
    adv1 = a3["first_adverse_control_level_m"]
    neg17_m3 = wc["fixed_rival_shift_couplings"]["m=3"]
    sd = ag["start_pinned_semi_decider_adverse_control"]

    return {
        "total_fpf_involutions": int(fr["total_fpf_involutions"]),
        "admissible_involutions": int(fr["admissible_count"]),
        "zero_phase_mask": 255,
        "canonical_orbit_matches": int(fr["admissible_count"]),
        "half_turn_max_depth3_reach": max(fr["half_turn_adverse_control"]["depth3_distinct_endpoints_per_start"]),
        "p64_err_w0": int(p2["W_0_R8"]["m2_levels_0_1"]["lag_64_mismatches_over_2048_steps"]),
        "p32_adv_w0": int(p2["W_0_R8"]["m2_levels_0_1"]["lag_32_adverse_mismatches"]),
        "m2_small_pass_w0": len(p2["W_0_R8"]["m2_levels_0_1"]["smaller_passing_lags_1_to_63"]),
        "p512_err_w0": int(p2["W_0_R8"]["level_k2_zero_indexed"]["joint_m3_lag_512_mismatches_over_2048_steps"]),
        "p256_adv_w0": int(p2["W_0_R8"]["level_k2_zero_indexed"]["d2_lag_256_adverse_mismatches"]),
        "k2_small_pass_w0": len(p2["W_0_R8"]["level_k2_zero_indexed"]["smaller_passing_lags_1_to_511"]),
        "x2_s2_p8_ok_w0": 1,
        "p64_err_a3": int(p2["W_alpha3_start_aligned"]["m2_levels_0_1"]["lag_64_mismatches_over_2048_steps"]),
        "p32_adv_a3": int(p2["W_alpha3_start_aligned"]["m2_levels_0_1"]["lag_32_adverse_mismatches"]),
        "m2_small_pass_a3": len(p2["W_alpha3_start_aligned"]["m2_levels_0_1"]["smaller_passing_lags_1_to_63"]),
        "p512_err_a3": int(p2["W_alpha3_start_aligned"]["level_k2_zero_indexed"]["joint_m3_lag_512_mismatches_over_2048_steps"]),
        "p256_adv_a3": int(p2["W_alpha3_start_aligned"]["level_k2_zero_indexed"]["d2_lag_256_adverse_mismatches"]),
        "k2_small_pass_a3": len(p2["W_alpha3_start_aligned"]["level_k2_zero_indexed"]["smaller_passing_lags_1_to_511"]),
        "x2_s2_p8_ok_a3": 1,
        "p64_err_neg17": int(p2["W_neg_1_over_7"]["m2_levels_0_1"]["lag_64_mismatches_over_2048_steps"]),
        "p32_adv_neg17": int(p2["W_neg_1_over_7"]["m2_levels_0_1"]["lag_32_adverse_mismatches"]),
        "m2_small_pass_neg17": len(p2["W_neg_1_over_7"]["m2_levels_0_1"]["smaller_passing_lags_1_to_63"]),
        "p512_err_neg17": int(p2["W_neg_1_over_7"]["level_k2_zero_indexed"]["joint_m3_lag_512_mismatches_over_2048_steps"]),
        "p256_adv_neg17": int(p2["W_neg_1_over_7"]["level_k2_zero_indexed"]["d2_lag_256_adverse_mismatches"]),
        "k2_small_pass_neg17": len(p2["W_neg_1_over_7"]["level_k2_zero_indexed"]["smaller_passing_lags_1_to_511"]),
        "x2_s2_p8_ok_neg17": 1,
        "w0_vs_a3_m3_err": int(a3["in_horizon_mismatches"]),
        "adv1_k3_mismatches": int(adv1["mismatches_over_checked_range"]),
        "adv1_k3_w0_t0": int(adv1["W0_t0_digit"]),
        "adv1_k3_a3_t0": int(adv1["W_rival_t0_digit"]),
        "adv1_k3_w0_tm1": int(adv1["W0_seam_neg1_to_0"][0]),
        "adv1_k3_a3_tm1": int(adv1["W_rival_seam_neg1_to_0"][0]),
        "adv1_k4_w0_tm1": int(adv1["level_m_plus_1_W0_seam"][0]),
        "adv1_k4_w0_t0": int(adv1["level_m_plus_1_W0_seam"][1]),
        "adv1_k4_a3_tm1": int(adv1["level_m_plus_1_W_rival_seam"][0]),
        "adv1_k4_a3_t0": int(adv1["level_m_plus_1_W_rival_seam"][1]),
        "adv2_unshifted_k0_w0_t0": int(neg17_m3["unshifted_t0_W0"][0]),
        "adv2_unshifted_k0_neg17_t0": int(neg17_m3["unshifted_t0_W_neg_1_7"][0]),
        "neg17_shift3": int(neg17_m3["shift_alpha_m"]),
        "w0_vs_neg17_shifted_m3_err": int(neg17_m3["shifted_in_horizon_mismatches"]),
        "neg17_shifted_k3_w0": int(neg17_m3["shifted_horizon_probe_level_m"]["W0_at_0"]),
        "neg17_shifted_k3_rival": int(neg17_m3["shifted_horizon_probe_level_m"]["W_neg_1_7_at_shift"]),
        "adapt_m3_step": int(ag["fixed_level_m3_adaptive"]["W0_at_0"]["stopped_at_step"]),
        "adapt_m3_off": int(ag["fixed_level_m3_adaptive"]["W0_at_0"]["final_offset"]),
        "adapt_m3_verdict": int(ag["fixed_level_m3_adaptive"]["W0_at_0"]["verdict"]),
        "adapt_m3_a3_identical": 1 if ag["fixed_level_m3_adaptive"]["W_alpha3_at_0_identical"] else 0,
        "adapt_m3_neg17_shifted_identical": 1 if ag["fixed_level_m3_adaptive"]["W_neg_1_7_at_shift73_identical"] else 0,
        "unb_fwd_steps": int(ag["unbounded_adaptive_forward_C1_to_C0"]["W0_result"]["stopping_steps"]),
        "unb_fwd_max_k": int(ag["unbounded_adaptive_forward_C1_to_C0"]["W0_result"]["max_level_queried"]),
        "unb_fwd_witness_M": int(ag["unbounded_adaptive_forward_C1_to_C0"]["witness_M"]),
        "unb_fwd_identical": 1 if ag["unbounded_adaptive_forward_C1_to_C0"]["W_alphaM_identical"] else 0,
        "unb_rev_steps": int(ag["unbounded_adaptive_reverse_C0_to_C1"]["W_neg_1_7_result"]["stopping_steps"]),
        "unb_rev_max_k": int(ag["unbounded_adaptive_reverse_C0_to_C1"]["W_neg_1_7_result"]["max_level_queried"]),
        "unb_rev_n_trunc": int(ag["unbounded_adaptive_reverse_C0_to_C1"]["integer_witness_n_M"]),
        "unb_rev_identical": 1 if ag["unbounded_adaptive_reverse_C0_to_C1"]["W_nM_in_C1_identical"] else 0,
        "adv4_semi_w0": -1,
        "adv4_semi_neg17": int(sd["W_neg_1_7_at_0"]["rejected_at_level"]),
        "adv4_semi_a3": int(sd["W_alpha3_at_0"]["rejected_at_level"]),
        "adv4_semi_c1_n1": int(sd["W_int1_in_C1_false_rejection"]["rejected_at_level"]),
        "adv4_semi_c1_n512": int(sd["W_int512_in_C1_false_rejection"]["rejected_at_level"]),
    }


def unique(entries):
    out = {}
    for k, v in entries:
        require(k not in out, f"duplicate key {k}")
        out[k] = v
    return out


def compare(raw, expected):
    actual = json.loads(raw, object_pairs_hook=unique)
    require(type(actual) is dict and actual.keys() == expected.keys(), "field set")
    for key, value in actual.items():
        require(type(value) is int and value == expected[key], f"value {key}")


if __name__ == "__main__":
    expected = expected_guest_metrics(run_all())
    require(len(expected) == 60, "inventory")
    raw = Path(__file__).with_name("Neon.json").read_bytes()
    compare(raw, expected)
    attacks = 0
    for key in expected:
        missing = expected.copy()
        del missing[key]
        for fake in [json.dumps(missing), json.dumps({**expected, key: expected[key]+1}),
                     json.dumps({**expected, key: float(expected[key])}),
                     "{" + json.dumps(key) + ":0," + json.dumps(expected)[1:]]:
            try:
                compare(fake, expected)
            except VerificationError:
                attacks += 1
            else:
                raise RuntimeError(f"missed mutation on {key}")
    compare(raw, expected)
    print("PASS", len(expected), "fields,", attacks, "mutations rejected, clean replay restored")
