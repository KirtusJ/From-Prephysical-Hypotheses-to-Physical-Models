import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue

namespace MotionGap

/- A transformation usable without ever dividing by the moving energy.
   t is wave time, a' is the nonnegative rate bound. -/
open Real

theorem scale {f a : ℝ → ℝ} {x y z : ℝ}
    (hf : HasDerivAt f y x) (ha : HasDerivAt a z x) :
    HasDerivAt (fun t => exp (a t) * f t)
      (exp (a x) * (y + z*f x)) x := by
  convert ha.exp.mul hf using 1
  ring

theorem lower {f a : ℝ → ℝ} {u v : ℝ} (huv : u ≤ v)
    (h : ∀ x ∈ Set.Icc u v, ∃ y z : ℝ, HasDerivAt f y x ∧
      HasDerivAt a z x ∧ 0 ≤ y+z*f x) :
    exp (a u) * f u ≤ exp (a v) * f v := by
  let g := fun x => exp (a x) * f x
  have pos : ∀ x ∈ Set.Icc u v, ∃ k : ℝ, HasDerivAt g k x ∧ 0 ≤ k := by
    intro x hx
    obtain ⟨y,z,hf,ha,hp⟩ := h x hx
    exact ⟨_, scale hf ha, mul_nonneg (exp_pos _).le hp⟩
  have m : MonotoneOn g (Set.Icc u v) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc _ _)
    · intro x hx
      obtain ⟨k,hk,_⟩ := pos x hx
      exact hk.continuousAt.continuousWithinAt
    · intro x hx
      obtain ⟨k,hk,_⟩ := pos x (interior_subset hx)
      exact hk.differentiableAt.differentiableWithinAt
    · intro x hx
      obtain ⟨k,hk,hp⟩ := pos x (interior_subset hx)
      rwa [hk.deriv]
  exact m (Set.left_mem_Icc.mpr huv) (Set.right_mem_Icc.mpr huv) huv

theorem clearance {f a : ℝ → ℝ} {u v L B : ℝ} (huv : u ≤ v)
    (h : ∀ x ∈ Set.Icc u v, ∃ y z : ℝ, HasDerivAt f y x ∧
      HasDerivAt a z x ∧ 0 ≤ y+z*f x)
    (hp : 0 < f u) (hB : 0 < B) (hcap : f v ≤ B*L) :
    0 < L := by
  have p := lt_of_lt_of_le (mul_pos (exp_pos _) hp) (lower huv h)
  by_contra! hn
  exact (not_le.mpr p)
    (mul_nonpos_of_nonneg_of_nonpos (exp_pos _).le
      (hcap.trans (mul_nonpos_of_nonneg_of_nonpos hB.le hn)))

#print axioms scale
#print axioms lower
#print axioms clearance
end MotionGap
