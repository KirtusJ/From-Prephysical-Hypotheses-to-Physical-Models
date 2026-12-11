import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- G6 candidate ontology — givens and stipulations, partial v0.1.
   Eliminate the prior from two knowledge readings and one visibility bound. -/
namespace RecordKnowledge

theorem signed_mass (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |a - b| ≤ a + b := abs_le.mpr ⟨by linarith, by linarith⟩

/-- p is the smaller prior. m is matched record mass. The knowledge assumptions
    concern an exhaustive route-independent label reader on the same preparation. -/
theorem prior_free_bound (p q m V L H : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hm : 0 ≤ m) (total : p + q = 1) (hL : q - p ≤ L) (hL1 : L ≤ 1)
    (hVis : V^2 ≤ 4*p*q*m^2) (hRead : 2*p*m ≤ 1-H) :
    V^2 * (1-L) ≤ (1-H)^2 * (1+L) := by
  have ha : 0 ≤ 2*p*m := by positivity
  have hb : 0 ≤ 1-H := le_trans ha hRead
  have hs : (2*p*m)^2 ≤ (1-H)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hRead) (add_nonneg hb ha)]
  calc
    V^2*(1-L) ≤ (4*p*q*m^2)*(2*p) :=
      mul_le_mul hVis (by linarith) (by linarith) (by positivity)
    _ = (2*p*m)^2*(2*q) := by ring
    _ ≤ (1-H)^2*(1+L) :=
      mul_le_mul hs (by linarith) (by positivity) (sq_nonneg _)

#print axioms prior_free_bound
end RecordKnowledge
