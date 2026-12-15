import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace SolderCone

/- Q18.1. Scalar identities for a stipulated candidate. These do not assume a
   result about hyperbolicity, metric reconstruction or laboratory causation. -/

theorem auxiliary (h a b : ℝ) :
    (a - h*b) + h*(b - h*a) = (1-h^2)*a ∧
    (b - h*a) + h*(a - h*b) = (1-h^2)*b := by
  constructor <;> ring

theorem gap (h : ℝ) (hl : -1 < h) (hu : h < 1) : 0 < 1-h^2 := by
  have hi := mul_pos (show 0 < 1+h by linarith) (show 0 < 1-h by linarith)
  nlinarith

theorem cone (h u v t : ℝ) (hl : -1 < h) (hu : h < 1)
    (hn : h ≠ 0) (he : u ≠ 0)
    (wave : (1-h^2)*(t-v^2) = u^2) : u^2+v^2 < t := by
  have pos := gap h hl hu
  have hp := mul_pos (sq_pos_of_ne_zero hn) (sq_pos_of_ne_zero he)
  apply (mul_lt_mul_left pos).mp
  nlinarith

theorem parallel (h v t : ℝ) (hl : -1 < h) (hu : h < 1)
    (wave : (1-h^2)*(t-v^2) = 0) : t = v^2 := by
  have h1 := (gap h hl hu).ne'
  exact sub_eq_zero.mp ((mul_eq_zero.mp wave).resolve_left h1)

theorem neutral (u v t : ℝ) (wave : (1-(0:ℝ)^2)*(t-v^2) = u^2) :
    t = u^2+v^2 := by
  linarith

theorem radiusRatio : (1-(1/2:ℝ)^2) * (4/3) = 1 ∧
    (1-(1/2:ℝ)^2) * (11/10)^2 < 1 ∧ 1 < (11/10:ℝ)^2 := by
  norm_num

theorem reducedScalar (m h q lap p x d c : ℝ)
    (mass : (1-h^2)*m*x = -lap-h*q*p)
    (velocity : c = p+x) (momentum : d = -m*c) :
    (1-h^2)*(d+m*p) - lap-h*q*p = 0 := by
  rw [momentum,velocity]
  linear_combination -mass

theorem magneticFloor (q h : ℝ) (hl : -1 < h) (hu : h < 1) :
    h*q ≤ |q| := by
  rcases le_total q 0 with hq | hq
  · rw [abs_of_nonpos hq]
    nlinarith
  · rw [abs_of_nonneg hq]
    nlinarith

#print axioms auxiliary
#print axioms gap
#print axioms cone
#print axioms parallel
#print axioms neutral
#print axioms radiusRatio
#print axioms reducedScalar
#print axioms magneticFloor
end SolderCone
