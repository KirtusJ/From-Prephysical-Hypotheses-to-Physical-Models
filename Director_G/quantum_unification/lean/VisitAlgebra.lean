import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Odd-parity partial transpose and the asymmetric five-visit schedule.
x,y in the first two statements are the two single-flip coherences.
h = exp(4C), u = sin²(2Θ). Use h times the determinant. -/
namespace VisitAlgebra

def scaled (x y h u e : ℝ) :=
  (1+e*x*y*h)*(h+e*x*y) - h*(x^2+y^2+2*e*x*y*(1-2*u))

theorem parity (x y h u e : ℝ) (he : e^2 = 1) :
    scaled x y h u e = h*(1-x^2)*(1-y^2) + e*x*y*((h-1)^2+4*h*u) := by
  unfold scaled
  linear_combination x^2*y^2*h*he

theorem odd (x y h u : ℝ) :
    scaled x y h u (-1) < 0 ↔ h*(1-x^2)*(1-y^2) < x*y*((h-1)^2+4*h*u) := by
  rw [parity _ _ _ _ _ (by norm_num)]
  constructor <;> intro hf <;> linarith

-- Primitive endpoints, twice the first moments and the product
-- integral from trapezoids on the two legs of the first triangle.
def firstF (x y : ℝ) := (x+y)^2-x^2-((x+2*y)^2-(x+y)^2)
def firstP (x y z : ℝ) :=
  x^2-((x+2*y+z)^2-(x+2*y)^2)+((2*y+2*z)^2-(x+2*y+z)^2)

theorem widths {y z : ℝ} (hy : 0 < y) (hz : 0 < z) :
    0 < z^2/(2*(z+y)) ∧ z^2/(2*(z+y)) < z := by
  refine ⟨by positivity, (div_lt_iff₀ (by positivity : 0 < 2*(z+y))).mpr ?_⟩
  nlinarith [mul_pos hy hz]

theorem moments (x y z : ℝ) (h : 2*x*(z+y)=z^2) :
    x-z+(z-x)=0 ∧ y-y=0 ∧ firstF x y = -2*y^2 ∧ firstP x y z = 0 ∧
    y*(0+x*y)/2+y*(x*y+0)/2=x*y^2 := by
  unfold firstF firstP
  refine ⟨by ring, by ring, by ring, ?_, by ring⟩
  linear_combination -2*h

theorem forced (x y z : ℝ) (h : 0 < z+y) :
    firstP x y z = 0 ↔ x = z^2/(2*(z+y)) := by
  rw [eq_div_iff (by positivity : 2*(z+y) ≠ 0)]
  unfold firstP
  constructor <;> intro hf
  · linear_combination -hf/2
  · linear_combination -2*hf

theorem scaling {t : ℝ} (ht : 0 < t) :
    2*((t^2)^2 / (2*(t^2+t^3)))*(t^3)^2 = t^8/(1+t) := by
  field_simp
  ring

#print axioms parity
#print axioms odd
#print axioms widths
#print axioms moments
#print axioms forced
#print axioms scaling
end VisitAlgebra
