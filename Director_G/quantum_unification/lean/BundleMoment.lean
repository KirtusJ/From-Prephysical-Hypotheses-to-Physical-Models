import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace BundleMoment

/- Moment equations in the chosen eight row basis. -/
theorem obstruction (a b c d t : ℝ) :
    (-1)*((-2)*(a)+
      (0)*(b)+
      (1)*(c)+
      (1)*(d)+
      (0)*t)+
      (2)*((0)*(a)+
      (-1)*(b)+
      (0)*(c)+
      (1)*(d)+
      (-8)*t)+
      (0)*((1)*(a)+
      (0)*(b)+
      (1)*(c)+
      (-2)*(d)+
      (0)*t)+
      (-1)*((1)*(a)+
      (1)*(b)+
      (-2)*(c)+
      (0)*(d)+
      (8)*t)+
      (0)*((-2)*(a)+
      (-2)*(b)+
      (2)*(c)+
      (2)*(d)+
      (16)*t)+
      (1)*((0)*(a)+
      (2)*(b)+
      (-1)*(c)+
      (-1)*(d)+
      (-16)*t)+
      (-1)*((1)*(a)+
      (-1)*(b)+
      (0)*(c)+
      (0)*(d)+
      (8)*t)+
      (0)*((1)*(a)+
      (1)*(b)+
      (-1)*(c)+
      (-1)*(d)+
      (-8)*t) = -48*t := by ring

noncomputable def residual (a b c d t : ℝ) : ℝ :=
    ((-2)*(a)+(0)*(b)+(1)*(c)+(1)*(d)+(0)*t)^2+
       ((0)*(a)+(-1)*(b)+(0)*(c)+(1)*(d)+(-8)*t)^2+
       ((1)*(a)+(0)*(b)+(1)*(c)+(-2)*(d)+(0)*t)^2+
       ((1)*(a)+(1)*(b)+(-2)*(c)+(0)*(d)+(8)*t)^2+
       ((-2)*(a)+(-2)*(b)+(2)*(c)+(2)*(d)+(16)*t)^2+
       ((0)*(a)+(2)*(b)+(-1)*(c)+(-1)*(d)+(-16)*t)^2+
       ((1)*(a)+(-1)*(b)+(0)*(c)+(0)*(d)+(8)*t)^2+
       ((1)*(a)+(1)*(b)+(-1)*(c)+(-1)*(d)+(-8)*t)^2

theorem projection (a b c d t : ℝ) :
    residual a b c d t =
      7008/17*t^2 + residual (a-10*t/17) (b-112*t/17) (c-34*t/17) d 0 := by
  unfold residual
  ring

theorem residual_nonneg (a b c d t : ℝ) : 0≤residual a b c d t := by
  unfold residual
  positivity

theorem lower (a b c d t : ℝ) : 7008/17*t^2 ≤ residual a b c d t := by
  rw [projection]
  exact le_add_of_nonneg_right (residual_nonneg _ _ _ _ _)

theorem attains (x t : ℝ) :
    residual (x+10*t/17) (x+112*t/17) (x+34*t/17) x t = 7008/17*t^2 := by
  unfold residual
  ring

theorem nonzero (a b c d t : ℝ) (ht : t≠0) : 0<residual a b c d t := by
  have hw : 0 < (7008:ℝ)/17*t^2 := by positivity
  exact lt_of_lt_of_le hw (lower a b c d t)

theorem offdiag (a b c d : ℝ) (h₁ : b+c+d=0) (h₂ : a+c+d=0)
    (h₃ : a+b+d=0) (h₄ : a+b+c=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

#print axioms obstruction
#print axioms projection
#print axioms residual_nonneg
#print axioms lower
#print axioms attains
#print axioms nonzero
#print axioms offdiag
end BundleMoment
