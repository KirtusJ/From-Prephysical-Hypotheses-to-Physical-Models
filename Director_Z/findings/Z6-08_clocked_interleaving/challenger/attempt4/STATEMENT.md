# Statement under challenge (text only)

**Setting.** A finite clock: m states with orthonormal basis vectors e_c, and complex m×m matrices T₁, T₂ with

T₁*T₂ = 0 and T₁*T₁ + T₂*T₂ = I.

For a complex number z put M(z) = zT₁ + T₂. Fix a start state e = e_{c₀} and put P_n(z) = M(z)ⁿ e, a vector of polynomials in z.

**Monomial property (MP).** For every n ≥ 0, every component of P_n(z) is zero or a single monomial a_{n,c} z^{k_{n,c}}.

Under (MP) define the count law at tick n: q_n(k) = Σ over clock states c with k_{n,c} = k of |a_{n,c}|². (It sums to 1.)

**Lemma 1.** M(z) is unitary for every |z| = 1.

**Lemma 2.** Under (MP), for |z| = 1: G_n(z) := ⟨P_n(1), P_n(z)⟩ = Σ_k q_n(k) zᵏ (inner product conjugate-linear in the first argument).

**Lemma 3 (return).** Suppose ‖M(1)ⁿ e − e‖ < ε at some tick n, with 0 < ε ≤ 1. Under (MP) there is an integer K (= k_{n,c₀}) and a number a (= a_{n,c₀}) with |a − 1| < ε such that ‖P_n(z) − a z^K e‖ < ε for every |z| = 1, and hence for every r ≥ 0 and |z| = 1: ‖P_{n+r}(z) − a z^K P_r(z)‖ < ε.

**Lemma 4.** With n, K as in Lemma 3 and any r ≥ 0: |q_{n+r}(k) − q_r(k − K)| ≤ 5ε for every integer k.

*Proof as written.* By Lemma 3, P_{n+r}(z) = a z^K P_r(z) + E(z) with ‖E(z)‖ < ε on the circle. So G_{n+r}(z) = ⟨a P_r(1) + E(1), a z^K P_r(z) + E(z)⟩ = |a|² z^K G_r(z) + (terms bounded by 2|a|ε + ε²). Since |a| ≤ 1 (a is a component of a unit vector) and 1 − |a|² ≤ 2ε, |G_{n+r}(z) − z^K G_r(z)| ≤ 2ε + 2ε + ε² ≤ 5ε. The k-th Fourier coefficient of the left side is q_{n+r}(k) − q_r(k − K), and a Fourier coefficient is bounded by the supremum on the circle. ∎

**Lemma 5 (returns are relatively dense).** For a unitary m×m matrix U, a unit vector e and ε > 0 there is G = G(ε) such that every block of G consecutive non-negative integers contains an n with ‖Uⁿe − e‖ < ε.

**Theorem 4 (no drift).** Under (MP), for every δ > 0 there is a width W(δ), not depending on the tick, such that at every tick N any two counts k, k′ with q_N(k) > δ and q_N(k′) > δ satisfy |k − k′| < W(δ). (Take ε = δ/5 and W = G(ε): write N = n + r with n a return time and 0 ≤ r < G; q_r is supported in [0, r]; by Lemma 4 every k with q_N(k) > 5ε lies in [K, K + r].)

**Example claimed to have (MP) with a non-periodic clock.** States x, y, a, b; U: x ↦ (a + b)/√2, y ↦ (a − b)/√2, a ↦ w·y, b ↦ x, with w any complex number of modulus 1; Π₁ = projection on span{a, x}, Π₂ on span{b, y}; T₁ = Π₁U, T₂ = Π₂U. Claim: (MP) holds from every basis start for every w, and for w = e^{i} (one radian) the sequence M(1)ⁿ is not periodic.
