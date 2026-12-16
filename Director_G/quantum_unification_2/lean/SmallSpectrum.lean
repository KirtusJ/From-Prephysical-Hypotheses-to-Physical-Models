import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Abel
import Mathlib.Analysis.InnerProductSpace.Basic

namespace SmallSpectrum

/- Small-spectrum comparison. The real scalars below are taken in
   two orthogonal planes, with the unperturbed gap set to one.
   The Hilbert-space variational principle and the torus realization
   of the examples are arguments in SmallSpectrum.md. -/

theorem low_column_bound (d f n l : ℝ) (h : 0 ≤ d)
    (op : ∀ a b : ℝ, (a*f + b*n)^2 + (b*l)^2 ≤ d*(a^2+b^2)) :
    f^2 ≤ d ∧ l^2 ≤ d ∧ d*n^2 ≤ (d-f^2)*(d-l^2) := by
  have a := op 1 0
  have b := op 0 1
  have hf : f^2 ≤ d := by nlinarith
  have hl : l^2 ≤ d := by nlinarith [sq_nonneg n]
  refine ⟨hf, hl, ?_⟩
  have hb : 0 ≤ d - n^2 - l^2 := by nlinarith
  rcases hb.eq_or_lt with hz|hp
  · have zero : f*n=0 := by
      have p := op (f*n) (d+1)
      have u : (2 + d + f^2) * (f*n)^2 ≤ 0 := by
        linear_combination p - (d+1)^2 * hz
      by_contra ne
      exact (not_lt_of_ge u) (mul_pos (by positivity) (sq_pos_of_ne_zero ne))
    have k : (f*n)^2=0 := by rw [zero]; norm_num
    linear_combination k + (d-f^2) * hz
  · have p := op (d-n^2-l^2) (f*n)
    apply le_of_mul_le_mul_left _ hp
    linear_combination p

theorem endpoints {d x l n c : ℝ} (hd : 0 < d) (hx : x ≤ d)
    (hx0 : 0 ≤ x) (hc : 0 ≤ c) (hsmall : c ≤ 1-d)
    (hlarge : c*d ≤ (1+l)^2)
    (hcol : d*n^2 ≤ (d-x)*(d-l^2)) :
    0 ≤ (1-c)*((1+l)^2-c*x)-c*n^2 := by
  have e0 := add_nonneg (sq_nonneg (l+1-c))
    (mul_nonneg hc (show 0 ≤ 1-c-d by linarith))
  have e1 := mul_nonneg (show 0 ≤ 1-c by linarith)
    (sub_nonneg.mpr hlarge)
  have z := add_nonneg
    (add_nonneg (mul_nonneg (sub_nonneg.mpr hx) e0) (mul_nonneg hx0 e1))
    (mul_nonneg hc (sub_nonneg.mpr hcol))
  apply le_of_mul_le_mul_left _ hd
  linear_combination z


noncomputable def factor (e : ℝ) := min (1-e^2) ((1-e)^2/e^2)

theorem factor_positive {e : ℝ} (ep : 0 < e) (es : e < 1) :
    0 < factor e ∧ factor e < 1 := by
  have a : 0 < 1-e^2 := by nlinarith
  have b : 0 < 1-e := by linarith
  exact ⟨lt_min a (by positivity), lt_of_le_of_lt (min_le_left _ _) (by nlinarith)⟩

theorem factor_switch {e : ℝ} (he : 0 < e) (h : e < 1) :
    1-e^2 ≤ (1-e)^2/e^2 ↔ e^3+e^2+e ≤ 1 := by
  rw [le_div_iff₀ (sq_pos_of_pos he)]
  have a : 0 < 1-e := by linarith
  constructor
  · intro k
    apply le_of_mul_le_mul_left _ a
    linear_combination k
  · intro k
    linear_combination (1-e)*k

theorem relative_factor {e f n l : ℝ} (ep : 0 < e) (es : e < 1)
    (op : ∀ a b : ℝ, (a*f + b*n)^2 + (b*l)^2 ≤ e^2*(a^2+b^2))
    (s t : ℝ) :
    factor e*f^2*(s^2+t^2) ≤ (f*s+n*t)^2+((1+l)*t)^2 := by
  obtain ⟨hf,hl,hcol⟩ := low_column_bound _ _ _ _ (sq_nonneg _) op
  obtain ⟨hc,hc'⟩ := factor_positive ep es
  have hu : factor e ≤ 1-e^2 := min_le_left _ _
  have hv : factor e*e^2 ≤ (1-e)^2 :=
    (le_div_iff₀ (sq_pos_of_pos ep)).mp (min_le_right _ _)
  have hm : 1-e ≤ 1+l := by nlinarith
  have hk : factor e*e^2 ≤ (1+l)^2 := by nlinarith
  have p := endpoints (sq_pos_of_pos ep) hf (sq_nonneg _) hc.le hu hk hcol
  have q := add_nonneg (sq_nonneg ((1-factor e)*f*s+n*t)) (mul_nonneg p (sq_nonneg t))
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hc')
  linear_combination q

theorem static_factor {e b d r : ℝ} (es : e ≤ 1)
    (hd : 0 ≤ d) (hr : 0 ≤ r) (hh : b^2+d^2=r^2) :
    0 ≤ r-e*d ∧ (1-e^2)*b^2 ≤ (r-e*d)^2 := by
  have p : d ≤ r := by nlinarith [sq_nonneg b]
  constructor
  · nlinarith
  · linear_combination (1-e^2)*hh + sq_nonneg (d-e*r)


theorem torus_control (d q s u : ℝ) (size : s^2 + q^2 = d*(1-d))
    (amp : (1-d)*u = q*s) :
    (1-d)^2 * (((1-d)*u)^2 + (s*u-q)^2) =
      q^2 * ((1-d)^2 * (1-d+q^2) + q^4) := by
  have h : (1-d)*(s*u-q) = -q*((1-d)^2+q^2) := by
    linear_combination s*amp + q*size
  have g := congrArg (fun a : ℝ => a^2) h
  change ((1-d)*(s*u-q))^2 = _ at g
  rw [mul_pow] at g
  rw [amp,mul_add, g]
  linear_combination (1-d)^2 * q^2 * size

theorem sharp_remainder {d q s u : ℝ} (hd : d < 1) (hq : 0 < q)
    (size : s^2 + q^2 = d*(1-d)) (amp : (1-d)*u = q*s) :
    (((1-d)*u)^2 + (s*u-q)^2) / ((1+u^2)*q^2) ≤
      (1-d) + q^2 + q^4/(1-d)^2 := by
  have h : 0 < 1-d := sub_pos.mpr hd
  have e := torus_control d q s u size amp
  have hr : 0 ≤ (1-d)+q^2+q^4/(1-d)^2 := by positivity
  apply (div_le_iff₀ (by positivity : 0 < (1+u^2)*q^2)).mpr
  apply le_trans _ (mul_le_mul_of_nonneg_left
    (show q^2 ≤ (1+u^2)*q^2 by nlinarith [sq_nonneg (u*q)]) hr)
  field_simp
  rw [le_div_iff₀ (by positivity)]
  linarith only [e]

theorem crossing_control {e : ℝ} (he : 0 < e)
    (crossing : (1-e)^2/e^2 ≤ 1-e^2) :
    1/2 ≤ e ∧ factor e*e^2 = (1-e)^2 := by
  constructor
  · have h := (div_le_iff₀ (sq_pos_of_pos he)).mp crossing
    nlinarith [sq_nonneg (e^2)]
  · unfold factor
    rw [min_eq_right crossing,div_mul_cancel₀ _ (by positivity)]


section Hilbert
variable {Y : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
open scoped RealInnerProductSpace

theorem project_two (x y z : Y) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (ho : ⟪x,y⟫ = 0) :
    ⟪x,z⟫^2 + ⟪y,z⟫^2 ≤ ‖z‖^2 := by
  have k := sq_nonneg ‖z - (⟪x,z⟫ • x + ⟪y,z⟫ • y)‖
  rw [← real_inner_self_eq_norm_sq] at k
  simp only [inner_sub_left, inner_sub_right, inner_add_left, inner_add_right,
    real_inner_smul_left, real_inner_smul_right, (show ⟪y,x⟫ = 0 from inner_eq_zero_symm.mp ho), real_inner_comm x z,
    real_inner_comm y z, ho] at k
  simp only [real_inner_self_eq_norm_sq, hx, hy] at k
  linarith

theorem relative_hilbert {e : ℝ} (ep : 0 < e) (es : e < 1)
    {x y z : Y} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (ho : ⟪x,y⟫ = 0) (f : ℝ)
    (op : ∀ a b : ℝ, ‖(a*f) • x + b • z‖^2 ≤ e^2*(a^2+b^2))
    (s t : ℝ) :
    factor e*f^2*(s^2+t^2) ≤ ‖(s*f) • x + t • (y+z)‖^2 := by
  have a (u v : ℝ) : (u*f+v*⟪x,z⟫)^2+(v*⟪y,z⟫)^2 ≤ e^2*(u^2+v^2) := by
    have h := (project_two x y _ hx hy ho).trans (op u v)
    simpa only [inner_add_right, real_inner_smul_right, (show ⟪y,x⟫ = 0 from inner_eq_zero_symm.mp ho), ho,
      real_inner_self_eq_norm_sq, hx, one_pow, mul_zero, zero_add, mul_one] using h
  apply (relative_factor ep es a s t).trans
  have h := project_two x y ((s*f) • x + t • (y+z)) hx hy ho
  simpa only [inner_add_right, real_inner_smul_right, (show ⟪y,x⟫ = 0 from inner_eq_zero_symm.mp ho), ho,
    real_inner_self_eq_norm_sq, hx, hy, one_pow, mul_zero, zero_add, mul_one, mul_comm,
    mul_left_comm, mul_assoc] using h
end Hilbert


theorem mode_polynomial (d q s l : ℝ) (size : s^2 + q^2 = d*(1-d)) :
    (q^2-l) * ((1-d)^2 + s^2-l) - (q*s)^2 =
    l^2 - (1-d)*l + q^2*(1-d)^2 := by
  linear_combination -l*size

theorem static_square (d q s t : ℝ) (size : s^2 + q^2 = d*(1-d)) :
    (1-d-q^2) * (((1-d)*t)^2 + (s*t-q)^2) =
      ((1-d-q^2)*t-q*s)^2 + q^2*(1-d)^2 := by
  linear_combination ((1-d-q^2)*t^2 - q^2)*size

theorem first_mode_guard {d y : ℝ} (hd : 0 ≤ d) (he : d < 1)
    (hy : 1 ≤ y) :
    d^2/4 ≤ (y-Real.sqrt (1-d))^2 := by
  have a := Real.sq_sqrt (sub_nonneg.mpr he.le)
  have b : Real.sqrt (1-d) ≤ 1-d/2 := by nlinarith [sq_nonneg (Real.sqrt (1-d) - 1)]
  nlinarith [mul_nonneg (show 0 ≤ y-Real.sqrt (1-d)-d/2 by linarith)
    (show 0 ≤ y-Real.sqrt (1-d)+d/2 by linarith)]

#print axioms low_column_bound
#print axioms endpoints
#print axioms factor_positive
#print axioms factor_switch
#print axioms relative_factor
#print axioms static_factor
#print axioms torus_control
#print axioms sharp_remainder
#print axioms crossing_control
#print axioms project_two
#print axioms relative_hilbert
#print axioms mode_polynomial
#print axioms static_square
#print axioms first_mode_guard

end SmallSpectrum
