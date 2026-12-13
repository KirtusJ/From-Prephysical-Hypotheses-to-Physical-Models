import Mathlib

namespace Timing

/-- Integer representatives are 1 modulo four. A small determinant
forces identical relative signs, even for negative indices. -/
theorem relativeSign (a b c d : ℤ)
    (h : |(1+4*a)*(1+4*d)-(1+4*b)*(1+4*c)| < 4) :
    ∃ k : ℤ, a-c = b-d + 2*k := by
  have eq : (1+4*a)*(1+4*d)-(1+4*b)*(1+4*c) =
      4*((a-c)-(b-d)+4*(a*d-b*c)) := by ring
  rw [eq, abs_lt] at h
  exact ⟨-2*(a*d-b*c), by omega⟩

/-- Perturbing collinear vectors by residuals x,y gives three terms. -/
theorem wedge (a b c d x y u v : ℝ) (h : a*d=b*c) :
    (a-x)*(d-v)-(b-y)*(c-u)=
       (b*u-a*v)+(y*c-x*d)+(x*v-y*u) := by
  linear_combination h

theorem area (a b c d : ℝ) :
    (a*d-b*c)^2 ≤ (a^2+b^2)*(c^2+d^2) := by
  nlinarith [sq_nonneg (a*c+b*d)]

theorem near (x y z : ℝ) (hx : x^2 ≤ 2) (hy : y^2 ≤ 2)
    (hz : z^2 ≤ 1) : |x+y+z| < 4 := by
  have a : -3/2 < x ∧ x < 3/2 := by constructor <;> nlinarith
  have b : -3/2 < y ∧ y < 3/2 := by constructor <;> nlinarith
  rw [abs_lt]
  constructor <;> nlinarith

/-- Use pi/2 + 1 ≤ 18/7 and L ≥ 1. -/
theorem resource (e E W : ℝ) (w : e ≤ W) (pos : 0 ≤ e)
    (cost : 12*E ≤ e)
    (estimate : 1/2-E ≤ 4*W+(18/7)*Real.sqrt e) : 1/49 ≤ W := by
  by_contra! t
  have sq := Real.sq_sqrt pos
  have b : Real.sqrt e < 1/7 := by nlinarith
  linarith

/-- Odd ratio denominator N = 2k+1. These are the two fast
quadrature indices. The second slow angle is pi plus the first
when the angles are doubled. -/
theorem construction (k : ℕ) :
    (2*(2*k+1)+1)%4=3 ∧ 2*(2*k+1)+1 = 4*k+3 := by omega

/-- One Pell step preserves the norm and the parity class we need. -/
theorem pellStep (p q : ℤ) (h : p^2-2*q^2=1) (hp : p%2=1)
    (hq : q%2=0) :
    (3*p+4*q)^2-2*(2*p+3*q)^2=1 ∧
    (3*p+4*q)%2=1 ∧ (2*p+3*q)%2=0 := by
  constructor
  · linear_combination h
  · omega

theorem mismatch (p q r : ℝ) (hr : r^2=2) :
    r*p-2*q=r*(p-r*q) ∧
    (2*q-p)-r*(p-q)=-(1+r)*(p-r*q) := by
  constructor
  · linear_combination q*hr
  · linear_combination -q*hr

#print axioms pellStep
#print axioms mismatch
#print axioms relativeSign
#print axioms wedge
#print axioms area
#print axioms near
#print axioms resource
#print axioms construction
end Timing
