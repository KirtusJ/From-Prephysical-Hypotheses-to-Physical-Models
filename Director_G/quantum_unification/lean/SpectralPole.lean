import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace SpectralPole

open Real

/- Here m is the reference mass squared and A,B are strictly positive. -/
noncomputable def f (A B m z : ℝ) := B*z*Real.log (z/m)-A

theorem low {m : ℝ} (hm : 0 < m) (A B : ℝ) : f A B m m = -A := by
  simp [f, hm.ne']

theorem mono {B m x y : ℝ} (hb : 0 < B) (hm : 0 < m)
    (hx : m ≤ x) (hy : x < y) (A : ℝ) : f A B m x < f A B m y := by
  have h1 := Real.log_nonneg ((one_le_div hm).mpr hx)
  have h2 := Real.log_lt_log (div_pos (hm.trans_le hx) hm) (div_lt_div_of_pos_right hy hm)
  unfold f
  apply sub_lt_sub_right
  exact lt_of_le_of_lt
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hy.le hb.le) h1)
    (mul_lt_mul_of_pos_left h2 (mul_pos hb (hm.trans_le (hx.trans hy.le))))

theorem existsRoot {A B m : ℝ} (ha : 0 < A) (hb : 0 < B) (hm : 0 < m) :
    ∃ z : ℝ, m < z ∧ f A B m z = 0 := by
  let t := 1+A/(B*m)
  have ht : 1 < t := lt_add_of_pos_right _ (div_pos ha (mul_pos hb hm))
  let y := m*exp t
  have hy : m < y := lt_mul_of_one_lt_right hm (one_lt_exp_iff.mpr (by linarith))
  have hp : 0 < f A B m y := by
    have e : y/m = exp t := by unfold y; field_simp
    unfold f
    rw [e, log_exp]
    have hq : B*m*t = B*m+A := by unfold t; field_simp
    linarith [mul_pos hb hm, mul_lt_mul_of_pos_right
      (mul_lt_mul_of_pos_left hy hb) (show 0 < t by linarith)]
  have hc : ContinuousOn (f A B m) (Set.Icc m y) := by
    unfold f
    exact (continuousOn_const.mul continuousOn_id).mul
      ((continuousOn_id.div_const m).log (fun x hx => (div_pos (hm.trans_le hx.1) hm).ne'))
      |>.sub continuousOn_const
  have h0 : (0:ℝ) ∈ Set.Icc (f A B m m) (f A B m y) :=
    ⟨by rw [low hm]; linarith, hp.le⟩
  obtain ⟨z,hz,he⟩ := intermediate_value_Icc hy.le hc h0
  refine ⟨z, lt_of_le_of_ne hz.1 ?_, he⟩
  intro h
  rw [← h,low hm] at he
  linarith

theorem uniqueRoot {A B m x y : ℝ} (hb : 0 < B) (hm : 0 < m)
    (hx : m ≤ x) (hy : m ≤ y)
    (h1 : f A B m x = 0) (h2 : f A B m y = 0) : x = y := by
  rcases lt_trichotomy x y with h|h|h
  · linarith [mono hb hm hx h A]
  · exact h
  · linarith [mono hb hm hy h A]

theorem derivativeSign {m z B : ℝ} (hm : 0 < m) (hz : m ≤ z) (hb : 0 < B) :
    0 < B*(1+Real.log (z/m)) := by
  exact mul_pos hb (by linarith [Real.log_nonneg ((one_le_div hm).mpr hz)])

theorem angularDerivative (t s c : ℝ) (h : s^2+c^2=1) :
    s^2 - 2*t*s*c + t^2 = (s-t*c)^2 + (t*s)^2 := by
  linarith [congrArg (fun y => t^2*y) h]

#print axioms low
#print axioms mono
#print axioms existsRoot
#print axioms uniqueRoot
#print axioms derivativeSign
#print axioms angularDerivative
end SpectralPole
