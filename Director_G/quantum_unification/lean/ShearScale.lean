import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Scalar identities used in the two time scales. This file does not assert
existence of any quantum evolution. No occupation truncation is used here. -/
namespace ShearScale
noncomputable section

-- Gradient shift in the radial direction leaves the entire transverse
-- kinetic correction unchanged. No reordering of noncommuting factors.
theorem rotational {R : Type*} [Ring R] (x y p q : R)
    (a : ℤ) (h : x*y = y*x) :
    x*(q-a*y)-y*(p-a*x)=x*q-y*p := by
  rw [mul_sub, mul_sub, ← mul_assoc x, ← mul_assoc y,
    (Int.cast_commute a x).eq.symm, (Int.cast_commute a y).eq.symm,
    mul_assoc (a:R), mul_assoc (a:R), h]
  abel

theorem angular (x y p q s : ℝ) :
    x*(q-s*y)-y*(p-s*x)=x*q-y*p := by ring

theorem free (x y p q s : ℝ) :
    ((p-2*s*x)^2+(q-2*s*y)^2)/2 =
    (p^2+q^2)/2 -2*s*(x*p+y*q)+2*s^2*(x^2+y^2) := by ring

theorem dilation (x p t : ℝ) (ht : 0 < t) :
    (p-x/(2*t))^2/2 + x*p/(2*t) = p^2/2 + x^2/(8*t^2) := by
  field_simp
  ring

def wick2 (r A : ℝ) := r-2*A
def wick4 (r A : ℝ) := r^2-8*A*r+8*A^2
def wick6 (r A : ℝ) := r^3-18*A*r^2+72*A^2*r-48*A^3

theorem radialFour (r A : ℝ) :
    r^2 = wick4 r A + 8*A*wick2 r A + 8*A^2 := by
  unfold wick4 wick2
  ring

theorem radialSix (r A : ℝ) :
    r^3 = wick6 r A + 18*A*wick4 r A + 72*A^2*wick2 r A + 48*A^3 := by
  unfold wick6 wick4 wick2
  ring

-- Here c = 1 / length. The factor for 1 / kappa^2 has been removed.
theorem finite (r A c : ℝ) :
    c*(2/45+1/15)*(r^2-8*A^2)/2 - (2*c)^2*(r-2*A)/30 =
      (4*c/9)*(A-3*c/10)*wick2 r A + c/18*wick4 r A := by
  unfold wick2 wick4
  ring

-- The terms below are the next
-- reciprocal eigenvalue coefficients at y^3 and y^4.
theorem inverseSeries (p q : ℝ) (hp : 1/315 + (1/3)*(1/15)
    + (2/45)*(-1/3) + p = 0)
    (hq : 2/14175 + (1/3)*p + (2/45)*(1/15) + (1/315)*(-1/3) + q = 0) :
    p = -2/189 ∧ q = 1/675 := by constructor <;> linarith

theorem coefficient (K A L : ℝ) (k : 0<K) (a : 0<A) (l : 0<L) :
    (K^2/L*(2/45+1/15)/2*(8*A) - (2*K/L)^2/30)/(K^2*A) =
    4/(9*L)*(1-3/(10*L*A)) := by
  field_simp
  ring

#print axioms rotational
#print axioms angular
#print axioms free
#print axioms dilation
#print axioms radialFour
#print axioms radialSix
#print axioms finite
#print axioms inverseSeries
#print axioms coefficient
end
end ShearScale
