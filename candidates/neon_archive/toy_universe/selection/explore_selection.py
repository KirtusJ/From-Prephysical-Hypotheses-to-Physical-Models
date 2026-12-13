"""Exploratory probe for toy_universe/selection/:
Tests whether sampling/measure choice in TLRU (54R) can be justified from
unlabeled primitives + symmetries + projective consistency, or is provably underdetermined.
"""
from __future__ import annotations

import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "interior"))
from tlru_verify import is_independent_ring, make_f_table, step_2nd_order, window3
from interior_verify import reader_M0

TAB54 = make_f_table(7)


def rot_ring(x: int, k: int, L: int) -> int:
    k %= L
    mask = (1 << L) - 1
    return ((x << k) | (x >> (L - k))) & mask


def rev_ring(x: int, L: int) -> int:
    out = 0
    for i in range(L):
        if (x >> i) & 1:
            out |= 1 << (L - 1 - i)
    return out


def canonical_cylinder(seq: tuple[int, ...], L: int, include_tau: bool = True) -> tuple[int, ...]:
    """Canonical representative of cylinder seq under D_L (and optionally time-reversal tau)."""
    candidates = []
    seqs = (seq, tuple(reversed(seq))) if include_tau else (seq,)
    for s in seqs:
        for flip in (False, True):
            s2 = tuple(rev_ring(x, L) for x in s) if flip else s
            for k in range(L):
                candidates.append(tuple(rot_ring(x, k, L) for x in s2))
    return min(candidates)


def weighted_entropy(weights: dict) -> float:
    tot = sum(weights.values())
    if tot <= 0:
        return 0.0
    h = 0.0
    for w in weights.values():
        if w > 0:
            p = float(w) / float(tot)
            h -= p * math.log2(p)
    return h


def weighted_U_from_trajs(trajs: list[tuple[int, ...]], weights: list[Fraction], L: int, t: int, dt: int) -> tuple[float, float]:
    """Return (U(E|R), Bayes_acc) under exact rational trajectory weights."""
    cnt = [[Fraction(0), Fraction(0)] for _ in range(8)]
    for seq, w in zip(trajs, weights):
        st = seq[t]
        se = seq[t + dt]
        for i in range(L):
            r = window3(st, i, L)
            e = (se >> i) & 1
            cnt[r][e] += w
    tot = sum(cnt[r][0] + cnt[r][1] for r in range(8))
    e0 = sum(cnt[r][0] for r in range(8))
    e1 = sum(cnt[r][1] for r in range(8))
    he = weighted_entropy({0: e0, 1: e1})
    hr = weighted_entropy({r: cnt[r][0] + cnt[r][1] for r in range(8)})
    hre = weighted_entropy({(r, e): cnt[r][e] for r in range(8) for e in (0, 1)})
    mi = max(0.0, hr + he - hre)
    u = mi / he if he > 1e-15 else 0.0
    bayes = float(sum(max(cnt[r][0], cnt[r][1]) for r in range(8))) / float(tot)
    return u, bayes


def test_sel1_bulk_projective() -> None:
    print("=== SEL-1: TLRU-bulk (54R, L=6) — mu_lab vs mu_iso & Projective Consistency ===")
    L = 6
    n = 64
    # Build all 4096 cylinders of length 7 (and their length-6 prefixes)
    cyl7 = []
    for s0 in range(n):
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, 7):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, TAB54))
            cyl7.append(tuple(seq))
    cyl6 = [s[:6] for s in cyl7]

    # Group by unlabeled isomorphism class under D_6 x Z_2
    cls6 = defaultdict(list)
    for idx, s in enumerate(cyl6):
        cls6[canonical_cylinder(s, L, include_tau=True)].append(idx)
    cls7 = defaultdict(list)
    for idx, s in enumerate(cyl7):
        cls7[canonical_cylinder(s, L, include_tau=True)].append(idx)

    print(f"  Labeled cylinders: 4096 | Unlabeled D6xZ2 classes: T=6 -> {len(cls6)}, T=7 -> {len(cls7)}")

    # Compute exact mu_iso weights on labeled indices for T=6 and T=7
    w6_iso = [Fraction(0)] * len(cyl6)
    for idxs in cls6.values():
        w = Fraction(1, len(cls6) * len(idxs))
        for idx in idxs:
            w6_iso[idx] = w

    w7_iso = [Fraction(0)] * len(cyl7)
    for idxs in cls7.values():
        w = Fraction(1, len(cls7) * len(idxs))
        for idx in idxs:
            w7_iso[idx] = w

    # Projective consistency check: marginal of mu_iso(T=7) on prefix (0..5) vs mu_iso(T=6)
    # Note: cyl7[idx][:6] == cyl6[idx] is a bijection on the 4096 indices!
    tv_proj = Fraction(1, 2) * sum(abs(w7_iso[i] - w6_iso[i]) for i in range(len(cyl6)))
    n_diff_weights = sum(1 for i in range(len(cyl6)) if w7_iso[i] != w6_iso[i])
    print(f"  Projective failure TV(marg_6(mu_iso_7), mu_iso_6) = {float(tv_proj):.6f} ({tv_proj}), differing histories = {n_diff_weights}/4096")

    # Check spatial mutual info on slice t=2 (disjoint 2-bit blocks (0,1) vs (3,4)) under mu_iso(T=6) vs mu_lab
    blk_iso = defaultdict(Fraction)
    bx_iso = defaultdict(Fraction)
    by_iso = defaultdict(Fraction)
    for idx, s in enumerate(cyl6):
        w = w6_iso[idx]
        x = (((s[2] >> 0) & 1) << 1) | ((s[2] >> 1) & 1)
        y = (((s[2] >> 3) & 1) << 1) | ((s[2] >> 4) & 1)
        blk_iso[(x, y)] += w
        bx_iso[x] += w
        by_iso[y] += w
    mi_iso = weighted_entropy(bx_iso) + weighted_entropy(by_iso) - weighted_entropy(blk_iso)
    print(f"  Spatial MI_blk2 at t=2 on TLRU-bulk: mu_lab = 0.000000 | mu_iso(T=6) = {mi_iso:.6f}")

    # Count distinct D_6 x Z_2-invariant dynamical orbit families in the 268 Phi-orbits of L=6!
    N = 4096
    phi = [0] * N
    for s0 in range(n):
        for s1 in range(n):
            phi[(s0 << L) | s1] = (s1 << L) | step_2nd_order(s0, s1, L, TAB54)
    vis = [False] * N
    orbits = []
    for st in range(N):
        if not vis[st]:
            orb = []
            cur = st
            while not vis[cur]:
                vis[cur] = True
                orb.append(cur)
                cur = phi[cur]
            orbits.append(frozenset(orb))
    # Merge orbits equivalent under D_6 and tau(s0,s1)=(s1,s0)
    orb_reps = set()
    for orb in orbits:
        imgs = []
        for st in orb:
            a, b = st >> L, st & 63
            for aa, bb in ((a, b), (b, a)):
                for flip in (False, True):
                    a1 = rev_ring(aa, L) if flip else aa
                    b1 = rev_ring(bb, L) if flip else bb
                    for k in range(L):
                        imgs.append((rot_ring(a1, k, L) << L) | rot_ring(b1, k, L))
        orb_reps.add(min(imgs))
    print(f"  Dynamical Phi-orbits = {len(orbits)} | Distinct D6xZ2-invariant projective orbit families = {len(orb_reps)} (simplex dim = {len(orb_reps)-1})")


def test_sel2_janus_S_underdetermination() -> None:
    print("\n=== SEL-2: Janus-S (54R, L=8, T=10) — mu_lab vs mu_iso vs Adversarial Sign-Reversal ===")
    L, T = 8, 10
    n = 256
    indep = {x for x in range(n) if is_independent_ring(x, L)}
    janus = []
    for s0 in sorted(indep):
        for s1 in range(n):
            seq = [s0, s1]
            for _ in range(2, T):
                seq.append(step_2nd_order(seq[-2], seq[-1], L, TAB54))
            if seq[T - 1] in indep:
                janus.append(tuple(seq))

    cls = defaultdict(list)
    for idx, s in enumerate(janus):
        cls[canonical_cylinder(s, L, include_tau=True)].append(idx)
    print(f"  Janus-S labeled = {len(janus)} | Unlabeled D8xZ2 classes = {len(cls)} (simplex dim = {len(cls)-1})")

    w_lab = [Fraction(1, len(janus))] * len(janus)
    w_iso = [Fraction(0)] * len(janus)
    for idxs in cls.values():
        w = Fraction(1, len(cls) * len(idxs))
        for idx in idxs:
            w_iso[idx] = w

    up_l, bp_l = weighted_U_from_trajs(janus, w_lab, L, 3, -2)
    uf_l, bf_l = weighted_U_from_trajs(janus, w_lab, L, 3, +2)
    up_i, bp_i = weighted_U_from_trajs(janus, w_iso, L, 3, -2)
    uf_i, bf_i = weighted_U_from_trajs(janus, w_iso, L, 3, +2)
    print(f"  mu_lab: U_past={up_l:.6f}, U_fut={uf_l:.6f}, U_asym={up_l-uf_l:+.6f} | Bayes={bp_l:.5f}/{bf_l:.5f}")
    print(f"  mu_iso: U_past={up_i:.6f}, U_fut={uf_i:.6f}, U_asym={up_i-uf_i:+.6f} | Bayes={bp_i:.5f}/{bf_i:.5f}")

    # Search for a single D8xZ2 symmetry class whose own U_asym is strongly NEGATIVE (U_fut > U_past)!
    # Then mixing (1 - eps) on that class + eps uniformly across all classes yields a STRICTLY POSITIVE,
    # strictly D8xZ2-invariant measure mu_adv in M_sym with U_asym < 0!
    best_neg = (0.0, None, None)
    neg_class_count = 0
    for rep, idxs in cls.items():
        sub = [janus[i] for i in idxs]
        ws = [Fraction(1, len(idxs))] * len(idxs)
        up, bp = weighted_U_from_trajs(sub, ws, L, 3, -2)
        uf, bf = weighted_U_from_trajs(sub, ws, L, 3, +2)
        asym = up - uf
        if asym < -1e-6:
            neg_class_count += 1
            if asym < best_neg[0]:
                best_neg = (asym, rep, (up, uf, bp, bf, len(idxs)))
    print(f"  Classes with strictly negative U_asym: {neg_class_count}/{len(cls)}")
    if best_neg[1] is not None:
        asym, rep, info = best_neg
        print(f"  Strongest negative class: size={info[4]}, U_past={info[0]:.4f}, U_fut={info[1]:.4f}, U_asym={asym:+.4f}, Bayes={info[2]:.4f}/{info[3]:.4f}")
        # Build strictly positive mu_adv: weight 99/100 on best_neg class + 1/100 uniform mu_lab across all 3965!
        target_set = set(cls[rep])
        w_adv = [
            Fraction(1, 100 * len(janus)) + (Fraction(99, 100 * len(target_set)) if i in target_set else Fraction(0))
            for i in range(len(janus))
        ]
        up_a, bp_a = weighted_U_from_trajs(janus, w_adv, L, 3, -2)
        uf_a, bf_a = weighted_U_from_trajs(janus, w_adv, L, 3, +2)
        print(f"  mu_adv (strictly positive, D8xZ2-inv): U_past={up_a:.6f}, U_fut={uf_a:.6f}, U_asym={up_a-uf_a:+.6f} | Bayes={bp_a:.5f}/{bf_a:.5f}")


def test_sel3_support_invariance_vs_sensitivity() -> None:
    print("\n=== SEL-3: Measure-Free Support Invariance vs. Measure Sensitivity on 54R PH-sub (L=8) ===")
    L = 8
    seeds = [x for x in range(1, 256) if is_independent_ring(x, L)]
    trajs = []
    for s in seeds:
        seq = [0, s]
        for _ in range(2, 16):
            seq.append(step_2nd_order(seq[-2], seq[-1], L, TAB54))
        trajs.append(tuple(seq))

    cls = defaultdict(list)
    for idx, s in enumerate(trajs):
        cls[canonical_cylinder(s, L, include_tau=False)].append(idx)
    print(f"  PH-sub L=8: labeled={len(trajs)} | D_8 unlabeled classes={len(cls)}")

    w_lab = [Fraction(1, len(trajs))] * len(trajs)
    w_iso = [Fraction(0)] * len(trajs)
    for idxs in cls.values():
        w = Fraction(1, len(cls) * len(idxs))
        for idx in idxs:
            w_iso[idx] = w

    for T, thi in ((20, 9), (30, 14)):
        # Compute per-class (near, far) for M_0
        for mname, ws in (("mu_lab", w_lab), ("mu_iso", w_iso)):
            near = Fraction(0)
            far = Fraction(0)
            for seq, w in zip(trajs, ws):
                for t in range(2, thi + 1):
                    for i in range(L):
                        v = reader_M0(window3(seq[t - 1], i, L), window3(seq[t], i, L), window3(seq[t + 1], i, L))
                        if v == 1:
                            near += w
                        elif v == -1:
                            far += w
            acc = float(near) / float(near + far) if (near + far) > 0 else 0.0
            print(f"  T={T} {mname}: acc={acc:.6f} (near={near}, far={far})")


def main() -> None:
    test_sel1_bulk_projective()
    test_sel2_janus_S_underdetermination()
    test_sel3_support_invariance_vs_sensitivity()


if __name__ == "__main__":
    main()
