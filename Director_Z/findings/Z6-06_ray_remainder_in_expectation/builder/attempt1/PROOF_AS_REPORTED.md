# Z6-06 builder, attempt 1: the proof as reported (copied by the director from the builder's final report)

The builder (sub-agent pcp-builder, same model family as the director; not independent review) could not write this
file itself (environment refusal); the director copied the proof from its report, 11 December 2026, without change of
content.

**Theorem (as reported).** U: R -> U(2), 2pi-periodic, C^1 with Lipschitz U' (C^2 suffices), gap g > 0 (continuous
eigenvalue branches along each path; periodic labels not needed). With K1 = sup||P_a'|| (<= sup||U'||/g),
K2 = Lip(P_a') + K1^2, vm = max_a sup|v_a|, Dv = sup|v_+ - v_-|,
L_c = (vm K1 + K1^2 + K2)/g + 2 vm K1/g^2, C1 = K2/2 + 3K1^2/g + L_c, Gamma = K1/g + C1 T, B = 2K1/g + C1 T,
L_f = Dv K1 + 2(K1^2 + K2), L_m = Dv + 4K1, L_H = 2L_f/g + 8K1 L_m/g^2,
Cb(T) = T B^2 Dv + 2[8K1 Gamma/g + T L_H Gamma + 4T K1 (C1 + K1 Gamma)/g + 4K1 Gamma]:
for a = +/-, every k, every integer t >= 1 with t Phi <= T,
|rho^a_t(k)| <= Cb(T) Phi if Phi <= Phi0 = g/(4K1), and <= 2T sup||U'|| Phi/Phi0^2 otherwise.

**Proof (as reported).** Fix k, a, b the other label, k_s = k - s Phi.
0. Parallel-transport gauge u_x' = P_x' u_x from orthonormal eigenvectors at k; they stay eigenvectors
   (y = (1-P_x)u_x solves y' = -P_x P_x' y, y(k)=0) and orthonormal; ||u_x'|| <= K1, Lip K2; M_xy = <u_x|u_y'>,
   |M_ba| <= K1, |lambda_x'| = |v_x|, |(conj(lambda_a) lambda_b)'| <= Dv; K1 <= sup||U'||/g via
   P_b P_a' P_a = P_b U' P_a/(lambda_a - lambda_b).
1. rho^a_t = sum_s [<w_{s-1}|V(k_s) w_{s-1}> - v_a(k_s)], w_s = Pi_s u_a(k).
2. alpha_s = <u_a(k_s)|w_s>, beta_s = <u_b(k_s)|w_s>; using <u_x(k_s)|w_{s-1}> = conj(lambda_x(k_s)) <u_x(k_s)|w_s>:
   rho = sum_s [ |beta_s|^2 (v_b - v_a)(k_s) + 2 Re f(k_s) alpha_s conj(beta_s) ], f = conj(lambda_a) lambda_b V_ba.  (E1)
3. V_ba = i(conj(lambda_b) lambda_a - 1) M_ba, so f = i(1 - conj(lambda_a) lambda_b) M_ba, |f| <= 2K1, Lip f <= L_f.
4. (alpha_s, beta_s) = diag(lambda_a, lambda_b)(k_s) O_s (alpha_{s-1}, beta_{s-1}), O_s[x,y] = <u_x(k_s)|u_y(k_s+Phi)>
   unitary; |O_xx - 1| <= K1 Phi, |O_xy| <= K1 Phi (x != y), |O_ba - Phi M_ba| <= K2 Phi^2/2.
5. c = lambda_b M_ba/(lambda_a - lambda_b) (|c| <= K1/g, Lip c <= L_c); gamma_s = beta_s - Phi c(k_s) alpha_s satisfies
   gamma_s = lambda_b O_bb gamma_{s-1} + e_s with |e_s| <= C1 Phi^2 (the O(Phi) term vanishes by the choice of c);
   hence |gamma_s| <= Phi Gamma, |beta_s| <= Phi B.
6. f conj(c) = -i|M_ba|^2 is purely imaginary, so 2Re f alpha conj(beta) = 2Re f alpha conj(gamma) exactly
   (Lean: z606_cancel, z606_cancel_re).
7. zeta_s = alpha_s conj(gamma_s), |zeta_s| <= Phi Gamma; zeta_s = m_s zeta_{s-1} + eps_s with
   m_s = lambda_a conj(lambda_b) O_aa conj(O_bb), |eps_s| <= Phi^2 (C1 + K1 Gamma); |1 - m_s| >= g - 2K1 Phi >= g/2 for
   Phi <= g/(4K1); Lip m <= L_m.
8. H_s = f(k_{s-1})/(m_s - 1), |H_s| <= 4K1/g, |H_{s+1} - H_s| <= L_H Phi; f_{s-1} zeta_{s-1} = H_s(zeta_s - zeta_{s-1})
   - H_s eps_s; Abel summation with boundary terms gives
   |sum f_s zeta_s| <= Phi [8K1 Gamma/g + T L_H Gamma + 4T K1 (C1 + K1 Gamma)/g + 4K1 Gamma].
9. Diagonal part <= t Phi^2 B^2 Dv <= T B^2 Dv Phi. With (E1), 6 and 8: Cb(T) Phi.
10. Phi > Phi0: |rho| <= 2t sup||U'|| <= 2T sup||U'|| Phi/Phi0^2.
