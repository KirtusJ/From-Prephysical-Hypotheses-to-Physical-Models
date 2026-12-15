import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Positivity

namespace DriveDamping

/- The estimate does not assume a bounded inverse to the damping
operator. The spectral sign and norm bounds are hypotheses. -/
open scoped InnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

theorem cancel (a c u v : ℝ) (ha : 0<a) (hc : 0≤c) (hu : 0≤u) (hv : 0≤v)
    (h : a/2*u^2 ≤ v*(a*c*u)) : u ≤ 2*c*v := by
  by_cases hz : u=0
  · rw [hz]; positivity
  · have hp := mul_pos ha (lt_of_le_of_ne hu (Ne.symm hz))
    apply le_of_mul_le_mul_left _ hp
    linarith only [h]

theorem control (x g p m : V) (a c : ℝ) (ha : 0<a) (hc : 0≤c)
    (projection : ⟪x,g⟫_ℂ = ⟪p,g⟫_ℂ)
    (sign : a/2*‖m‖^2 ≤ |(⟪x,g⟫_ℂ).im|)
    (upper : ‖g‖ ≤ a*c*‖m‖) : ‖m‖ ≤ 2*c*‖p‖ := by
  apply cancel a c _ _ ha hc (norm_nonneg _) (norm_nonneg _)
  rw [projection] at sign
  exact sign.trans ((Complex.abs_im_le_norm _).trans ((norm_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_left upper (norm_nonneg _))))

omit [InnerProductSpace ℂ V] in
theorem weighted (v p : V) (c d : ℝ) (hd : 0≤d)
    (h : ‖v‖ ≤ c*‖p‖) :
    d * ‖v‖^2 ≤ c^2 * (d * ‖p‖^2) := by
  have hp := mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (norm_nonneg _) h 2) hd
  rw [mul_pow] at hp
  linarith only [hp]

variable {K L : Type*}

omit [NormedAddCommGroup V] [InnerProductSpace ℂ V] in
theorem strip (T : K → L) (hinj : Function.Injective T)
    (A : K → K) (B : L → L) (comm : ∀ z, T (A z) = B (T z))
    (R : V → K) (X : V → V) (u : V)
    (h : T (R (X u)) = B (T (R u))) : R (X u) = A (R u) :=
  hinj (h.trans (comm (R u)).symm)

theorem orthogonal (v : V) (J : K → V) (k : K)
    (hj : v=J k) (hp : ∀ t, ⟪J t,v⟫_ℂ=0) : v=0 := by
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  exact (congrArg (fun z => ⟪z,v⟫_ℂ) hj).trans (hp k)

omit [NormedAddCommGroup V] [InnerProductSpace ℂ V] in
theorem bare (Z : K → L → V) (e : L → V) (k : K)
    (h : ∀ x, Z k x = e x) : Z k = e := funext h

#print axioms cancel
#print axioms control
#print axioms weighted
#print axioms strip
#print axioms orthogonal
#print axioms bare
end DriveDamping
