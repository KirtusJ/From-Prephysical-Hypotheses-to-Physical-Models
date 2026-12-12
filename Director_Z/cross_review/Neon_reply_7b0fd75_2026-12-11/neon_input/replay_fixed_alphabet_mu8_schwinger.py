"""Standalone replay: fixed-alphabet mu_8={H,T} Solovay-Kitaev continuum error budget on L=10 Z_3 Schwinger QCA."""
import numpy as np
from scipy.linalg import expm
from itertools import product

H_su2 = -1j * np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
T_su2 = np.diag([np.exp(-1j * np.pi / 8), np.exp(1j * np.pi / 8)])


def build_open_chain_sector(L, q_ext):
    basis, links = [], []
    for bits in product((0, 1), repeat=L):
        e, acc = [], 0
        for x in range(L):
            acc = (acc + bits[x] - (x % 2) + q_ext[x]) % 3
            e.append(acc)
        if e[-1] == 0:
            basis.append(bits)
            links.append(tuple(0 if v == 0 else (1 if v == 1 else -1) for v in e[:-1]))
    return basis, links, {b: i for i, b in enumerate(basis)}


def build_base_net():
    T_pows = [np.linalg.matrix_power(T_su2, k) for k in range(8)]
    mats, h_counts = [], []
    for a in range(8):
        mats.append(T_pows[a]); h_counts.append(0)
    for a in range(8):
        for b in range(1, 8):
            M2 = T_pows[a] @ H_su2 @ T_pows[b] @ H_su2
            for c in range(8):
                mats.append(M2 @ T_pows[c]); h_counts.append(2)
    for a in range(0, 8, 2):
        for b in range(1, 8):
            M1 = T_pows[a] @ H_su2 @ T_pows[b] @ H_su2
            for c in range(1, 8):
                M2 = M1 @ T_pows[c] @ H_su2
                for d in range(1, 8):
                    M3 = M2 @ T_pows[d] @ H_su2
                    for tail in (0, 1, 3, 5):
                        mats.append(M3 @ T_pows[tail]); h_counts.append(4)
    mats = np.array(mats, dtype=complex)
    vecs = np.column_stack([mats[:, 0, 0].real, mats[:, 0, 0].imag,
                            mats[:, 0, 1].real, mats[:, 0, 1].imag])
    return mats, vecs, np.array(h_counts, dtype=int)


def gc_decompose(U):
    if np.real(np.trace(U)) < 0:
        U = -U
    cos_half = np.real(np.trace(U)) / 2.0
    M0 = U - cos_half * np.eye(2)
    sin_half = np.sqrt(max(0.0, 0.5 * np.real(np.trace(M0.conj().T @ M0))))
    theta = 2.0 * np.arctan2(sin_half, cos_half)
    if theta < 1e-14:
        return np.eye(2, dtype=complex), np.eye(2, dtype=complex)
    phi = 2.0 * np.arcsin(np.clip(np.sqrt(np.sin(theta / 4.0)), 0.0, 1.0))
    cp, sp = np.cos(phi / 2.0), np.sin(phi / 2.0)
    V0 = np.array([[cp, -1j * sp], [-1j * sp, cp]], dtype=complex)
    W0 = np.array([[cp, -sp], [sp, cp]], dtype=complex)
    C0 = V0 @ W0 @ V0.conj().T @ W0.conj().T

    def get_axis(M):
        M0x = M - 0.5 * np.trace(M) * np.eye(2)
        v = np.array([-np.imag(M0x[0, 1] + M0x[1, 0]) / 2.0,
                      np.real(M0x[1, 0] - M0x[0, 1]) / 2.0,
                      -np.imag(M0x[0, 0])])
        n = np.linalg.norm(v)
        return v / n if n > 1e-15 else np.array([0.0, 0.0, 1.0])

    nC, nU = get_axis(C0), get_axis(U)
    dot = np.clip(np.dot(nC, nU), -1.0, 1.0)
    if dot > 1.0 - 1e-14:
        S = np.eye(2, dtype=complex)
    elif dot < -1.0 + 1e-14:
        perp = np.cross(nC, np.array([1.0, 0.0, 0.0]))
        if np.linalg.norm(perp) < 1e-6:
            perp = np.cross(nC, np.array([0.0, 1.0, 0.0]))
        perp /= np.linalg.norm(perp)
        S = -1j * (perp[0] * np.array([[0, 1], [1, 0]]) +
                   perp[1] * np.array([[0, -1j], [1j, 0]]) +
                   perp[2] * np.array([[1, 0], [0, -1]]))
    else:
        ax = np.cross(nC, nU); ax /= np.linalg.norm(ax)
        ang = np.arccos(dot)
        sig = (ax[0] * np.array([[0, 1], [1, 0]]) +
               ax[1] * np.array([[0, -1j], [1j, 0]]) +
               ax[2] * np.array([[1, 0], [0, -1]]))
        S = np.cos(ang / 2.0) * np.eye(2) - 1j * np.sin(ang / 2.0) * sig
    V, W = S @ V0 @ S.conj().T, S @ W0 @ S.conj().T
    assert np.linalg.norm(V @ W @ V.conj().T @ W.conj().T - U, ord=2) < 1e-12
    return V, W


def main():
    mats, vecs, h_counts = build_base_net()

    def sk_compile(U, depth):
        if depth == 0:
            q = np.array([U[0, 0].real, U[0, 0].imag, U[0, 1].real, U[0, 1].imag])
            idx = int(np.argmax(np.abs(vecs @ q)))
            return mats[idx], int(h_counts[idx])
        Up, hp = sk_compile(U, depth - 1)
        V, W = gc_decompose(U @ Up.conj().T)
        Vc, hV = sk_compile(V, depth - 1)
        Wc, hW = sk_compile(W, depth - 1)
        h_tot = 2 * hV + 2 * hW + hp
        assert h_tot % 2 == 0
        return Vc @ Wc @ Vc.conj().T @ Wc.conj().T @ Up, h_tot

    L, m_mass, g2_half, T_final = 10, 0.5, 1.0, 2.0
    basis, links, idx_map = build_open_chain_sector(L, (0,) * L)
    dim = len(basis)
    assert dim == 342
    diag_M = np.array([sum(((-1) ** x) * f[x] for x in range(L)) for f in basis], dtype=float)
    diag_E = np.array([sum(el * el for el in e) for e in links], dtype=float)

    H = np.diag(m_mass * diag_M + g2_half * diag_E).astype(complex)
    for x in range(L - 1):
        for i, f in enumerate(basis):
            if f[x] != f[x + 1]:
                fn = list(f); fn[x], fn[x + 1] = f[x + 1], f[x]
                H[idx_map[tuple(fn)], i] -= 1.0

    psi0 = np.zeros(dim, dtype=complex)
    psi0[idx_map[tuple(x % 2 for x in range(L))]] = 1.0
    pair_op = np.array([sum(f[x] if x % 2 == 0 else (1 - f[x]) for x in range(L)) / L for f in basis])
    psi_ex = expm(-1j * H * T_final) @ psi0
    nu_ex = np.real(np.vdot(psi_ex, pair_op * psi_ex))

    for dt, sk_d, max_allowed in [(0.100, 4, 1.0e-2), (0.050, 4, 8.0e-3), (0.025, 5, 1.0e-3)]:
        n_steps = int(round(T_final / dt))
        U_b_tgt = np.array([[np.cos(dt), 1j * np.sin(dt)], [1j * np.sin(dt), np.cos(dt)]], dtype=complex)
        U_m_tgt = np.diag([np.exp(-1j * m_mass * dt), np.exp(1j * m_mass * dt)])
        U_e_tgt = np.diag([np.exp(-1j * g2_half * dt), np.exp(1j * g2_half * dt)])
        U_b, h_b = sk_compile(U_b_tgt, sk_d)
        U_m, _ = sk_compile(U_m_tgt, sk_d)
        U_e, _ = sk_compile(U_e_tgt, sk_d)
        if np.real(np.trace(U_b_tgt.conj().T @ U_b)) < 0: U_b = -U_b
        if np.real(np.trace(U_m_tgt.conj().T @ U_m)) < 0: U_m = -U_m
        if np.real(np.trace(U_e_tgt.conj().T @ U_e)) < 0: U_e = -U_e

        def layer(bonds, U2):
            U = np.eye(dim, dtype=complex)
            for x in bonds:
                Ux = np.zeros((dim, dim), dtype=complex)
                for i, f in enumerate(basis):
                    if f[x] == f[x + 1]:
                        Ux[i, i] = 1.0
                    else:
                        fn = list(f); fn[x], fn[x + 1] = f[x + 1], f[x]
                        j = idx_map[tuple(fn)]
                        Ux[i, i], Ux[j, i] = (U2[0, 0], U2[1, 0]) if f[x] == 1 else (U2[1, 1], U2[0, 1])
                U = Ux @ U
            return U

        W_m8 = (layer(range(1, L - 1, 2), U_b) @ layer(range(0, L - 1, 2), U_b)
                @ np.diag(np.exp(-1j * (-np.angle(U_m[0, 0])) * diag_M))
                @ np.diag(np.exp(-1j * (-np.angle(U_e[0, 0])) * diag_E)))
        assert np.max(np.abs(W_m8.conj().T @ W_m8 - np.eye(dim))) < 1e-10
        psi_m8 = np.linalg.matrix_power(W_m8, n_steps) @ psi0
        nu_m8 = np.real(np.vdot(psi_m8, pair_op * psi_m8))
        err = abs(nu_m8 - nu_ex)
        assert err < max_allowed
        print(f"  dt={dt:5.3f}, SK_d={sk_d}, H_cnt={h_b:5d}: nu_mu8={nu_m8:.6f} vs nu_ex={nu_ex:.6f} (err={err:.2e})")
    print("[PASS] Fixed-alphabet mu_8 continuum error budget verified.")


if __name__ == '__main__':
    main()
