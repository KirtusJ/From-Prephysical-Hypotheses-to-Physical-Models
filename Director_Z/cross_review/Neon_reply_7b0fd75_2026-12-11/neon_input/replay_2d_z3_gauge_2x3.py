"""Standalone replay: 2+1D Z_3 pure-gauge QCA on 2x2 (full 6561D Gauss audit) and 2x3 (243D) tori."""
import numpy as np
from scipy.linalg import expm
from itertools import product
from collections import deque


def make_torus(Lx, Ly):
    def h_link(x, y): return (y % Ly) * Lx + (x % Lx)
    def v_link(x, y): return Lx * Ly + (y % Ly) * Lx + (x % Lx)
    plaqs = [(h_link(x, y), v_link(x + 1, y), h_link(x, y + 1), v_link(x, y))
             for y in range(Ly) for x in range(Lx)]

    def gauss(e):
        return tuple((e[h_link(x, y)] + e[v_link(x, y)]
                      - e[h_link(x - 1, y)] - e[v_link(x, y - 1)]) % 3
                     for y in range(Ly) for x in range(Lx))

    def wind(e):
        return (sum(e[h_link(0, y)] for y in range(Ly)) % 3,
                sum(e[v_link(x, 0)] for x in range(Lx)) % 3)

    def shift_p(e, p, sgn=+1, bad=False):
        l1, l2, l3, l4 = plaqs[p]
        en = list(e)
        en[l1] = (en[l1] + sgn) % 3
        en[l2] = (en[l2] + sgn) % 3
        en[l3] = (en[l3] - sgn) % 3
        en[l4] = (en[l4] + (sgn if bad else -sgn)) % 3
        return tuple(en)

    return h_link, v_link, plaqs, gauss, wind, shift_p


def audit_2x2_full():
    _, _, _, gauss, wind, shift_p = make_torus(2, 2)
    states = list(product((0, 1, 2), repeat=8))
    assert len(states) == 6561
    phys = [e for e in states if gauss(e) == (0, 0, 0, 0)]
    assert len(phys) == 243
    g_bad = sum(1 for e in states if gauss(shift_p(e, 0, +1, bad=True)) != gauss(e))
    g_ok = sum(1 for e in states for p in range(4) if gauss(shift_p(e, p, +1)) != gauss(e))
    w_ok = sum(1 for e in phys for p in range(4) if wind(shift_p(e, p, +1)) != wind(e))
    assert g_ok == 0 and w_ok == 0 and g_bad == 6561
    print("[PASS] 2x2 torus 6,561D audit: 0/26,244 Gauss violations, 0/972 winding violations, 6,561/6,561 adverse.")


def audit_2x3_physics():
    h_link, v_link, plaqs, gauss, wind, shift_p = make_torus(3, 2)

    def build_sec(seed):
        seen = {seed: 0}; sts = [seed]; q = deque([seed])
        while q:
            e = q.popleft()
            for p in range(6):
                for sgn in (+1, -1):
                    en = shift_p(e, p, sgn)
                    if en not in seen:
                        assert gauss(en) == (0,) * 6 and wind(en) == wind(seed)
                        seen[en] = len(sts); sts.append(en); q.append(en)
        assert len(sts) == 243
        HE = np.diag([sum(0 if v == 0 else 1 for v in e) for e in sts]).astype(complex)
        Bops = []
        for p in range(6):
            Bp = np.zeros((243, 243), dtype=complex)
            for i, e in enumerate(sts):
                Bp[seen[shift_p(e, p, +1)], i] += 1.0
                Bp[seen[shift_p(e, p, -1)], i] += 1.0
            Bops.append(Bp)
        W12 = np.zeros((243, 243), dtype=complex)
        for i, e in enumerate(sts):
            W12[seen[shift_p(shift_p(e, 0, +1), 1, +1)], i] += 1.0
            W12[seen[shift_p(shift_p(e, 0, -1), 1, -1)], i] += 1.0
        return sts, seen, HE, sum(Bops), Bops, W12

    e00 = (0,) * 12
    e10 = [0] * 12
    for x in range(3): e10[h_link(x, 0)] = 1
    e01 = [0] * 12
    for y in range(2): e01[v_link(0, y)] = 1

    st00, idx00, HE00, HB00, Bops00, W12 = build_sec(e00)
    _, _, HE10, HB10, _, _ = build_sec(tuple(e10))
    _, _, HE01, HB01, _, _ = build_sec(tuple(e01))

    # Check confined g^2=4.5 area-law ratio & Polyakov scaling, plus deconfined g^2=0.4
    for g2, exp_w_ratio_min, exp_w_ratio_max in [(0.4, 1.60, 1.70), (4.5, 1.93, 1.97)]:
        ev00, v00 = np.linalg.eigh((g2 / 2.0) * HE00 - (1.0 / g2) * HB00)
        ev10 = np.linalg.eigvalsh((g2 / 2.0) * HE10 - (1.0 / g2) * HB10)
        ev01 = np.linalg.eigvalsh((g2 / 2.0) * HE01 - (1.0 / g2) * HB01)
        gs = v00[:, 0]
        w11 = np.real(np.vdot(gs, Bops00[0] @ gs)) / 2.0
        w12 = np.real(np.vdot(gs, W12 @ gs)) / 2.0
        ratio = np.log(w12) / np.log(w11)
        assert exp_w_ratio_min < ratio < exp_w_ratio_max
        print(f"  2x3 g^2={g2:3.1f}: D_fy={ev01[0]-ev00[0]:.5f}, D_fx={ev10[0]-ev00[0]:.5f}, ln(W12)/ln(W11)={ratio:.4f}")

    # Pure mu_3 Clifford period T=18 vs non-Clifford mu_6 scrambling
    W3 = expm(1j * (2 * np.pi / 9) * HB00) @ expm(-1j * (2 * np.pi / 3) * HE00)
    W6 = expm(1j * (np.pi / 3) * HB00) @ expm(-1j * (2 * np.pi / 3) * HE00)
    assert np.max(np.abs(np.linalg.matrix_power(W3, 18) - np.eye(243))) < 1e-12
    n_u3 = len(np.unique(np.round(np.angle(np.linalg.eigvals(W3)), 6)))
    n_u6 = len(np.unique(np.round(np.angle(np.linalg.eigvals(W6)), 6)))
    assert n_u3 == 13 and n_u6 == 91
    psi0 = np.zeros(243, dtype=complex); psi0[idx00[shift_p(e00, 0, +1)]] = 1.0
    p6 = psi0.copy()
    max_le6 = 0.0
    for _ in range(24):
        p6 = W6 @ p6
        max_le6 = max(max_le6, abs(np.vdot(psi0, p6)) ** 2)
    assert max_le6 < 0.085
    print(f"[PASS] 2x3 mu_3 Clifford period T=18 (distinct={n_u3}) vs mu_6 scrambling (distinct={n_u6}, max_LE={max_le6:.4f}).")


if __name__ == '__main__':
    audit_2x2_full()
    audit_2x3_physics()
