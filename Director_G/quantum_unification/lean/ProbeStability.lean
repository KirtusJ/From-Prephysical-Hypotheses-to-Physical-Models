import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace ProbeStability
variable {X E : Type*} [MetricSpace X] [NormedAddCommGroup E] {l e : ℝ}

theorem perturb (J R : X → E)
    (low : ∀ x y, l * dist x y ≤ ‖J x - J y‖)
    (hi : ∀ x y, ‖R x - R y‖ ≤ e * dist x y) (x y : X) :
    (l-e) * dist x y ≤ ‖(J x + R x) - (J y + R y)‖ := by
  have h := norm_add_le ((J x + R x) - (J y + R y)) (R y - R x)
  rw [show (J x + R x) - (J y + R y) + (R y - R x) = J x - J y by abel,
      norm_sub_rev (R y)] at h
  rw [sub_mul]
  linarith [low x y, hi x y]

theorem unique (F : X → E) (hl : 0 < l)
    (low : ∀ x y, l * dist x y ≤ ‖F x - F y‖) :
    Function.Injective F := by
  intro x y h
  have a := low x y
  rw [h,sub_self,norm_zero] at a
  exact dist_eq_zero.mp (le_antisymm (nonpos_of_mul_nonpos_right a hl) dist_nonneg)

theorem recovery (F : X → E) (hl : 0 < l)
    (low : ∀ x y, l * dist x y ≤ ‖F x - F y‖)
    (x y : X) (obs : E) (error : ‖F x - obs‖ ≤ e)
    (fit : ‖F y - obs‖ ≤ ‖F x - obs‖) : dist x y ≤ 2 * e / l := by
  rw [le_div_iff₀ hl,mul_comm]
  have h := dist_triangle (F x) obs (F y)
  rw [dist_comm obs,dist_eq_norm,dist_eq_norm,dist_eq_norm] at h
  linarith [low x y]

open Finset in
theorem bank {S T : Type*} [DecidableEq T] (sites : Finset S) (directions : Finset T)
    (bad : S → Finset T) (small : ∀ i ∈ sites, (bad i).card ≤ 3)
    (many : sites.card * 3 < directions.card) :
    ∃ n ∈ directions, ∀ i ∈ sites, n ∉ bad i := by
  have h : (sites.biUnion bad).card ≤ sites.card * 3 := by
    refine (card_biUnion_le).trans ?_
    exact (sum_le_sum small).trans (by simp)
  by_contra! no
  have sub : directions ⊆ sites.biUnion bad := by
    intro n hn
    exact mem_biUnion.mpr (no n hn)
  exact (not_le.mpr (h.trans_lt many)) (card_le_card sub)

#print axioms perturb
#print axioms unique
#print axioms recovery
#print axioms bank
end ProbeStability
