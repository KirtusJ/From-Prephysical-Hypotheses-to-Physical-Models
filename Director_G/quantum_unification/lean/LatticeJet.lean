import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! Coefficient checks in normal coordinates on a hyperbolic plane.
The two jets match the cosine law through total degree six. -/
namespace LatticeJet

def d (p q r : ℝ) := p+q-2*r
def f (p q r : ℝ) := p*q-r^2
noncomputable def b (p q r : ℝ) := f p q r / 3
noncomputable def c (p q r : ℝ) := -(p+q-4*r)*f p q r / 45

theorem fourth (p q r : ℝ) :
    b p q r / 2 + d p q r ^ 2 / 24 =
    (p^2+q^2)/24 + p*q/4 - r*(p+q)/6 := by
  unfold b f d
  ring

theorem sixth (p q r : ℝ) :
    c p q r / 2 + d p q r * b p q r / 12 + d p q r ^ 3 / 720 =
    (p^3+q^3)/720 + p*q*(p+q)/48 - r*((p^2+q^2)/120+p*q/36) := by
  unfold c b f d
  ring

-- Endpoints y−aX/2 and y+aX/2, invariants s=|y|², u=y·X, v=|X|².
theorem midpoint (a s u v : ℝ) :
    let p := s-a*u+a^2*v/4
    let q := s+a*u+a^2*v/4
    let r := s-a^2*v/4
    d p q r = a^2*v ∧ b p q r = a^2*(s*v-u^2)/3 ∧
      c p q r = a^2*(2*s-3*a^2*v/2)*(s*v-u^2)/45 := by
  dsimp only [c,b,f,d]
  exact ⟨by ring,by ring,by ring⟩

-- Sum of the two squared endpoint norms minus twice the midpoint norm.
theorem midpointLoss (a s u v : ℝ) :
    ((s-a*u+a^2*v/4)+(s+a*u+a^2*v/4))/2-s = a^2*v/4 := by ring

-- Average in the derivative direction in two components,
-- using E X_i²=B, E X_i⁴=3B² for independent centered Gaussians.
theorem sixthHeat (a s B : ℝ) :
    2*s*(s*B)-3*a^2/2*(s*(3*B^2+B^2)) =
    2*B*s^2 - 6*a^2*B^2*s := by ring

-- Here the last leg is expressed as a Wick square of the midpoint.
theorem midpointQuadratic (a A B : ℝ) :
    2*B*(8*(A-a^2*B/4))-6*a^2*B^2 = 16*A*B-10*a^2*B^2 := by ring

theorem volumeResidual (X Y : ℝ) :
    (-(10:ℝ)*X/45-4*Y/15)/2 - 4*Y/120 = -X/9-Y/6 := by ring

#print axioms fourth
#print axioms sixth
#print axioms midpoint
#print axioms midpointLoss
#print axioms sixthHeat
#print axioms midpointQuadratic
#print axioms volumeResidual
end LatticeJet
