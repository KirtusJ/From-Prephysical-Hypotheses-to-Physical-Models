import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Topology.MetricSpace.Sequences
import Mathlib.Topology.MetricSpace.Closeds
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace CylModes

/- Uniform approximation by finite sets after number and mode truncation.
   The reductions are assumed as quantitative estimates. -/
open Filter Topology Finset

theorem resolvent (M h : ℝ) (mh : 0<M) {a c b : ℝ}
    (x : M ≤ a) (y : M ≤ b) (w : |b-a| ≤ c*h) :
    |1/a-1/b| ≤ c*h/M^2 := by
  have ha := lt_of_lt_of_le mh x
  have hb := lt_of_lt_of_le mh y
  rw [show 1/a-1/b=(b-a)/(a*b) by field_simp,abs_div,abs_of_pos (mul_pos ha hb)]
  apply (div_le_div_of_nonneg_right w (mul_pos ha hb).le).trans
  exact div_le_div_of_nonneg_left ((abs_nonneg _).trans w) (sq_pos_of_pos mh)
    (by rw [sq]; exact mul_le_mul x y mh.le ha.le)

theorem truncation {ι : Type*} (s : Finset ι) (p modes count : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (n : ℝ)
    (cut : ∀ i ∈ s, 1 ≤ modes i + count i / n) :
    ∑ i ∈ s, p i ≤ (∑ i ∈ s, p i * modes i) + (∑ i ∈ s, p i * count i)/n := by
  rw [div_eq_mul_inv, sum_mul,← sum_add_distrib]
  apply sum_le_sum
  intro i hi
  have u := mul_le_mul_of_nonneg_left (cut i hi) (hp i hi)
  simpa only [mul_one,mul_add,div_eq_mul_inv,mul_assoc] using u

variable {E : Type*} [MetricSpace E] [CompleteSpace E]

omit [CompleteSpace E] in
theorem cover (u : ℕ → E)
    (h : ∀ ε : ℝ, 0 < ε → ∃ f : Finset E, ∀ j : ℕ, ∃ v ∈ f, dist (u j) v ≤ ε) :
    TotallyBounded (Set.range u) := by
  rw [Metric.totallyBounded_iff]
  intro ε he
  obtain ⟨f,hf⟩ := h (ε/2) (half_pos he)
  refine ⟨↑f, f.finite_toSet, ?_⟩
  rintro _ ⟨j,rfl⟩
  obtain ⟨v,hv,hd⟩ := hf j
  exact Set.mem_iUnion₂.mpr ⟨v,hv,Metric.mem_ball.mpr (hd.trans_lt (half_lt_self he))⟩

theorem subsequence (u : ℕ → E)
    (h : ∀ ε : ℝ, 0 < ε → ∃ f : Finset E, ∀ j : ℕ, ∃ v ∈ f, dist (u j) v ≤ ε) :
    ∃ v : E, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Tendsto (u ∘ φ) atTop (𝓝 v) := by
  have k := isCompact_of_totallyBounded_isClosed (cover u h).closure isClosed_closure
  obtain ⟨v,_,φ,hφ,e⟩ := k.tendsto_subseq (x:=u)
      (fun j => subset_closure (Set.mem_range_self j))
  exact ⟨v,φ,hφ,e⟩

#print axioms resolvent
#print axioms truncation
#print axioms cover
#print axioms subsequence
end CylModes
