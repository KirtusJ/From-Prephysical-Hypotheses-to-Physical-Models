import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecificLimits.Basic

namespace RingsResonance

/- At a two-frequency resonance put t=1/n², g=n²/j² and
  1-l*t=(1-ρ_n)/(1-a).  Loss from the upper cutoff p=1
  can be kept strictly positive, without using the second
  mode's positive contribution in the comparison. -/
open Filter Topology

theorem coefficient {a d : ℝ} (hd : 0 < d) (h : 1+a < 2*d) :
    (1+a)*d < 2*d^2 := by
  nlinarith [mul_lt_mul_of_pos_right h hd]

theorem asymptotic {g l t : ℕ → ℝ} {g₀ l₀ : ℝ}
    (hg : Tendsto g atTop (𝓝 g₀)) (hl : Tendsto l atTop (𝓝 l₀))
    (ht : Tendsto t atTop (𝓝 0)) (h : l₀ < 2*g₀) :
    ∀ᶠ n in atTop, l n + g n ^ 2 * t n < 2*g n := by
  have u : Tendsto (fun n => l n + g n^2 * t n) atTop (𝓝 l₀) := by
    simpa using hl.add ((hg.pow 2).mul ht)
  have v : Tendsto (fun n => 2*g n) atTop (𝓝 (2*g₀)) :=
    tendsto_const_nhds.mul hg
  exact u.eventually_lt v h

theorem gain {l g t : ℝ} (ht : 0 < t) (h : l+g^2*t < 2*g) :
    (1-g*t)^2 < 1-l*t := by
  nlinarith [mul_lt_mul_of_pos_right h ht]

theorem choose {den r extra : ℝ} (h : den < r)
    (hd : 0 < den) (he : 0 ≤ extra) :
    ∃ p : ℝ, 0 < p ∧ p < 1 ∧ 1 < p*(r+extra)/den := by
  have hr := lt_trans hd h
  have hq := div_pos hd hr
  have ht : den/r < 1 := (div_lt_one hr).mpr h
  let p := (1+den/r)/2
  have hp : 0 < p := by unfold p; linarith
  refine ⟨p, hp, by unfold p; linarith, (lt_div_iff₀ hd).mpr ?_⟩
  have hz : den/r < p := by unfold p; linarith
  linarith [(div_lt_iff₀ hr).mp hz, mul_nonneg hp.le he]

#print axioms coefficient
#print axioms asymptotic
#print axioms gain
#print axioms choose
end RingsResonance
