import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Canonical Fourier truncation. The two transverse polynomials
give different contractions when the middle projection is inserted.
This is coefficient algebra, with the edge sums supplied separately. -/
namespace EdgeShift
noncomputable section

theorem matrix (x y s t : ℝ) :
    y^2*t^2+2*(x*y)*(s*t)+x^2*s^2=(x*s+y*t)^2 := by ring

-- The sum of the four contractions with one derivative on each
-- copy of H and reversed derivative indices.
theorem crossed (x y s t : ℝ) :
    (-y)*(-t) + ((2*y)*(-t)+(-x)*(2*s)) +
    ((2*x)*(-s)+(-y)*(2*t)) + (-x)*(-s) = -3*(x*s+y*t) := by ring

-- Taylor coefficient for projection before versus after inversion.
theorem split {R : Type*} [Ring R] (P A : R) :
    P*A^2*P-P*A*P*A*P=P*A*(1-P)*A*P := by
  simp only [mul_sub,sub_mul,mul_one,sq,mul_assoc]

theorem square (u v r : ℝ) :
    (u+r*v)^2-2*r*v*(u+r*v) = u^2-r^2*v^2 := by ring

theorem coefficients (a b c : ℝ) :
    a*b+c^2+a*b+4*a*b-4*c^2=6*a*b-3*c^2 := by ring

theorem scaled (x y t : ℝ) :
    (6*(3/2+x)-3*(1+y)-3*t)/72=1/12+x/12-y/24-t/24 := by ring

theorem correction : (-2/15 : ℝ)-1/12 = -13/60 := by norm_num

-- Each positive odd q includes the top j odd p on the positive side.
-- For an external label +1 the negative q branch has j-1 choices.
theorem top (k j : ℝ) :
    (k^2-(k-j)^2) + (k^2-(k-j+1)^2) =
    (2*j-1)*(2*k-j+1/2)-1/2 := by ring

theorem ratio (k j : ℝ) :
    (2*j-1)*((2*k-j+1/2)-1/2) ≤
       (2*j-1)*(2*k-j+1/2)-1/2 ↔ 1 ≤ j := by
  constructor <;> intro h <;> linarith

#print axioms matrix
#print axioms crossed
#print axioms split
#print axioms square
#print axioms coefficients
#print axioms scaled
#print axioms correction
#print axioms top
#print axioms ratio
end
end EdgeShift
