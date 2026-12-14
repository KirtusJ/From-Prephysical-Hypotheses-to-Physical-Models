import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace History
open Finset
noncomputable section
set_option maxHeartbeats 700000

/- Count and squared columns on a complete (possibly very long) finite record.
    Any ancillary randomization independent of the parameter can be in the record. -/
variable {ι : Type} [Fintype ι]

def risk (c q a : ι → ℝ) (w : ℝ) : ℝ :=
  ∑ i, (w*c i + (1-w)*q i)*(a i - w)^2

theorem history_lower (c q a : ι → ℝ) (hc : ∀ i, 0 ≤ c i)
    (hq : ∀ i, 0 ≤ q i) (sq : ∑ i, q i = 1) :
    (1:ℝ)/16 ≤ max (risk c q a 0) (risk c q a (3/4)) := by
  have b : ∑ i, q i / (16:ℝ) ≤ ∑ i,
       ((0*c i + (1-0)*q i)*(a i-0)^2/3 +
        2*((3/4*c i+(1-3/4)*q i)*(a i-3/4)^2)/3) := by
    apply sum_le_sum
    intro i _
    linarith only [mul_nonneg (hc i) (sq_nonneg (a i-3/4)),
                    mul_nonneg (hq i) (sq_nonneg (a i-1/4))]
  simp only [div_eq_mul_inv,← sum_mul,sum_add_distrib,← mul_sum,sq] at b
  unfold risk
  apply le_max_iff.mpr
  by_contra! H
  simp only [div_eq_mul_inv] at H
  linarith [H.1,H.2]

/-- a is the probability under the count rule that at least one marker is dark.
    x is the estimate on no dark event, y on a dark event. -/
def binary (a x y w : ℝ) := (1-a*w)*(x-w)^2 + a*w*(y-w)^2

theorem primary_attain {a : ℝ} (pa : 0 < a) (w : ℝ) :
    binary a (1/(4*a)) (3/(4*a)) w = 1/(16*a^2) := by
  unfold binary
  field_simp
  ring

theorem primary_lower {a : ℝ} (pa : 0 < a) (x y : ℝ) :
    1/(16*a^2) ≤ max (binary a x y 0) (binary a x y (3/(4*a))) := by
  have h : binary a x y 0 / 3 + 2 * binary a x y (3/(4*a)) / 3 =
      1/(16*a^2) + (x-1/(4*a))^2/2 + (y-3/(4*a))^2/2 := by
    unfold binary
    field_simp
    ring
  apply le_max_iff.mpr
  by_contra! H
  linarith only [h, H.1,H.2,sq_nonneg (x-1/(4*a)),sq_nonneg (y-3/(4*a))]

theorem small_attain {s w : ℝ} (ps : 1/2 ≤ s) (pw : 0 ≤ w) (qw : w ≤ 1) :
    binary (1-s^2) (s/(1+s)) 1 w ≤ (s/(1+s))^2 := by
  have ns : 0 < 1+s := by linarith
  have h : binary (1-s^2) (s/(1+s)) 1 w =
      (s/(1+s))^2 - (2*s-1)*w*(1-w) := by
    unfold binary
    field_simp
    ring
  rw [h]
  exact sub_le_self _ (mul_nonneg (mul_nonneg (by linarith) pw) (by linarith))

theorem small_lower {s : ℝ} (ps : 0 ≤ s) (qs : s ≤ 1) (x y : ℝ) :
    (s/(1+s))^2 ≤ max (binary (1-s^2) x y 0) (binary (1-s^2) x y 1) := by
  have ns : 0 < 1+s := by linarith
  have nn : 0 ≤ s/(1+s) := div_nonneg ps ns.le
  have f : s/(1+s) = s*(1-s/(1+s)) := by field_simp
  apply le_max_iff.mpr
  by_cases cmp : s/(1+s) ≤ x
  · left
    unfold binary
    simp
    nlinarith
  · right
    have m : s/(1+s) ≤ s*(1-x) := by nlinarith
    have t : (s/(1+s))^2 ≤ (s*(1-x))^2 := by nlinarith
    unfold binary
    linarith only [t,mul_nonneg (show 0 ≤ 1-s^2 by nlinarith) (sq_nonneg (y-1))]

theorem power_cap {a b α c : ℝ} (hc : 0 ≤ c) (hb : b < 1)
    (pb : 0 ≤ b) (size : b*c+(1-b)*a ≤ α) : a ≤ α/(1-b) := by
  apply (le_div_iff₀ (by linarith : 0 < 1-b)).mpr
  linarith only [size,mul_nonneg pb hc]

#print axioms history_lower
#print axioms primary_attain
#print axioms primary_lower
#print axioms small_attain
#print axioms small_lower
#print axioms power_cap
end
end History
