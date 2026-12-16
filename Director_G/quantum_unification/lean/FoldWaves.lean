import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Sqrt

namespace FoldWaves

/- The squared speeds are A and 1/(A-z). Work in the regular
component. u is the positive solution of u*(u-z)=1. -/
theorem reciprocal_bracket (A z u : ℝ) (hz : 0 < z) (hA : z < A)
    (hu : 0 < u) (he : u*(u-z)=1) :
    1 < u ∧ u ≤ max A (1/(A-z)) ∧
      (max A (1/(A-z)) = u ↔ A=u) := by
  have hD : 0 < A-z := by linarith
  have h : 1 < u := by
    by_contra! hn
    nlinarith [mul_pos hu hz, mul_nonneg hu.le (sub_nonneg.mpr hn)]
  have hit : A=u → 1/(A-z)=u := by
    intro hh
    rw [div_eq_iff hD.ne']
    rw [hh, he]
  refine ⟨h, ?_, ?_, ?_⟩
  · rcases le_total u A with le|le
    · exact le.trans (le_max_left _ _)
    · apply le_trans _ (le_max_right _ _)
      apply (le_div_iff₀ hD).2
      nlinarith [mul_le_mul_of_nonneg_left le hu.le]
  · intro eq
    have l : A ≤ u := (le_max_left _ _).trans eq.le
    have r : 1/(A-z) ≤ u := (le_max_right _ _).trans eq.le
    have hr := (div_le_iff₀ hD).mp r
    by_contra hn
    nlinarith [mul_lt_mul_of_pos_left (lt_of_le_of_ne l hn) hu]
  · intro h'
    rw [hit h', h', max_self]

theorem tuned_transverse (m i q : ℝ)
    (hn : 0<m+q*i^2) :
    1 - i^2/(m+q*i^2) = (m+(q-1)*i^2)/(m+q*i^2) := by
  field_simp
  ring

theorem speed_product (z q : ℝ) (h : 0 < 1+(q-1)*z) :
    (1+q*z) * (1/(1+(q-1)*z)) = 1+z/(1+(q-1)*z) := by
  field_simp
  ring

theorem unavoidable (z q : ℝ) (hz : 0<z) (h : 0 < 1+(q-1)*z) :
    1 < 1+q*z ∨ 1 < 1/(1+(q-1)*z) := by
  rcases lt_or_ge 0 q with hq|hq
  · left
    linarith [mul_pos hq hz]
  · right
    apply (lt_div_iff₀ h).2
    nlinarith [mul_nonpos_of_nonpos_of_nonneg hq hz.le]

theorem optimum (z : ℝ) (hz : 0 < z) :
    let u := (z + Real.sqrt (z^2+4))/2
    let q := (u-1)/z
    u > 1 ∧ 0 < 1+(q-1)*z ∧ 1+q*z = u ∧ 1/(1+(q-1)*z) = u := by
  intro u q
  have sq := Real.sq_sqrt (show 0 ≤ z^2+4 by positivity)
  have hp : 0<u := by unfold u; positivity
  have prod : u*(u-z)=1 := by unfold u; nlinarith
  have diff : 0<u-z := pos_of_mul_pos_right (by rw [prod]; norm_num) hp.le
  have le := (reciprocal_bracket u z u hz (by linarith) hp prod).1
  have id : 1+q*z = u := by unfold q; field_simp
  have hd : 1+(q-1)*z=u-z := by linarith
  rw [hd,id,div_eq_iff diff.ne']
  exact ⟨le,diff,rfl,prod.symm⟩

#print axioms reciprocal_bracket
#print axioms tuned_transverse
#print axioms speed_product
#print axioms unavoidable
#print axioms optimum
end FoldWaves
