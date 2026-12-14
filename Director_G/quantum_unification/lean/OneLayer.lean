import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Realification of the joint output of any isometric readout.
   g, r are the two output rows for the input vacuum.
   h, k are the rows for the first excited input.
   y and z denote the raised g and lowered k. -/
namespace OneLayer
open scoped RealInnerProductSpace
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {N : ℝ} {g r h k y z : E}

structure Rows (N : ℝ) (g r h k y z : E) : Prop where
  budget : 0 ≤ N
  ground : ‖g‖^2 + ‖r‖^2 = 1
  excited : ‖h‖^2 + ‖k‖^2 = 1
  raised : ‖y‖^2 ≤ N+1
  lowered : ‖z‖^2 ≤ N+1
  coupling : ⟪h,y⟫ + ⟪r,z⟫ = 1

theorem response (c : Rows N g r h k y z) :
    |⟪g,k⟫| ≤ ‖k‖ := by
  have b : ‖g‖ ≤ 1 := by nlinarith [c.ground,sq_nonneg ‖r‖]
  exact (abs_real_inner_le_norm g k).trans (mul_le_of_le_one_left (norm_nonneg k) b)

theorem leakage (c : Rows N g r h k y z) :
    1 - ‖r‖ * Real.sqrt (N+1) ≤ ⟪h,y⟫ := by
  have e := (real_inner_le_norm r z).trans
    (mul_le_mul_of_nonneg_left (Real.le_sqrt_of_sq_le c.lowered) (norm_nonneg r))
  linarith [c.coupling]

theorem residual (c : Rows N g r h k y z) :
    (N+1)*‖h - (1/(N+1)) • y‖^2 + (N+1)*⟪g,k⟫^2 ≤
       N + 2*‖r‖*Real.sqrt (N+1) := by
  have n := c.budget
  have np : 0 < N+1 := by positivity
  have b : ⟪g,k⟫^2 ≤ ‖k‖^2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) (response c) 2
  have i : ‖h‖^2 + ⟪g,k⟫^2 ≤ 1 := by linarith [c.excited]
  rw [norm_sub_sq_real, real_inner_smul_right, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  have id : (N+1)*(‖h‖^2-2*(1/(N+1)*⟪h,y⟫)+(1/(N+1))^2*‖y‖^2)
      +(N+1)*⟪g,k⟫^2 =
      (N+1)*(‖h‖^2+⟪g,k⟫^2)-2*⟪h,y⟫+‖y‖^2/(N+1) := by
    field_simp
    ring
  rw [id]
  have yb : ‖y‖^2/(N+1) ≤ 1 := (div_le_one np).mpr c.raised
  linarith [leakage c,mul_le_mul_of_nonneg_left i np.le]

theorem exact_ceiling (c : Rows N g r h k y z) (hr : r = 0) :
    ⟪g,k⟫^2 ≤ N/(N+1) := by
  have j := residual c
  have n := c.budget
  have np : 0 < N+1 := by positivity
  rw [hr, norm_zero,mul_zero,zero_mul,add_zero] at j
  rw [le_div_iff₀ np]
  linarith [mul_nonneg np.le (sq_nonneg ‖h - (1/(N+1)) • y‖)]

theorem rigidity (c : Rows N g r h k y z) (hr : r = 0)
    (hs : ⟪g,k⟫^2 = N/(N+1)) :
    h = (1/(N+1)) • y := by
  have j := residual c
  have n := c.budget
  have np : 0 < N+1 := by positivity
  rw [hr,norm_zero,mul_zero,zero_mul,add_zero,hs,mul_div_cancel₀ _ np.ne'] at j
  have e : ‖h - (1/(N+1)) • y‖^2 ≤ 0 :=
    le_of_mul_le_mul_left (by linarith) np
  exact sub_eq_zero.mp (norm_eq_zero.mp (by nlinarith [norm_nonneg (h - (1/(N+1)) • y)]))

#print axioms response
#print axioms leakage
#print axioms residual
#print axioms exact_ceiling
#print axioms rigidity
end OneLayer
