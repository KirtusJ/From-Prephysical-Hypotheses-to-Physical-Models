import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- First variations with a diagonal leading mixed derivative X.
Off-diagonal entries of L are skew. Observer variation is subtracted. -/
namespace DensityFusion

theorem commutator (x y l m : ℝ) (h : m= -l) :
    x*m+l*y = (y-x)*l := by rw [h];ring

theorem mixed (t a : ℝ) :
    (-1)*(-a)+a*(-3) = -2*a ∧ 1*(-t)+t*(-3) = -4*t := by
  constructor <;> ring

theorem recover (a b c d x y z w : ℝ)
    (ht : -2*a= -2*x) (h₂ : -4*c= -4*z) (h₃ : -4*d= -4*w)
    (h₁ : -4*b= -4*y) : a=x ∧ b=y ∧ c=z ∧ d=w := by
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

/-- A real symmetric difference proportional to the Lorentzian
metric has nonzero Euclidean trace unless it vanishes. -/
theorem trace (a : ℝ) (h : -a+a+a+a=0) : a=0 := by linarith

/-- Evaluation of Zᵀ S Z on the time and transverse spatial plane. -/
def value (t x a b d : ℝ) := t^2*a-2*t*x*b+x^2*d

theorem transverse (q t x a b d : ℝ) (ht : t^2=1) (hx : x^2=2) :
    (q-4*value t x a b d)+(q-4*value (-t) x a b d) -
      2*(q-4*value 0 1 a b d) = -8*(a+d) := by
  unfold value
  rw [neg_sq, ht, hx]
  ring

theorem timeCross (q t x a b d : ℝ) :
    (q-4*value t x a b d)-(q-4*value (-t) x a b d) = 16*t*x*b := by
  unfold value
  ring

theorem spaceCross (q x a b d : ℝ) (hx : 2*x^2=1) :
    (q-4*value (-x) x a b d)-(q-4*value x x a b d) = -8*b := by
  unfold value
  have h := congrArg (fun y : ℝ => y*b) hx
  dsimp at h
  linarith

theorem tensorMass (f : ℝ) :
    (2*f)^2+(-2*f)^2=8*f^2 := by ring

theorem meanScale (n m s t : ℝ) (h : n*s^2=m*t^2)
    (k : n*s^3=m*t^3) (hp : 0<m*t^2) : s=t := by
  have e : m*t^2*(s-t)=0 := by
    calc
      _ = m*t^2*s-m*t^3 := by ring
      _ = n*s^2*s-m*t^3 := by rw [h]
      _ = n*s^3-m*t^3 := by ring
      _ = 0 := sub_eq_zero.mpr k
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left hp.ne')

#print axioms commutator
#print axioms mixed
#print axioms recover
#print axioms trace
#print axioms transverse
#print axioms timeCross
#print axioms spaceCross
#print axioms tensorMass
#print axioms meanScale
end DensityFusion
