"""Exploratory scan of all 32 vacuum-preserving, spatially-symmetric,
time-reversal-symmetric binary second-order reversible cellular automata (2nd-order RCA).

Local bulk constraint at every interior vertex v with E_T-neighbors {u1, u2} and
E_S-neighbors {w1, w2}:
    sigma(u1) XOR sigma(u2) = F(sigma(v), sigma(w1) + sigma(w2))
with F(0, 0) = 0 (vacuum preservation).

Rule index r in 0..31 encodes the 5 remaining truth-table entries:
    bit 0: F(b=0, s=1)
    bit 1: F(b=0, s=2)
    bit 2: F(b=1, s=0)
    bit 3: F(b=1, s=1)
    bit 4: F(b=1, s=2)
where b = sigma(v) in {0,1} and s = sigma(w1) + sigma(w2) in {0,1,2}.
"""
from __future__ import annotations

import json
from collections import Counter


def make_f_table(rule_id: int) -> list[list[int]]:
    # table[b][s] for b in {0,1}, s in {0,1,2}
    return [
        [0, (rule_id >> 0) & 1, (rule_id >> 1) & 1],
        [(rule_id >> 2) & 1, (rule_id >> 3) & 1, (rule_id >> 4) & 1],
    ]


def wolfram_number(rule_id: int) -> int:
    """Convert symmetric 5-bit rule_id to standard elementary CA Wolfram rule number (0..255)."""
    t = make_f_table(rule_id)
    w = 0
    for code in range(8):
        l = (code >> 2) & 1
        c = (code >> 1) & 1
        r = code & 1
        if t[c][l + r]:
            w |= 1 << code
    return w


def step_slice(prev: int, curr: int, L: int, table: list[list[int]]) -> int:
    nxt = 0
    for i in range(L):
        l = (curr >> ((i - 1) % L)) & 1
        c = (curr >> i) & 1
        r = (curr >> ((i + 1) % L)) & 1
        p = (prev >> i) & 1
        val = p ^ table[c][l + r]
        if val:
            nxt |= 1 << i
    return nxt


def is_linear(rule_id: int) -> bool:
    """Check if F(b, l+r) is GF(2)-linear in (l, b, r) with F(0,0,0)=0."""
    t = make_f_table(rule_id)
    # Linear symmetric functions over GF(2) with F(0,0,0)=0 are:
    # a*b + c*(l+r) mod 2 for a,c in {0,1} -> only 4 linear rules!
    for a in (0, 1):
        for c in (0, 1):
            ok = True
            for b in (0, 1):
                for l in (0, 1):
                    for r in (0, 1):
                        if t[b][l + r] != ((a * b + c * (l + r)) & 1):
                            ok = False
                            break
            if ok:
                return True
    return False


def analyze_rule(rule_id: int, L: int = 8, T_max: int = 16) -> dict:
    table = make_f_table(rule_id)
    n_states = 1 << L
    # Evolve all 2^L trajectories starting from S_0 = 0, S_1 in 0..2^L-1
    janus_counts = {}
    janus_nonpal = {}
    max_hamming_janus = {}

    trajs = []
    for s1 in range(n_states):
        seq = [0, s1]
        for _ in range(2, T_max + 1):
            seq.append(step_slice(seq[-2], seq[-1], L, table))
        trajs.append(seq)

    for T in range(4, T_max + 1):
        # Cylinder has T slices: 0, 1, ..., T-1. Janus requires S_0 = 0 and S_{T-1} = 0.
        sols = [seq[:T] for seq in trajs if seq[T - 1] == 0]
        non_triv = [s for s in sols if s[1] != 0]
        non_pal = [s for s in non_triv if s != list(reversed(s))]
        janus_counts[T] = len(non_triv)
        janus_nonpal[T] = len(non_pal)
        if non_triv:
            # max interior Hamming weight among non-trivial Janus solutions
            max_hamming_janus[T] = max(bin(x).count("1") for s in non_triv for x in s[1:-1])
        else:
            max_hamming_janus[T] = 0

    # Check single-excitation spreading (from S_0=0, S_1=single bit at 0)
    single = trajs[1]
    spread_t4 = bin(single[4]).count("1")
    spread_t6 = bin(single[6]).count("1")
    # Check interaction: compare superposition of single(0) and single(2) vs actual pair
    pair_actual = trajs[(1 << 0) | (1 << 2)]
    pair_xor = [trajs[1 << 0][t] ^ trajs[1 << 2][t] for t in range(T_max + 1)]
    first_interact_t = next((t for t in range(T_max + 1) if pair_actual[t] != pair_xor[t]), -1)

    return {
        "rule_id": rule_id,
        "wolfram": wolfram_number(rule_id),
        "linear": is_linear(rule_id),
        "spread_t4": spread_t4,
        "spread_t6": spread_t6,
        "first_interact_t": first_interact_t,
        "janus_nontriv_counts": {k: v for k, v in janus_counts.items() if v > 0},
        "janus_nonpal_counts": {k: v for k, v in janus_nonpal.items() if v > 0},
    }


def main() -> None:
    results = [analyze_rule(r, L=8, T_max=14) for r in range(32)]
    print(f"{'ID':>2} {'W#':>3} {'Lin':>3} {'Sp4':>3} {'Sp6':>3} {'IntT':>4} | Non-palindromic Janus counts (T: count) at L=8")
    print("-" * 95)
    for res in results:
        np_str = ", ".join(f"T={t}:{c}" for t, c in sorted(res["janus_nonpal_counts"].items())[:6])
        nt_str = ", ".join(f"T={t}:{c}" for t, c in sorted(res["janus_nontriv_counts"].items())[:6])
        print(
            f"{res['rule_id']:2d} {res['wolfram']:3d} {'Y' if res['linear'] else 'N':>3} "
            f"{res['spread_t4']:3d} {res['spread_t6']:3d} {res['first_interact_t']:4d} | "
            f"nonpal=[{np_str}]  nontriv=[{nt_str}]"
        )


if __name__ == "__main__":
    main()
