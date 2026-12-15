import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace CylTail

/- From the log-tail sum on dyadic samples to the growth exponent
   of a clipped metric mean. The Fourier gap theorem is not assumed
   inside these real-variable estimates. -/
open Filter Topology Real

theorem remove_min (u : ℕ → ℝ) (c : ℝ) (hc : 0 < c)
    (h : Summable (fun n => min c (u n))) :
    ∀ᶠ n in atTop, min c (u n) = u n := by
  have hm := h.tendsto_atTop_zero.eventually (gt_mem_nhds hc)
  filter_upwards [hm] with n hn
  change min c (u n) < c at hn
  exact min_eq_right (le_of_not_ge (fun hg => (ne_of_lt hn) (min_eq_left hg)))

theorem tends (u : ℕ → ℝ) (c : ℝ) (hc : 0 < c)
    (h : Summable (fun n => min c (u n))) : Tendsto u atTop (𝓝 0) :=
  h.tendsto_atTop_zero.congr' (remove_min u c hc h)

theorem dyadic (x y a h : ℝ) (hy : 0<y) (ha : 0≤a)
    (hx : y≤x) (hi : h≤a) : h/x ≤ 2*(a/(2*y)) := by
  rw [show 2*(a/(2*y))=a/y by ring]
  exact (div_le_div_of_nonneg_right hi (hy.trans_le hx).le).trans
    (div_le_div_of_nonneg_left ha hy hx)

theorem tail (x eps p : ℝ) (h : 0<p) (hp : -log p < eps*x) :
    exp (-eps*x) < p := by
  rw [← Real.lt_log_iff_exp_lt h]
  linarith

theorem clip (R p value : ℝ) (hR : 1<R) (hp : 0<p)
    (lo : R*p≤value) (hi : value≤R) :
    1 + log p / log R ≤ log value / log R ∧ log value / log R ≤ 1 := by
  have h1 := log_pos hR
  have h2 : 0<R := lt_trans zero_lt_one hR
  have h3 := log_le_log (mul_pos h2 hp) lo
  rw [log_mul h2.ne' hp.ne'] at h3
  have h4 := log_le_log (lt_of_lt_of_le (mul_pos h2 hp) lo) hi
  constructor
  · rw [le_div_iff₀ h1,add_mul,div_mul_cancel₀ _ h1.ne',one_mul]
    exact h3
  · rw [div_le_iff₀ h1,one_mul]
    exact h4

theorem limit (loss value : ℕ → ℝ) (hl : Tendsto loss atTop (𝓝 0))
    (h : ∀ᶠ n in atTop, 1+loss n ≤ value n ∧ value n ≤ 1) :
    Tendsto value atTop (𝓝 1) := by
  have h1 : Tendsto (fun n => 1+loss n) atTop (𝓝 1) := by
    simpa using hl.const_add 1
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' h1 tendsto_const_nhds
    (h.mono fun _ hn => hn.1) (h.mono fun _ hn => hn.2)

#print axioms remove_min
#print axioms tends
#print axioms dyadic
#print axioms tail
#print axioms clip
#print axioms limit
end CylTail
