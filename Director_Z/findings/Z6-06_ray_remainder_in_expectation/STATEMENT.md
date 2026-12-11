# Statement for review (Z6-06, 11 December 2026)

**Setting.** U(k) is a 2x2 unitary matrix, twice continuously differentiable and 2pi-periodic in k, with eigenvalues
lambda_a(k) = e^{-i omega_a(k)}, a = +/-, gap g = min_k |lambda_+ - lambda_-| > 0, spectral projections P_a(k), labels
2pi-periodic, and v_a = omega_a'. On l^2(Z) (x) C^2, with psi^(k) = sum_x e^{-ikx} psi(x), U acts by multiplication by
U(k), X is the position, M is multiplication by e^{-i Phi x}, and the step is W = U M (Phi > 0). Then
(W f)^(k) = U(k) f^(k + Phi) and X = i d/dk. Example: the step U(k) = 2^{-1/2} [[e^{-ik}, e^{-ik}], [e^{ik}, -e^{ik}]],
omega_+ = arcsin(sin k / sqrt 2), v_+ = cos k / sqrt(1 + cos^2 k), g = sqrt 2.

Write V = U^* i U', k_s = k - s Phi, Pi_s = U(k_s) ... U(k_1), Pi_0 = 1,
G_t(k) = sum_{s=1}^t Pi_{s-1}^* V(k_s) Pi_{s-1}, S^a_t(k) = sum_{s=1}^t v_a(k_s).
Known (proved elsewhere, may be used): W^{-t} X W^t - X is multiplication by G_t(k), and
G_t = S^+_t P_+ + S^-_t P_- + R_t with sup_k ||R_t(k)|| <= C(T) for t Phi <= T, a constant that does not shrink as
Phi -> 0 in general.

**Exact facts (each with a one-line proof; check them).**
 (i) v_a = tr(P_a V).
 (ii) rho^+_t + rho^-_t = 0, where rho^a_t(k) = tr(P_a(k) G_t(k)) - S^a_t(k).
 (iii) with w_t(k) = Pi_t(k) u_a(k), u_a a unit eigenvector, A(k) = <u_a | i d/dk u_a>:
       <u_a | G_t u_a> = <w_t | i d/dk w_t> - A(k).

**Conjecture (the claim under review).** For every such U and T > 0 there is C(T, U) with
    sup_k |rho^a_t(k)| <= C(T, U) Phi   for all integers t >= 1 with t Phi <= T, a = +/-.
Consequence if true: for psi^ = phi(k) u_a(k), <X_t> - <X_0> - int |phi|^2 S^a_t dk/2pi = O(Phi) uniformly in
t Phi <= T.

**Evidence offered (numerical only).** 11 gapped symbols (the example; six of the form diag(e^{-ik}, e^{ik}) C with
Haar C; four of the form S(k) C1 S(k) C2), gap >= 0.3, 64 values of k, Phi = 2pi/256 ... 2pi/2048, T = 2: the
supremum halves when Phi halves (ratios 0.475 to 0.524), while sup ||R_t|| stays near 2.08 for the example.
