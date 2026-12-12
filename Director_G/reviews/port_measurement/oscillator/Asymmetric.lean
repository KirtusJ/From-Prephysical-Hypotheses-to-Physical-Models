import Mathlib
namespace Asymmetric
open Real MeasureTheory
noncomputable section

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}

/-- Variance identity for the tilted angular law. -/
theorem variance [IsProbabilityMeasure μ] (a : Ω → ℝ)
    (ha : Integrable a μ) (ha2 : Integrable (fun i => (a i)^2) μ) (m : ℝ)
    (hm : ∫ i, a i ∂μ = m) :
    (∫ i, (a i-m)^2 ∂μ) = (∫ i, (a i)^2 ∂μ) - m^2 := by
  have e : (fun i => (a i-m)^2) =
      fun i => (a i)^2 - 2*m * a i + m^2 := by funext i; ring
  have hz : Integrable (fun i => (a i)^2 - 2*m*a i) μ := ha2.sub (ha.const_mul (2*m))
  rw [e, integral_add hz (integrable_const (m^2)),
    integral_sub ha2 (ha.const_mul (2*m)), integral_const_mul, hm]
  simp [Measure.real]
  ring

/-- For v>2 strict log convexity of the square-tail transform
    yields strict log concavity of the likelihood ratio in x². -/
theorem concave (v b t s r x y z : ℝ) (hv : 2 < v)
    (h : z < (1-t)*x + t*y) :
    (1-t)*(b*s+(1-v/2)*x)+t*(b*r+(1-v/2)*y) <
      b*((1-t)*s+t*r)+(1-v/2)*z := by
  nlinarith only [mul_neg_of_neg_of_pos (show 1-v/2 < 0 by linarith) (sub_pos.mpr h)]

/-- Signed density difference times the test, compared to an affine secant.
    Both the zeroth and first signed moments vanish. -/
theorem secant (g t f : Ω → ℝ) (a b : ℝ)
    (hg : Integrable g μ) (ht : Integrable (fun i => g i * t i) μ)
    (hf : Integrable (fun i => g i * f i) μ) (h0 : ∫ i, g i ∂μ = 0)
    (h1 : ∫ i, g i*t i ∂μ = 0)
    (h : ∀ i, g i*(f i-(a+b*t i)) ≤ 0) :
    (∫ i, g i * f i ∂μ) ≤ 0 := by
  have w := integral_mono hf ((hg.const_mul a).add (ht.const_mul b))
    (show ∀ i, g i*f i ≤ a*g i+b*(g i*t i) from fun i => by linarith only [h i])
  simp only [Pi.add_apply, integral_add (hg.const_mul _) (ht.const_mul _),
    integral_const_mul, h0, h1, mul_zero, add_zero] at w
  exact w

/-- Odd Hermite perturbation. B is the odd T expectation, S its gain. -/
theorem witness (c s S B : ℝ) (hc : 0 < c) (hs : 0 < s)
    (circle : c^2+s^2 = 1)
    (gain : 1/(1+s) + (1-s)*B < S) :
    1+c^2*(B+S) < 2*c^2*S + s*(1+c^2*B) := by
  have pos : 0 < 1+s := by positivity
  have h : c^2*(1/(1+s)) = 1-s := by
    field_simp
    nlinarith only [circle]
  linarith only [h, mul_lt_mul_of_pos_left gain (sq_pos_of_pos hc)]

/-- Derivative of the fixed-bet log objective is strictly decreasing
    term by term on admissible factors. -/
theorem slope (x a b : ℝ) (u : 0 < 1+a*x) (v : 0 < 1+b*x) (h : a < b)
    (n : x ≠ 0) : x/(1+b*x) < x/(1+a*x) := by
  rw [div_lt_div_iff₀ v u]
  nlinarith only [mul_pos (sub_pos.mpr h) (sq_pos_of_ne_zero n)]

end
#print axioms variance
#print axioms concave
#print axioms secant
#print axioms witness
#print axioms slope
end Asymmetric
