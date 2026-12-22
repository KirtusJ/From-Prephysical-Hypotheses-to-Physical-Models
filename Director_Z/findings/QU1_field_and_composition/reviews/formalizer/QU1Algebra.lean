import Mathlib

/-! QU1 note, pure-algebra steps of Propositions 2(b), 3, 4, 5.
Lean 4.12.0, Mathlib v4.12.0. -/

open Matrix BigOperators

/-- Control (known answer). -/
theorem qu1_control : (2:ℕ) * (2 + 1) / 2 = 3 := by decide

/-! ### L1 (Prop 3, real x real) -/

/-- General identity, any commutative ring, no hypothesis. -/
theorem L1_identity {R : Type*} [CommRing R] (a b : R) :
    2 * (a * b) * (a * b + 1) - a * (a + 1) * b * (b + 1)
      = a * b * ((a - 1) * (b - 1)) := by ring

/-- General form over ℤ, all a b (no hypothesis). -/
theorem L1_general (a b : ℤ) :
    2 * (a * b) * (a * b + 1) = a * (a + 1) * b * (b + 1)
      ↔ a * b * ((a - 1) * (b - 1)) = 0 := by
  rw [← sub_eq_zero, L1_identity]

/-- Form used in Prop 3 over ℤ, for a, b ≠ 0. -/
theorem L1_int (a b : ℤ) (ha : a ≠ 0) (hb : b ≠ 0) :
    2 * (a * b) * (a * b + 1) = a * (a + 1) * b * (b + 1)
      ↔ (a - 1) * (b - 1) = 0 := by
  rw [L1_general, mul_eq_zero (a := a * b), or_iff_right (mul_ne_zero ha hb)]

/-- Form used in Prop 3 over ℕ (truncated subtraction), a, b ≥ 1. -/
theorem L1_nat (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    2 * (a * b) * (a * b + 1) = a * (a + 1) * b * (b + 1)
      ↔ (a - 1) * (b - 1) = 0 := by
  have h := L1_int (a : ℤ) b (by omega) (by omega)
  have e1 : ((a - 1 : ℕ) : ℤ) = (a : ℤ) - 1 := by omega
  have e2 : ((b - 1 : ℕ) : ℤ) = (b : ℤ) - 1 := by omega
  rw [← e1, ← e2] at h
  exact_mod_cast h

/-! ### L2 (Prop 3, real x complex) -/

theorem L2_identity {R : Type*} [CommRing R] (a b : R) :
    2 * (a * b) ^ 2 - a * (a + 1) * b ^ 2 = a * b ^ 2 * (a - 1) := by ring

/-- General form over ℤ, all a b. -/
theorem L2_general (a b : ℤ) :
    2 * (a * b) ^ 2 = a * (a + 1) * b ^ 2 ↔ a * b ^ 2 * (a - 1) = 0 := by
  rw [← sub_eq_zero, L2_identity]

theorem L2_int (a b : ℤ) (ha : a ≠ 0) (hb : b ≠ 0) :
    2 * (a * b) ^ 2 = a * (a + 1) * b ^ 2 ↔ a = 1 := by
  rw [L2_general, mul_eq_zero, or_iff_right (mul_ne_zero ha (pow_ne_zero 2 hb)),
    sub_eq_zero]

theorem L2_nat (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    2 * (a * b) ^ 2 = a * (a + 1) * b ^ 2 ↔ a = 1 := by
  have h := L2_int (a : ℤ) b (by omega) (by omega)
  rw [show ((a : ℤ) = 1 ↔ a = 1) by omega] at h
  rw [← h]; exact_mod_cast Iff.rfl

/-! ### L3 (Prop 2(b)): sum of a product character factorizes -/

theorem L3_general {G H R : Type*} [Fintype G] [Fintype H] [CommSemiring R]
    (χ₁ : G → R) (χ₂ : H → R) :
    ∑ p : G × H, χ₁ p.1 * χ₂ p.2 = (∑ g, χ₁ g) * (∑ h, χ₂ h) := by
  rw [Fintype.sum_prod_type, Finset.sum_mul_sum]

/-- Indicator form: the Frobenius–Schur average of a product character is the
product of averages (χ((g,h)²) = χ₁(g²) χ₂(h²)). -/
theorem L3_indicator {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (χ₁ : G → ℂ) (χ₂ : H → ℂ) :
    (Fintype.card (G × H) : ℂ)⁻¹ * ∑ p : G × H, χ₁ (p ^ 2).1 * χ₂ (p ^ 2).2
      = ((Fintype.card G : ℂ)⁻¹ * ∑ g, χ₁ (g ^ 2))
        * ((Fintype.card H : ℂ)⁻¹ * ∑ h, χ₂ (h ^ 2)) := by
  simp only [Prod.pow_fst, Prod.pow_snd]
  rw [L3_general (fun g => χ₁ (g ^ 2)) (fun h => χ₂ (h ^ 2)), Fintype.card_prod]
  push_cast
  rw [mul_inv]; ring

/-! ### L4 (Prop 5) -/

/-- J = [[0,-1],[1,0]] over any commutative ring. -/
def Jm (R : Type*) [CommRing R] : Matrix (Fin 2) (Fin 2) R := !![0, -1; 1, 0]

/-- aᵀ J a = 0 for every vector a (any commutative ring). -/
theorem L4_skew {R : Type*} [CommRing R] (a : Fin 2 → R) :
    a ⬝ᵥ (Jm R *ᵥ a) = 0 := by
  simp [Jm, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.vecHead,
    Matrix.vecTail]; ring

/-- (a⊗b)ᵀ (A⊗B) (a⊗b) = (aᵀAa)(bᵀBb), general square matrices. -/
theorem L4_kron_form {R m n : Type*} [CommRing R] [Fintype m] [Fintype n]
    (A : Matrix m m R) (B : Matrix n n R) (a : m → R) (b : n → R) :
    (fun p : m × n => a p.1 * b p.2) ⬝ᵥ
        (Matrix.kroneckerMap (· * ·) A B *ᵥ fun p : m × n => a p.1 * b p.2)
      = (a ⬝ᵥ (A *ᵥ a)) * (b ⬝ᵥ (B *ᵥ b)) := by
  simp only [dotProduct, Matrix.mulVec, Matrix.kroneckerMap_apply,
    Fintype.sum_prod_type, Finset.mul_sum, Finset.sum_mul]
  symm
  -- RHS: ∑ j ∑ l ∑ i ∑ k  →  ∑ i ∑ j ∑ k ∑ l
  have e : ∀ j : n, (∑ l : n, ∑ i : m, ∑ k : m, a i * (A i k * a k) * (b j * (B j l * b l)))
      = ∑ i : m, ∑ k : m, ∑ l : n, a i * (A i k * a k) * (b j * (B j l * b l)) := by
    intro j
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm]
  simp_rw [e]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
    Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
  ring

/-- Every product test sees 0 from J⊗J. -/
theorem L4_product_zero {R : Type*} [CommRing R] (a b : Fin 2 → R) :
    (fun p : Fin 2 × Fin 2 => a p.1 * b p.2) ⬝ᵥ
        (Matrix.kroneckerMap (· * ·) (Jm R) (Jm R) *ᵥ
          fun p : Fin 2 × Fin 2 => a p.1 * b p.2) = 0 := by
  rw [L4_kron_form, L4_skew, zero_mul]

/-- v = e00 + e11. -/
def v00 (R : Type*) [CommRing R] : Fin 2 × Fin 2 → R :=
  fun p => if p = (0, 0) ∨ p = (1, 1) then 1 else 0

theorem L4_entangled : v00 ℝ ⬝ᵥ
    (Matrix.kroneckerMap (· * ·) (Jm ℝ) (Jm ℝ) *ᵥ v00 ℝ) = 2 := by
  simp [v00, Jm, dotProduct, Matrix.mulVec, Fintype.sum_prod_type,
    Fin.sum_univ_two]; norm_num

/-- Marginal forms ρ± = I ± J⊗J give q = 4 and q = 0 on v. -/
theorem L4_marginals :
    v00 ℝ ⬝ᵥ ((1 + Matrix.kroneckerMap (· * ·) (Jm ℝ) (Jm ℝ)) *ᵥ v00 ℝ) = 4 ∧
    v00 ℝ ⬝ᵥ ((1 - Matrix.kroneckerMap (· * ·) (Jm ℝ) (Jm ℝ)) *ᵥ v00 ℝ) = 0 := by
  have hI : v00 ℝ ⬝ᵥ ((1 : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℝ) *ᵥ v00 ℝ) = 2 := by
    simp [v00, dotProduct, Fintype.sum_prod_type, Fin.sum_univ_two]; norm_num
  rw [Matrix.add_mulVec, Matrix.sub_mulVec, dotProduct_add, dotProduct_sub, hI,
    L4_entangled]
  norm_num

/-! ### L5 (Prop 4, real case core) -/

/-- Integral domain: a product of real multivariate polynomials vanishes only
if a factor does (any index type σ). -/
theorem L5_domain {σ : Type*} (p q : MvPolynomial σ ℝ) (h : p * q = 0) :
    p = 0 ∨ q = 0 := mul_eq_zero.mp h

/-- General form: in any commutative ring without zero divisors,
u² = w² → u = w ∨ u = -w. -/
theorem L5_sq_general {R : Type*} [CommRing R] [NoZeroDivisors R] (u w : R)
    (h : u ^ 2 = w ^ 2) : u = w ∨ u = -w := by
  have : (u - w) * (u + w) = 0 := by rw [show (u - w) * (u + w) = u ^ 2 - w ^ 2 by ring, h, sub_self]
  rcases mul_eq_zero.mp this with h1 | h1
  · exact Or.inl (sub_eq_zero.mp h1)
  · exact Or.inr (eq_neg_of_add_eq_zero_left h1)

/-- Applied to real multivariate polynomials (the step `U = ±W` of Prop 4). -/
theorem L5_poly {σ : Type*} (u w : MvPolynomial σ ℝ) (h : u ^ 2 = w ^ 2) :
    u = w ∨ u = -w := L5_sq_general u w h

theorem L5_real (u w : ℝ) (h : u ^ 2 = w ^ 2) : u = w ∨ u = -w :=
  L5_sq_general u w h

#print axioms qu1_control
#print axioms L1_general
#print axioms L1_int
#print axioms L1_nat
#print axioms L2_general
#print axioms L2_int
#print axioms L2_nat
#print axioms L3_general
#print axioms L3_indicator
#print axioms L4_skew
#print axioms L4_kron_form
#print axioms L4_product_zero
#print axioms L4_entangled
#print axioms L4_marginals
#print axioms L5_domain
#print axioms L5_sq_general
#print axioms L5_poly
