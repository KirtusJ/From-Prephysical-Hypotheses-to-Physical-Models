import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.Bochner.Basic

namespace SpectralPositive

open MeasureTheory

/- f, g are the real and imaginary parts of the scalar resolvent.
   The component inequality works on any finite measure space. -/
theorem component {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsFiniteMeasure μ]
    {f : α → ℝ} (hf : Integrable f μ) (hg : Integrable (fun s => f s ^ 2) μ)
    {m : ℝ} (hm : 0 < m) (h : (∫ _s, (1:ℝ) ∂μ) = m) :
    (∫ s, f s ∂μ)^2 ≤ m * ∫ s, f s ^ 2 ∂μ := by
  let u := ∫ s, f s ∂μ
  have hc := (integrable_const (μ := μ) (1:ℝ)).const_mul (u^2)
  have a := hg.const_mul (m^2)
  have b := hf.const_mul (2*m*u)
  have e : 0 ≤ ∫ s, (m^2 * f s ^ 2 - 2*m*u * f s + u^2*1) ∂μ := by
    apply integral_nonneg
    intro s
    change (0:ℝ) ≤ m^2 * f s ^ 2 - 2*m*u * f s + u^2*1
    linarith [sq_nonneg (m*f s-u)]
  have d : Integrable (fun s => m^2 * f s ^ 2 - 2*m*u * f s) μ := a.sub b
  rw [integral_add d hc, integral_sub a b, integral_const_mul, integral_const_mul,
      integral_const_mul, h] at e
  unfold u at e
  by_contra! hi
  linarith [mul_lt_mul_of_pos_left hi hm]

theorem plane {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsFiniteMeasure μ]
    {f g : α → ℝ} (hf : Integrable f μ) (hg : Integrable g μ)
    (hf2 : Integrable (fun s => f s ^ 2) μ) (hg2 : Integrable (fun s => g s ^ 2) μ)
    {m : ℝ} (hm : 0 < m) (h : (∫ _s, (1:ℝ) ∂μ) = m) :
    (∫ s, f s ∂μ)^2 + (∫ s, g s ∂μ)^2 ≤ m * ∫ s, f s ^ 2 + g s ^ 2 ∂μ := by
  rw [integral_add hf2 hg2, mul_add]
  exact add_le_add (component hf hf2 hm h) (component hg hg2 hm h)

theorem point (t y : ℝ) (hy : 0 < y) :
    -y/(t^2+y^2) =
    -y*((t/(t^2+y^2))^2 + (-y/(t^2+y^2))^2) := by
  have h : 0 < t^2+y^2 := add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_pos hy)
  field_simp
  ring

/- Put S=u+i v, argument z=x+i y, and F=S/(1-a z S). -/
theorem imagNumerator (x y u v a : ℝ) :
    v*(1-a*(x*u-y*v)) - u*(-a*(x*v+y*u)) = v+a*y*(u^2+v^2) := by
  ring

theorem negative {y a m J u v : ℝ} (hy : 0 < y) (hj : 0 < J)
    (hv : v = -y*J) (hb : u^2+v^2 ≤ m*J) (ha : a*m < 1) :
    v+a*y*(u^2+v^2) < 0 := by
  have h : a*(u^2+v^2) < J := by
    by_cases hp : 0 ≤ a
    · exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left hb hp)
        (by linarith [mul_lt_mul_of_pos_right ha hj])
    · exact lt_of_le_of_lt (mul_nonpos_of_nonpos_of_nonneg
        (le_of_not_ge hp) (add_nonneg (sq_nonneg _) (sq_nonneg _))) hj
  linarith [mul_lt_mul_of_pos_left h hy]

theorem noZero {y a u v : ℝ} (x : ℝ) (hn : v+a*y*(u^2+v^2) < 0) :
    0 < (1-a*(x*u-y*v))^2 + (-a*(x*v+y*u))^2 := by
  by_cases h : 1-a*(x*u-y*v) = 0
  · have h' : -a*(x*v+y*u) ≠ 0 := by
      intro he
      rw [← imagNumerator x, h, he] at hn
      linarith
    exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero h')
  · exact add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero h) (sq_nonneg _)

theorem signed {y a u v : ℝ} (x : ℝ) (hn : v+a*y*(u^2+v^2) < 0) :
    (v*(1-a*(x*u-y*v)) - u*(-a*(x*v+y*u))) /
      ((1-a*(x*u-y*v))^2 + (-a*(x*v+y*u))^2) < 0 := by
  rw [imagNumerator]
  exact div_neg_of_neg_of_pos hn (noZero x hn)

#print axioms component
#print axioms plane
#print axioms point
#print axioms imagNumerator
#print axioms negative
#print axioms noZero
#print axioms signed
end SpectralPositive
