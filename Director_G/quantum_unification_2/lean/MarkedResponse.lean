import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Abel
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Data.Complex.Exponential

namespace MarkedResponse

/- The finite static response in Response.md.
  Inputs are the two marked columns of the mass form. -/

theorem marked_gram (a0 a1 b0 b1 g0 g1 p h r : ℝ)
    (ha : a1-a0=p) (hb : b1-b0=p) (hg : g0-g1=p) :
    h*((1-r)*a0 - (1+r)*b0 + (1+r)*a1 - (1-r)*b1)/2 =
      h*(a0-b0) + h*r*p ∧
    h*(-(1-r)*a0 - (1+r)*b0 + (1+r)*a1 + (1-r)*b1)/2 + (g0-g1) =
      h*r*(a0-b0) + (h+1)*p := by
  constructor
  · linear_combination (h*(1+r)/2)*ha - (h*(1-r)/2)*hb
  · linear_combination (h*(1+r)/2)*ha + (h*(1-r)/2)*hb + hg

theorem det_bound {h r : ℝ} (hh : 0 < h) (hr : r^2 ≤ 1) :
    h ≤ h*(h+1)-(h*r)^2 := by
  linear_combination h^2*hr

theorem mode_square (h r x y : ℝ) :
    h*x^2+2*h*r*x*y+(h+1)*y^2 =
    h*(x+r*y)^2+(1+h*(1-r^2))*y^2 := by ring

section Response
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem stationary_response (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (symm : ∀ x y, M x y = M y x)
    (nonnegative : ∀ x, 0 ≤ M x x)
    (j : V →ₗ[ℝ] ℝ) (p : V) (sol : ∀ x, M p x = j x) (z : V) :
    2*j z - M z z ≤ j p := by
  have h := nonnegative (z-p)
  simp only [map_sub, LinearMap.sub_apply] at h
  rw [symm z p, sol z, sol p] at h
  linarith

theorem two_columns (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (a b : V →ₗ[ℝ] ℝ) (U W : V) (h r : ℝ)
    (colU : ∀ z, M U z = h*a z + h*r*b z)
    (colW : ∀ z, M W z = h*r*a z + (1+h)*b z)
    (x y : ℝ) (hh : 0 < h) (hr : r^2 ≤ 1) :
    let d := h*(h+1)-(h*r)^2
    let z := (((h+1)*x-h*r*y)/d) • U + ((h*y-h*r*x)/d) • W
    ∀ w, M z w = x*a w+y*b w := by
  have hd : 0 < h*(h+1)-(h*r)^2 := lt_of_lt_of_le hh (det_bound hh hr)
  dsimp only
  intro w
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, colU, colW]
  field_simp
  ring


theorem contact_matrix (a b : V →ₗ[ℝ] ℝ) (U W : V)
    (au : a U=2) (aw : a W=0) (bu : b U=0) (bw : b W=2) (h r x y : ℝ) :
    let d := h*(h+1)-(h*r)^2
    let z := (((h+1)*x-h*r*y)/d) • U + ((h*y-h*r*x)/d) • W
    x*a z + y*b z =
      2/d * ((h+1)*x^2-2*h*r*x*y+h*y^2) := by
  dsimp only
  simp only [map_add, map_smul, au, aw, bu, bw, smul_eq_mul]
  simp only [div_eq_mul_inv]
  ring

theorem persistent_columns (M N : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (a b : V →ₗ[ℝ] ℝ) (U W : V) (h r : ℝ)
    (colU : ∀ z, M U z = h*a z + h*r*b z)
    (colW : ∀ z, M W z = h*r*a z + (1+h)*b z)
    (kerU : N U = 0) (kerW : N W = 0) :
    (∀ z, (M+N) U z = h*a z + h*r*b z) ∧
    (∀ z, (M+N) W z = h*r*a z + (1+h)*b z) := by
  constructor <;> intro z <;> simp [kerU, kerW, colU, colW]
end Response

theorem contact_inverse (h r : ℝ) (hh : 0 < h) (hr : r^2 ≤ 1) :
    let d := h*(h+1)-(h*r)^2
    let A := 2*(h+1)/d
    let B := -2*h*r/d
    let C := 2*h/d
    0 < C ∧ A/C = (h+1)/h ∧ -(B/C) = r ∧
      (A-C)/(A*C-B^2) = 1/2 := by
  have hd : 0 < h*(h+1)-(h*r)^2 := lt_of_lt_of_le hh (det_bound hh hr)
  dsimp only
  refine ⟨by positivity, ?_, ?_, ?_⟩
  · field_simp
    ring
  · field_simp
    ring
  · have p : (2*(h+1)/(h*(h+1)-(h*r)^2)) * (2*h/(h*(h+1)-(h*r)^2)) -
        (-2*h*r/(h*(h+1)-(h*r)^2))^2 = 4/(h*(h+1)-(h*r)^2) := by
      field_simp
      ring
    rw [p]
    field_simp
    ring

theorem disjoint_ratios (x y : ℝ) (hy : 0 < y) (eps : ℝ) (he : eps < 1/7)
    (a : |x - 3*y| ≤ eps*(3*y)) (b : |x - 4*y| ≤ eps*(4*y)) : False := by
  have h := mul_lt_mul_of_pos_right he hy
  linarith [(abs_le.mp a).2,(abs_le.mp b).1]


theorem separate_relative (e : ℝ) (good : 0 ≤ e) (small : e < 1)
    (guard : 0 < e^2-14*e+1) :
    3*(1+e)/(1-e) < 4*(1-e)/(1+e) := by
  apply (div_lt_div_iff₀ (by linarith : 0 < 1-e) (by linarith : 0 < 1+e)).mpr
  linarith

theorem singular_lift (t z x y : ℝ) :
    x^2+2*z*t*x*y+t^2*y^2 = (1-z^2)*x^2+(t*y+z*x)^2 := by ring

theorem lift_attained (t z x : ℝ) (ht : t ≠ 0) :
    t*(-z*x/t)+z*x=0 := by
  field_simp
  ring

theorem relative_complement (x y z η : ℝ)
    (h : 0 ≤ z + η*x*y) :
    (1-η^2)*x^2 ≤ x^2+2*z+y^2 := by
  nlinarith [sq_nonneg (η*x-y)]

theorem curvature_control (p u e c : ℝ)
    (hp : 0 ≤ p)
    (small : p ≤ c*u*e) :
    p^2 ≤ (c*e)^2*u^2 := by
  rw [← mul_pow]
  have h : c*e*u = c*u*e := by ring
  rw [h]
  exact pow_le_pow_left₀ hp small 2


/-- A Yukawa tail estimate that needs no gap condition on spectral support. -/
theorem yukawa_resolvent (x : ℝ) (hx : 0 ≤ x) :
    (1+x)*Real.exp (-x) ≤ 3/(3+x^2) := by
  have e := Real.sum_le_exp_of_nonneg hx 5
  norm_num [Finset.sum_range_succ, Nat.factorial] at e
  rw [Real.exp_neg, ← div_eq_mul_inv]
  apply (div_le_div_iff₀ (Real.exp_pos _) (by positivity)).mpr
  nlinarith [sq_nonneg (x*(x-2))]

theorem mode_tail (x y z : ℝ) (hx : 0 ≤ x) :
    (1+x)*Real.exp (-x)*y^2 ≤ (y-x*z)^2+3*z^2 := by
  apply le_trans (mul_le_mul_of_nonneg_right (yukawa_resolvent x hx) (sq_nonneg y))
  rw [div_mul_eq_mul_div]
  apply (div_le_iff₀ (by positivity : 0 < 3+x^2)).mpr
  nlinarith [sq_nonneg (x*y-(3+x^2)*z)]

theorem finite_tail {ι : Type*} (s : Finset ι) (R : ℝ) (hr : 0 < R)
    (m y z : ι → ℝ) (hm : ∀ i, 0 ≤ m i) :
    ∑ i ∈ s, (1+R*m i)*Real.exp (-(R*m i))*(y i)^2 ≤
      (∑ i ∈ s, (y i - m i * z i)^2) + 3/R^2 * ∑ i ∈ s, (z i)^2 := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  apply le_trans (mode_tail (R*m i) (y i) (z i/R) (mul_nonneg hr.le (hm i)))
  have h : R*m i*(z i/R) = m i*z i := by
    field_simp
    ring
  rw [h, div_pow, ← mul_div_assoc, div_mul_eq_mul_div]

#print axioms marked_gram
#print axioms det_bound
#print axioms mode_square
#print axioms stationary_response
#print axioms two_columns
#print axioms contact_matrix
#print axioms persistent_columns
#print axioms contact_inverse
#print axioms disjoint_ratios
#print axioms separate_relative
#print axioms singular_lift
#print axioms lift_attained
#print axioms relative_complement
#print axioms curvature_control
#print axioms yukawa_resolvent
#print axioms mode_tail
#print axioms finite_tail

end MarkedResponse
