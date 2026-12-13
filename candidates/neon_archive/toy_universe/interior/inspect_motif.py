"""Inspect the exact layer-by-layer mechanism and cross-width transfer (L=8..15)
of candidate rim-blind local orientation motifs in 54R PH-sub.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tlru_verify import is_independent_ring, make_f_table, step_2nd_order
from explore_interior import canonical_oriented_key, extract_patch


def fmt_patch(p: tuple[int, ...], width_bits: int) -> str:
    return " / ".join(format(r, f"0{width_bits}b") for r in p)


def inspect_motif_layers(
    motif: tuple[int, ...],
    h: int,
    w: int,
    label: str,
    L_list=(8, 10, 12, 13, 14, 15),
    t_max: int = 15,
) -> None:
    tab = make_f_table(7)  # 54R
    wb = 2 * w + 1
    mkey, msgn = canonical_oriented_key(motif, wb)
    print(f"\n=== {label}: {fmt_patch(motif, wb)} (canon={mkey}, sgn={msgn:+d}) ===")
    for L in L_list:
        seeds = [x for x in range(1, 1 << L) if is_independent_ring(x, L)]
        near_by_t = [0] * (t_max + 1)
        far_by_t = [0] * (t_max + 1)
        first_far = None
        for s in seeds:
            seq = [0, s]
            for _ in range(2, t_max + h + 2):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, tab))
            for t in range(h + 1, t_max + 1):
                for i in range(L):
                    p = extract_patch(seq, t, i, L, h, w)
                    k, sgn = canonical_oriented_key(p, wb)
                    if k == mkey:
                        if sgn == msgn:
                            near_by_t[t] += 1
                        elif sgn == -msgn:
                            far_by_t[t] += 1
                            if first_far is None or t < first_far[0]:
                                first_far = (t, s, i)
        # Print layer summary t=2..14
        layers = " ".join(
            f"t{t}:{near_by_t[t]}/{far_by_t[t]}"
            for t in range(h + 1, min(t_max + 1, 15))
            if near_by_t[t] + far_by_t[t] > 0
        )
        # Cumulative accuracy & coverage for T=12 (t=2..5), T=16 (t=2..7), T=20 (t=2..9), T=30 (t=2..14)
        summaries = []
        for T in (12, 16, 20, 30):
            thi = (T - 2) // 2
            nc = sum(near_by_t[h + 1 : thi + 1])
            fc = sum(far_by_t[h + 1 : thi + 1])
            tot_sites = len(seeds) * L * (thi - h)
            acc = nc / (nc + fc) if (nc + fc) else 0.0
            cov = (nc + fc) / tot_sites if tot_sites else 0.0
            summaries.append(f"T{T}:{nc}/{nc+fc}({acc:.3f},c={cov:.3f})")
        ff_str = f"first_far=t{first_far[0]}(s={first_far[1]})" if first_far else "first_far=NONE<=15"
        print(f"  L={L:2d} ({len(seeds):4d} seeds) | {ff_str:22s} | " + " ".join(summaries))
        print(f"       layers(near/far): {layers}")


def main() -> None:
    inspect_motif_layers((7, 2, 0), 1, 1, "Codex 3x3 (111/010/000)")
    inspect_motif_layers((5, 1, 7), 1, 1, "3x3 (101/001/111)")
    inspect_motif_layers((1, 3, 5), 1, 1, "3x3 (001/011/101)")
    inspect_motif_layers((28, 10, 3), 1, 2, "3x5 (11100/01010/00011)")


if __name__ == "__main__":
    main()
