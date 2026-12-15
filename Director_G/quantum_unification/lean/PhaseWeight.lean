import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PhaseWeight

/- Finite-measure quadratures of the weight transfer and division step.
The identities act on real tests. Density and the existence of an infinite
space of annihilators are separate analytic statements. -/
open Finset

variable {ι : Type*} (s : Finset ι) (w h b b0 m : ι → ℝ)

theorem divided_identity (x v u r y : ℝ) :
    v/(1+x^2)*u = v*((u-r*y)/(1+x^2)) + r*(v/(1+x^2)*y) := by
  ring

theorem divide_annihilator (r : ℝ)
    (hz : ∑ i ∈ s, w i * h i * ((b i-r*b0 i)/(1+(m i)^2)) = 0)
    (hp : ∑ i ∈ s, w i * h i/(1+(m i)^2)*b0 i = 0) :
    ∑ i ∈ s, w i * (h i/(1+(m i)^2)) * b i = 0 := by
  calc
    _ = ∑ i ∈ s, (w i * h i * ((b i-r*b0 i)/(1+(m i)^2))
        + r*(w i*h i/(1+(m i)^2)*b0 i)) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = 0 := by rw [sum_add_distrib, ← mul_sum, hp,hz]; ring

theorem zero_safe (w h b m : ℝ) (hw : w=0 → m=0) (n : ℕ) (hn : n≠0) :
    w * (m^n*h/w) * b = h*(m^n*b) := by
  by_cases z : w=0
  · rw [hw z, zero_pow hn, z]
    ring
  field_simp
  ring

theorem multiply_annihilator (n : ℕ) (hn : n≠0)
    (hw : ∀ i ∈ s, w i=0 → m i=0)
    (hb : ∑ i ∈ s, h i * ((m i)^n * b i) = 0) :
    ∑ i ∈ s, w i * ((m i)^n*h i/w i) * b i = 0 := by
  refine Eq.trans ?_ hb
  exact sum_congr rfl (fun i hi => zero_safe _ _ _ _ (hw i hi) n hn)

theorem zero_weight_bound (m k : ℝ) (hp : 0 ≤ m) :
    k^2 + m^2 ≤ (1+k^2)*(1+m)^2 := by
  nlinarith [mul_nonneg (sq_nonneg k) hp, sq_nonneg (k*m)]

#print axioms divided_identity
#print axioms divide_annihilator
#print axioms zero_safe
#print axioms multiply_annihilator
#print axioms zero_weight_bound
end PhaseWeight
