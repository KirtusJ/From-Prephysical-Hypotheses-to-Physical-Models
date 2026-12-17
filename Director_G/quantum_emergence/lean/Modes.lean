import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp

/- Algebraic checks on compensated harmonic corrections and the
   two-mark objective. Integrations and saddle estimates are separate. -/
namespace Modes
noncomputable section

def linear (a b : ℕ) : ℝ := (a:ℝ) + b
def mode (a b : ℕ) : ℝ := (((a:ℝ) - b)^2 - linear a b) / 2
def tilt (t : ℝ) (a b : ℕ) : ℝ := (1+t)^a * (1-t)^b
def evenTilt (t : ℝ) (a b : ℕ) : ℝ := (tilt t a b + tilt (-t) a b)/2
def paid (t : ℝ) (a b : ℕ) : ℝ := (evenTilt t a b - 1)/t^2 - mode a b

def harmonic (g : ℕ → ℕ → ℝ) : Prop :=
  ∀ a b, g (a+1) b + g a (b+1) = 2*g a b

theorem linear_step (a b : ℕ) : linear (a+1) b + linear a (b+1) = 2*linear a b + 2 := by
  simp only [linear, Nat.cast_succ]
  ring

theorem mode_step : harmonic mode := by
  intro a b
  simp only [mode, linear, Nat.cast_succ]
  ring

theorem tilt_step (t : ℝ) : harmonic (tilt t) := by
  intro a b
  simp only [tilt, pow_succ]
  ring

theorem even_step (t : ℝ) : harmonic (evenTilt t) := by
  intro a b
  unfold evenTilt
  linarith [tilt_step t a b, tilt_step (-t) a b]

theorem paid_step (t : ℝ) : harmonic (paid t) := by
  intro a b
  simp only [paid, div_eq_mul_inv]
  linarith [mode_step a b, congrArg (fun y : ℝ => y * (t^2)⁻¹) (even_step t a b)]

theorem paid_zero (t : ℝ) : paid t 0 0 = 0 := by
  norm_num [paid, evenTilt, mode, linear, tilt]

theorem paid_goal (t : ℝ) (ht : 0 < t) : paid t 1 1 = 0 := by
  norm_num [paid, evenTilt, mode, linear, tilt]
  field_simp
  ring

/-- The even terms beyond order two really can change the result at
    a boundary pair without changing the selected two-mark measurement. -/
theorem paid_four (t : ℝ) (ht : 0 < t) : paid t 4 0 = t^2 := by
  norm_num [paid, evenTilt, mode, linear, tilt]
  field_simp
  ring

variable {ι : Type} [Fintype ι]

def family (r : ℝ) (t prices : ι → ℝ) (a b : ℕ) : ℝ :=
  linear a b - r * mode a b + ∑ i, prices i * paid (t i) a b

theorem family_step (r : ℝ) (t prices : ι → ℝ) (a b : ℕ) :
    family r t prices (a+1) b + family r t prices a (b+1) =
      2 * family r t prices a b + 2 := by
  have eq : (∑ i, prices i * paid (t i) (a+1) b) +
      (∑ i, prices i * paid (t i) a (b+1)) =
      2 * ∑ i, prices i * paid (t i) a b := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [← mul_add, paid_step]
    ring
  unfold family
  linarith [linear_step a b,
    congrArg (fun x : ℝ => r*x) (mode_step a b)]

theorem family_initial (r : ℝ) (t prices : ι → ℝ) :
    family r t prices 0 0 = 0 := by
  norm_num [family, paid_zero, linear, mode]

theorem family_goal (r : ℝ) (t prices : ι → ℝ) (ht : ∀ i, 0 < t i) :
    family r t prices 1 1 = 2 + r := by
  have h : ∀ i, paid (t i) 1 1 = 0 := fun i => paid_goal (t i) (ht i)
  norm_num [family, h, linear, mode]

theorem small_penalty (b c t w v : ℝ)
    (h : b*c*t^4 ≤ (v/2)*w^2) :
    1 + (c-b)*t^2 - (v/2)*w^2 ≤ (1 - b*t^2)*(1 + c*t^2) := by
  linarith

end

#print axioms linear_step
#print axioms mode_step
#print axioms tilt_step
#print axioms even_step
#print axioms paid_step
#print axioms paid_zero
#print axioms paid_goal
#print axioms paid_four
#print axioms family_step
#print axioms family_initial
#print axioms family_goal
#print axioms small_penalty

end Modes
