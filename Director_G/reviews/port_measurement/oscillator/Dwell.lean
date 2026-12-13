import Mathlib

namespace Dwell
open scoped InnerProductSpace
open Module
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [FiniteDimensional ℂ E]

/-- S i is the product of all missing-tick gates after cut i,
    in the interaction frame of the all-full history. -/
theorem suffix_bound {n : ℕ} (v : E) (hv : ‖v‖ = 1)
    (S : Fin (n+1) → E ≃ₗᵢ[ℂ] E)
    (test : ∀ i j, i < j → ⟪v, (S j).symm (S i v)⟫_ℂ = 0) :
    n+1 ≤ finrank ℂ E := by
  have step : ∀ i j, i < j → ⟪S j v, S i v⟫_ℂ = 0 := by
    intro i j h
    have e := (S j).inner_map_map v ((S j).symm (S i v))
    rw [LinearIsometryEquiv.apply_symm_apply, test i j h] at e
    exact e
  have ortho : Orthonormal ℂ (fun i => S i v) := by
    constructor
    · intro i
      simpa using hv
    · intro i j h
      rcases lt_or_gt_of_ne h with hij | hji
      · rw [← inner_conj_symm, step i j hij]
        simp
      · exact step j i hji
  simpa using ortho.linearIndependent.fintype_card_le_finrank

/-- Exact reversible construction. A positive number of missing ticks through n
    cannot return a counter of period n+1 to its ready state. -/
theorem cyclic (c n : ℕ) (h : c ≤ n) : c % (n+1) = 0 ↔ c = 0 := by
  rw [Nat.mod_eq_of_lt (by omega)]

/-- The elementary finite Fourier cancellation behind the ensemble estimator. -/
theorem cancel (z : ℂ) (m : ℕ) (h : z^m = 1) (hne : z ≠ 1) :
    ∑ j ∈ Finset.range m, z^j = 0 := by
  have e := geom_sum_mul z m
  rw [h, sub_self] at e
  exact (mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr hne)

/-- The average signed output detects the empty event. -/
theorem unpack {n : ℕ} (p f : Fin (n+1) → ℝ) (h : f 0 = 1)
    (hz : ∀ i, i ≠ 0 → f i = 0) :
    ∑ i, p i * f i = p 0 := by
  rw [Finset.sum_eq_single 0]
  · simp [h]
  · intro i _ hi
    simp [hz i hi]
  · simp

/-- Union bound at the level of the first-exit renewal calculation. -/
theorem sampling (n : ℕ) (a b e : ℝ) (ha : 0 ≤ a) (hab : a ≤ b)
    (hb : b ≤ 1) (he : b-a ≤ e) :
    0 ≤ b^n-a^n ∧ b^n-a^n ≤ n*e := by
  constructor
  · exact sub_nonneg.mpr (pow_le_pow_left₀ ha hab _)
  · induction n with
    | zero => simp
    | succ n ih =>
      have hm := mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr (pow_le_pow_left₀ ha hab n))
      have hv := mul_le_mul_of_nonneg_right (pow_le_one₀ ha (hab.trans hb) (n:=n)) (sub_nonneg.mpr hab)
      rw [pow_succ, pow_succ, Nat.cast_succ]
      nlinarith

/-- Bound arithmetic after two integrations by parts. -/
theorem bias (w b : ℝ) (h : 0 < w)
    (hb : w^2 * |b| ≤
      (1 + 1613/537 + 2*(2/537)) + (2/537)*(3+4*(1613/537)+4*(2/537))
      + 538/537 + 1435/179) : |b| ≤ 13.1 / w^2 := by
  rw [le_div_iff₀ (by positivity)]
  linarith

theorem guarantee (b : ℝ) (hb : |b| ≤ 13.1 / 40^2) : |b| < 0.0082 := by
  linarith

/-- No binary effect can distinguish two pure output vectors that differ by
    a phase, expressed using the already-equal probabilities. -/
theorem alias_floor (a b : ℝ) (h : a = b) : 1/2 ≤ max (1-a) b := by
  by_cases ha : a ≤ 1/2
  · exact le_max_of_le_left (by linarith)
  · exact le_max_of_le_right (by linarith)

/-- The traceless part of each driven sensor block squares to 25 I. -/
theorem branch_square (u v sign : ℝ) (hs : sign^2 = 1) :
    let x := 4*sign*u + 3*v
    let y := 3*u - 4*sign*v
    4*sign*x + 3*y = 25*u ∧ 3*x - 4*sign*y = 25*v := by
  dsimp
  constructor <;> ring_nf <;> rw [hs] <;> ring

open Real

theorem strobe :
    sin (4*π) = 0 ∧ cos (4*π) = 1 ∧ sin (5*π) = 0 ∧ cos (5*π) = -1 := by
  have a := sin_nat_mul_pi 4
  have b := sin_nat_mul_pi 5
  have c := cos_two_pi
  have d : cos (4*π) = 1 := by
    rw [show 4*π = 2*(2*π) by ring, cos_two_mul, c]
    norm_num
  norm_num at a b
  refine ⟨a,d,b,?_⟩
  rw [show 5*π = 4*π + π by ring, cos_add_pi, d]

theorem halfway : ((3:ℝ)/5 * sin (5*π/2))^2 = 9/25 ∧ (sin (3*π/2))^2 = 1 := by
  have a := sin_add_nat_mul_pi (π/2) 2
  have b := sin_add_nat_mul_pi (π/2) 1
  rw [show 5*π/2 = π/2 + (↑(2:ℕ):ℝ)*π by push_cast; ring,
      show 3*π/2 = π/2 + (↑(1:ℕ):ℝ)*π by push_cast; ring,
      a,b,sin_pi_div_two]
  norm_num

#print axioms branch_square
#print axioms strobe
#print axioms halfway
#print axioms suffix_bound
#print axioms cyclic
#print axioms cancel
#print axioms unpack
#print axioms sampling
#print axioms bias
#print axioms guarantee
#print axioms alias_floor
end Dwell
