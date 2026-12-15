import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The profile is s⁻¹ plus the Hadamard logarithmic series.
The order-two coefficient v in f' may include an arbitrary constant
and a logarithm. The complete angular coefficient is independent of it. -/
namespace DensityTilt

noncomputable def angular (r a b v : ℝ) :=
  8*((a^2-2*v)+(-b-a^2+2*v)+r^2*(a^2+4*b))-8*r*a+(1:ℝ)/2

theorem massSecond (r v : ℝ) :
    angular r (1/4) (1/32) v=3/2*r^2-2*r+1/4 := by
  unfold angular;ring

theorem massFirst (r : ℝ) (hr : 1≤r) : 2-8*r^2+4*r ≤ -2 := by nlinarith

theorem total (p a b r : ℝ) :
    a+b*r+p*(3/2*r^2-2*r+1/4)=(a+p/4)+(b-2*p)*r+(3/2)*p*r^2 := by ring

theorem even (z x t a b c d r : ℝ) (ht : t^2=(r-1)/2) (hx : x^2=(r+1)/2) :
    let f := fun s : ℝ => z+a*s^2+b*s*x+c*x^2+d
    (f t + f (-t))/2=z+(a+c)*r/2+(c-a)/2+d := by
  dsimp
  rw [neg_sq,ht,hx];ring

theorem indistinguishableAtRest (p w : ℝ) :
    w+p*(3/2*1^2-2*1+1/4)=w-p/4 := by ring

theorem secondDifference (a b m v₁ v₂ v₃ : ℝ) :
    (a+5*b+m*angular 5 (1/4) (1/32) v₃) -
    2*(a+3*b+m*angular 3 (1/4) (1/32) v₂) +
    (a+b+m*angular 1 (1/4) (1/32) v₁) = 12*m := by
  rw [massSecond,massSecond,massSecond];ring

/-- Normalize the sum of mixed Hessian squares. -/
theorem flatTrace (a b s r : ℝ) :
    ((4:ℝ)*a^2+4*a*b*s+4*b^2*(s*r)^2)*2 =
     8*(a^2+s*a*b+r^2*s^2*b^2) := by ring

#print axioms massSecond
#print axioms massFirst
#print axioms total
#print axioms even
#print axioms indistinguishableAtRest
#print axioms secondDifference
#print axioms flatTrace
end DensityTilt
