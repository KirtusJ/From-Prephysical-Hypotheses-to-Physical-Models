# Statement under challenge (text only)

**Setting.** Two finite or countable vertex sets V₁, V₂ with complex matrices A₁, A₂ ("factors"), A_i* A_i = d_i I, d_i > 0. A finite clock: m states, complex m×m matrices T₁, T₂. Joint step on V₁ × V₂ × clock:

A = A₁ ⊗ I ⊗ T₁ + I ⊗ A₂ ⊗ T₂.

Start: ψ¹ ⊗ ψ² ⊗ e_{c₀} with ψ¹, ψ² sharp (one vertex each) and c₀ a clock state. Mark each advance of factor 1 by a symbol z: the clock vector after n ticks is (zT₁ + T₂)ⁿ e_{c₀}; a_n(c, k) is the coefficient of zᵏ in its component at clock state c. The joint amplitude at clock state c after n ticks is Σ_k a_n(c, k) · A₁ᵏψ¹ ⊗ A₂ⁿ⁻ᵏψ². The weight table at c is W_c(x₁, x₂) = |that amplitude at (x₁, x₂)|². "Independent given the clock state at tick n" means every W_c is zero or of rank one (W_c(x₁,x₂) = f(x₁) g(x₂)).

**Hypothesis (G), growing support, up to tick n.** For each factor i and each k ≤ n, A_iᵏψⁱ is non-zero at some vertex outside the supports of all A_iʲψⁱ with j < k.

**Theorem 3.** Let both factors satisfy (G) up to tick n. Then W_c at tick n is zero or of rank one if and only if at most one k has a_n(c, k) ≠ 0.

**Proof as written.** If one k is present the amplitude is a number times a product vector. Conversely let k₋ < k₊ be the least and greatest k present. By (G) there is a vertex x₁* in the support of A₁^{k₊}ψ¹ outside the supports of A₁ʲψ¹ for j < k₊, and a vertex x₂* in the support of A₂^{n−k₋}ψ² outside the supports of A₂^{n−j}ψ² for j > k₋. In the row x₁* only the term k₊ survives, so W(x₁*, x₂) = |a(c, k₊)|² |A₁^{k₊}ψ¹(x₁*)|² |A₂^{n−k₊}ψ²(x₂)|², which is not zero for some x₂. In the column x₂* only the term k₋ survives and W(x₁, x₂*) is not zero for some x₁. At (x₁*, x₂*) both terms vanish and W = 0. A product table f(x₁)g(x₂) with f(x₁*) ≠ 0 and g(x₂*) ≠ 0 is not zero there. ∎

**Corollary 5.** Under (G), a clock with m states that keeps the factors independent given the clock state holds at most m different counts k at any tick.

**Claim C (a clock).** Clock states x, y, a, b. U: x ↦ (a + b)/√2, y ↦ (a − b)/√2, a ↦ y, b ↦ x. Π₁ = projection on span{a, x}, Π₂ on span{b, y}. T₁ = Π₁U, T₂ = Π₂U. Then:
 (i) T₁*T₂ = 0 and T₁*T₁ + T₂*T₂ = I, so for d₁ = d₂ = d the joint step has A*A = d·I;
 (ii) from every clock start, every component of (zT₁ + T₂)ⁿe is zero or a monomial in z, for every n ≥ 0;
 (iii) from start x there are two counts with weight 1/2 each at ticks n ≡ 1, 5 (mod 8) and one count at the other ticks;
 (iv) hence, for ANY two factors (no hypothesis), the factors are independent given the clock state at every tick.

**Claim D.** The Hadamard walk on the integers (two rails, coin H = [[1,1],[1,−1]]/√2 then shift: rail 0 moves +1, rail 1 moves −1) from a sharp start at site 0, rail 0 satisfies (G) for every k.
