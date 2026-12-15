import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic

namespace PhaseCluster

/- Uniform lower bounds on norm retained after an energy restriction,
and their consequence for every subsequence of disjoint filters. -/
open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem spatial_budget (low high C : ℝ) (h : low ≤ (low+high)/2)
    (p : 0 < C) (w : C*high ≤ 1) : C*(low+high) ≤ 2 := by
  have v : low + high ≤ 2*high := by linarith
  nlinarith [mul_le_mul_of_nonneg_left v p.le]

theorem band_fraction (o f a b m : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hf : 0 < f) (hl : a*m ≤ o) (hu : f ≤ b*m) :
    a/b ≤ o/f := by
  apply (div_le_div_iff₀ hb hf).mpr
  nlinarith [mul_le_mul_of_nonneg_left hu ha.le,
    mul_le_mul_of_nonneg_left hl hb.le]

theorem separation (x y : E) (a : ℝ) (hx : a ≤ ‖x‖^2) (hy : a ≤ ‖y‖^2)
    (h : ⟪x,y⟫_ℝ = 0) : 2*a ≤ ‖x-y‖^2 := by
  rw [norm_sub_sq_real, h]
  linarith

theorem no_small_pair (x : ℕ → E) (a : ℝ) (ha : 0 < a)
    (h : ∀ i, a ≤ ‖x i‖^2)
    (ho : ∀ i j, i ≠ j → ⟪x i,x j⟫_ℝ = 0)
    (g : ℕ → ℕ) (hg : Function.Injective g) (n : ℕ) :
    a < ‖x (g n) - x (g (n+1))‖^2 := by
  have ne : g n ≠ g (n+1) := fun e => Nat.ne_of_lt (Nat.lt_succ_self n) (hg e)
  have hs := separation _ _ a (h _) (h _) (ho _ _ ne)
  linarith

theorem no_convergent_subsequence (x : ℕ → E) (a : ℝ) (ha : 0 < a)
    (h : ∀ i, a ≤ ‖x i‖^2)
    (ho : ∀ i j, i ≠ j → ⟪x i,x j⟫_ℝ = 0)
    (g : ℕ → ℕ) (hg : Function.Injective g) (w : E) :
    ¬ Filter.Tendsto (fun n => x (g n)) Filter.atTop (nhds w) := by
  intro hc
  have hnext := hc.comp (Filter.tendsto_add_atTop_nat 1)
  have hsmall := (hc.sub hnext).norm.pow 2
  have hzero : ‖w - w‖ ^ 2 < a := by simpa using ha
  have hp := hsmall.eventually (gt_mem_nhds hzero)
  obtain ⟨n, hn⟩ := hp.exists
  exact lt_asymm (no_small_pair x a ha h ho g hg n) hn

theorem noncharacteristic (t d b : ℝ) (hd : 0 < d) (hb : b^2 ≤ 1) :
    b^2*t^2 < t^2+d^2 := by
  nlinarith [mul_le_mul_of_nonneg_right hb (sq_nonneg t),sq_pos_of_pos hd]

#print axioms spatial_budget
#print axioms band_fraction
#print axioms separation
#print axioms no_small_pair
#print axioms no_convergent_subsequence
#print axioms noncharacteristic
end PhaseCluster
