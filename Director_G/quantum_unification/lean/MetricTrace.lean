import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Mean over the unit circle of the square of a quadratic form.
Off-diagonal coefficients use 2bxy. Quadratic metric jets are
[a,b,c] and [d,e,f] on the diagonal and [g,h,i] off the diagonal. -/
namespace MetricTrace
noncomputable section
def avg (a b c : ℝ) : ℝ := (3*a^2+4*b^2+2*a*c+3*c^2)/8
def flux (a b c d e f g h i : ℝ) : ℝ :=
  avg a b c + avg d e f + 2 * avg g h i

theorem component (a b c : ℝ) :
    avg a b c = (3*a+c)^2/24 + b^2/2 + c^2/3 := by
  unfold avg
  ring

theorem metricLower (a b c d e f g h i : ℝ) :
    (2*h-c-d)^2/10 ≤ flux a b c d e f g h i := by
  have h1 : avg a b c ≥ c^2/3 := by
    rw [component]
    nlinarith [sq_nonneg (3*a+c),sq_nonneg b]
  have h2 : avg d e f ≥ d^2/3 := by
    rw [show avg d e f = avg f e d by unfold avg; ring,component]
    nlinarith [sq_nonneg (3*f+d),sq_nonneg e]
  have h3 : 2*avg g h i ≥ h^2 := by
    unfold avg
    nlinarith [sq_nonneg (g+i),sq_nonneg g,sq_nonneg i]
  unfold flux
  nlinarith [sq_nonneg (c-d),sq_nonneg (c+d+3*h)]

theorem atCurvature (a b c d e f g h i : ℝ) (hk : 2*h-c-d = -1) :
    1/10 ≤ flux a b c d e f g h i := by
  have hj := metricLower a b c d e f g h i
  rw [hk] at hj
  nlinarith

theorem radial (u : ℝ) : let r := 6*u; let s := 2*u+1/3
    flux r 0 s s 0 r 0 ((r-s)/2) 0 =
      1/10 + 40*(u+1/60)^2 := by
  dsimp [flux,avg]
  ring

theorem squareCompletion (u : ℝ) :
    (6*u)^2+(2*u+1/3)^2 = 1/10 + 40*(u+1/60)^2 := by ring

-- Trace identity for the second-order coefficient in the Taylor
-- expansion of (I+E+F) + (I-E+E²-F) - 2I in dimension two.
theorem reciprocal (e g h m n : ℝ) :
    m+n+(e^2+g^2-m)+(g^2+h^2-n) = e^2+2*g^2+h^2 := by ring

-- Trace of the quadratic form after a Laplacian on a squared
-- quadratic. Linear dimension is two and Δ is Euclidean.
theorem laplacian (a b c : ℝ) :
    (12*a^2+2*(2*a*c+4*b^2))+(12*c^2+2*(2*a*c+4*b^2)) =
    32*avg a b c := by
  unfold avg
  ring

#print axioms component
#print axioms metricLower
#print axioms atCurvature
#print axioms radial
#print axioms squareCompletion
#print axioms reciprocal
#print axioms laplacian
end
end MetricTrace
