import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The projected metric supplies a positive two by two cometric.
In a frame where it is the identity, the trace-free second forms
are (a,b;b,-a). Their determinant is fixed by the Gauss equation. -/
namespace ShapeCircle

theorem normal {a b c u v w H J : ℝ} (h : H ≠ 0)
    (t : H*H = J*J)
    (f : H*a = J*u) (g : H*b = J*v) (k : H*c = J*w) :
    (a=u ∧ b=v ∧ c=w) ∨ (a= -u ∧ b= -v ∧ c= -w) := by
  have r : J^2 = H^2 := by simpa [sq] using t.symm
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp r with e|e
  · rw [e] at f g k
    exact Or.inl ⟨mul_left_cancel₀ h f,mul_left_cancel₀ h g,mul_left_cancel₀ h k⟩
  · rw [e,neg_mul,←mul_neg] at f g k
    exact Or.inr ⟨mul_left_cancel₀ h f,mul_left_cancel₀ h g,mul_left_cancel₀ h k⟩

theorem freeTrace {a b c d : ℝ} (h : a*d - b*c ≠ 0) {u v w : ℝ}
    (ha : u*a + 2*v*b - w*a = 0) (hc : u*c + 2*v*d - w*c = 0) :
    u = w ∧ v = 0 := by
  constructor
  · apply mul_left_cancel₀ h
    linear_combination d*ha - b*hc
  · apply mul_left_cancel₀ h
    linear_combination (a*hc - c*ha)/2

-- Principal matrix for Codazzi on a pair of orthogonal equally
-- normalized trace-free frames. Parameter derivative gives (-b,a).
theorem solve {a b r x y s t : ℝ} (h : a^2+b^2 = r)
    (l : a*x+b*y = s) (m : b*x-a*y = t) :
    r*x = a*s+b*t ∧ r*y = b*s-a*t := by
  constructor
  · linear_combination a*l + b*m - x*h
  · linear_combination b*l - a*m - y*h

-- A quadratic direction law on the unit circle is induced by a
-- trace-free linear velocity acting on the real projective line.
theorem lift (x y a b c : ℝ) :
    x*(a*x+(b/2)*y) - y*(-(b/2)*x - c*y) =
      a*x^2 + b*x*y + c*y^2 := by ring

-- A projective transformation fixing the two axes and the diagonal.
theorem fixed {a b c d : ℝ} (h : c=0) (k : b=0)
    (l : a+b = c+d) : a=d ∧ b=0 ∧ c=0 := by
  exact ⟨by linarith,k,h⟩

#print axioms normal
#print axioms freeTrace
#print axioms solve
#print axioms lift
#print axioms fixed
end ShapeCircle
