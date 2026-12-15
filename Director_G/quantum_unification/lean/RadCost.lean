import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RadCost

/- P is the factor π, kept positive and symbolic. The low and high
observations are estimates on disjoint sets of frequency samples. -/

noncomputable def estimate (P a p : ℝ) := 360*a/P + p^2/(2*P^2)

theorem critical {P x : ℝ} (hp : 0 < P) (hx : 5760*P*x^3=1) : 0 < x := by
  by_contra! h
  have aux : x^3 ≤ 0 := by
    rw [pow_succ]
    exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg x) h
  linarith [mul_nonpos_of_nonneg_of_nonpos
    (show 0 ≤ 5760*P by linarith) aux]

theorem excess (a x : ℝ) :
    2*a^3-3*x*a^2+x^3=(a-x)^2*(2*a+x) := by ring

theorem resolved {P x a p : ℝ} (hp : 0 < P) (hx : 5760*P*x^3=1) :
    32*P^2*a^2*(estimate P a p-540*x/P) =
      (16*(a*p)^2-1)+5760*P*(a-x)^2*(2*a+x) := by
  unfold estimate
  field_simp
  linarith [congrArg (fun y : ℝ => y * (P * (2 * P^2) * P)) hx]

theorem bound {P x a p : ℝ} (hp : 0 < P) (hx : 5760*P*x^3=1)
    (ha : 0 < a) (det : 1/4 ≤ a*p) : 540*x/P ≤ estimate P a p := by
  have pos := critical hp hx
  have h : 0 ≤ 16*(a*p)^2-1 := by nlinarith [sq_nonneg (a*p-1/4)]
  have k := mul_nonneg (mul_nonneg (show 0 ≤ 5760*P by linarith)
    (sq_nonneg (a-x))) (show 0 ≤ 2*a+x by linarith)
  have hm := resolved (a:=a) (p:=p) hp hx
  have hc : 0 < 32*P^2*a^2 :=
    mul_pos (mul_pos (by norm_num) (pow_pos hp 2)) (pow_pos ha 2)
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right (by linarith) hc)

theorem attained {P x : ℝ} (hp : 0 < P) (hx : 5760*P*x^3=1) :
    estimate P x (1/(4*x)) = 540*x/P := by
  have pos := critical hp hx
  unfold estimate
  field_simp
  linarith [congrArg (fun y : ℝ => y * P^2) hx]

theorem grid (k p R : ℝ) (hk : 0 < k) (hr : 0 < R) :
    k^2 * ((p/(R*k))^2/(4*k)) = p^2/(4*R^2*k) := by
  field_simp
  ring

theorem highCoefficient (P R : ℝ) (hp : 0 < P) (hr : R=1/2) :
    (1/P)*(1/(4*R^2))*(1/(2*P)) = 1/(2*P^2) := by
  rw [hr]
  field_simp
  ring

#print axioms critical
#print axioms excess
#print axioms resolved
#print axioms bound
#print axioms attained
#print axioms grid
#print axioms highCoefficient
end RadCost
