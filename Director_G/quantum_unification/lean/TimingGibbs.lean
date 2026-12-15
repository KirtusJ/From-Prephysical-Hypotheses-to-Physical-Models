import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace TimingGibbs

/- Lower bound for the two-outcome information comparison in the
interior of the probability interval. Boundary values follow separately. -/
open Real
theorem log_term {x a : ℝ} (hx : 0 < x) (ha : 0 < a) :
    x-a ≤ x*(log x-log a) := by
  have h := log_le_sub_one_of_pos (div_pos ha hx)
  rw [log_div ha.ne' hx.ne'] at h
  have e := mul_le_mul_of_nonneg_left h hx.le
  rw [mul_sub x (a/x),mul_div_cancel₀ _ hx.ne',mul_one] at e
  linarith

theorem binary {p : ℝ} (hp : 0 < p) (ht : p < 1) :
    -log 2 ≤ p*log p + (1-p)*log (1-p) := by
  have a := log_term hp (show 0 < (2:ℝ)⁻¹ by norm_num)
  have b := log_term (sub_pos.mpr ht) (show 0 < (2:ℝ)⁻¹ by norm_num)
  rw [log_inv] at a b
  linarith

theorem compare {p q Z K : ℝ} (hp : 0 < p) (ht : p < 1)
    (hq : 0 < q) (hu : q < 1) (hz : 0 < Z) (hk : 1 ≤ K) (hb : q ≤ K/Z) :
    p*log Z-log K-log 2 ≤ p*log (p/q) + (1-p)*log ((1-p)/(1-q)) := by
  have hK : 0 < K := lt_of_lt_of_le zero_lt_one hk
  have hq₁ := log_le_log hq hb
  rw [log_div hK.ne' hz.ne'] at hq₁
  rw [log_div hp.ne' hq.ne',log_div (sub_pos.mpr ht).ne' (sub_pos.mpr hu).ne']
  linarith only [binary hp ht,mul_le_mul_of_nonneg_left hq₁ hp.le,
    mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr ht.le)
      (log_nonpos (sub_nonneg.mpr hu.le) (sub_le_self 1 hq.le)),
    mul_nonneg (sub_nonneg.mpr ht.le) (log_nonneg hk)]

theorem weight {η P Z : ℝ} (hη : 0 < η) (hz : 0 < Z) (h : η*(P*Z) ≤ 2) :
    P ≤ (2/η)/Z := by
  rw [le_div_iff₀ hz,le_div_iff₀ hη]
  linarith only [h]

theorem deficit (A e T H Q p z K : ℝ)
    (h : p*z-K ≤ A+e*H-(1+e)*T+z)
    (hu : z ≤ Q) (hp : p ≤ 1) :
    (1+e)*T-e*H-(1-p)*Q-K ≤ A := by
  linarith only [h,mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr hp)]

theorem slack (A H L T C : ℝ)
    (hA : 1 ≤ A) (hs : H-L ≤ A) (ht : L-C ≤ T) (hc : 0 ≤ C) :
    L-2*C-1 ≤ (1+1/A)*T-(1/A)*H := by
  have a : 0 < A := by linarith
  have b : 1/A ≤ 1 := (div_le_one a).mpr hA
  have d := mul_le_mul_of_nonneg_left (show H-T ≤ A+C by linarith)
    (show 0 ≤ 1/A by positivity)
  rw [mul_add,one_div_mul_cancel a.ne'] at d
  linarith only [d, ht, mul_le_mul_of_nonneg_right b hc]

theorem second_moment (J Z T U : ℝ)
    (h : Z-J ≤ 2*T) (ht : T ≤ 1) (hu : J ≤ U) :
    Z-U ≤ 2 := by linarith

#print axioms log_term
#print axioms binary
#print axioms compare
#print axioms weight
#print axioms deficit
#print axioms slack
#print axioms second_moment
end TimingGibbs
