import Mathlib

namespace LostStation

/-- Rotation parameters x,y with p = L (x²-y²) and z = L x y.
    L is the trace norm of the compressed clock matrix [[p,z],[z,0]]. -/
theorem scale (x y L : ℝ) (s : x^2+y^2=1) :
    (L*(x^2-y^2))^2 + 4*(L*x*y)^2 = L^2 := by
  calc
    _ = L^2*(x^2+y^2)^2 := by ring
    _ = L^2 := by rw [s]; ring

/-- Two necessary inequalities for a symmetric contraction [[a,c],[c,d]]
    tested along (x,y) and its perpendicular. They suffice for the upper bound. -/
theorem upper (x y L a c d : ℝ) (s : x^2+y^2=1) (pos : 0 ≤ L)
    (plus : a*x^2+2*c*x*y+d*y^2 ≤ 1)
    (minus : -1 ≤ a*y^2-2*c*x*y+d*x^2) :
    L*(x^2-y^2)*a + 2*(L*x*y)*c ≤ L := by
  have h₁ := mul_le_mul_of_nonneg_left plus (mul_nonneg pos (sq_nonneg x))
  have h₂ := mul_le_mul_of_nonneg_left minus (mul_nonneg pos (sq_nonneg y))
  calc
    _ = L*x^2*(a*x^2+2*c*x*y+d*y^2) - L*y^2*(a*y^2-2*c*x*y+d*x^2) := by
      linear_combination -(L*(x^2-y^2)*a + 2*(L*x*y)*c)*s
    _ ≤ L*x^2*1 - L*y^2*(-1) := sub_le_sub h₁ h₂
    _ = L := by linear_combination L*s

/-- The proposed sign observable is an orthogonal reflection with this score. -/
theorem attainable (x y L : ℝ) (s : x^2+y^2=1) :
    let a := x^2-y^2
    let c := 2*x*y
    (∀ r t : ℝ, (a*r+c*t)^2 + (c*r-a*t)^2 = r^2+t^2) ∧
    L*(x^2-y^2)*a + 2*(L*x*y)*c = L := by
  dsimp only
  have h : (x^2-y^2)^2 + (2*x*y)^2 = 1 := by
    linear_combination (x^2+y^2+1)*s
  constructor
  · intro r t
    linear_combination (r^2+t^2)*h
  · linear_combination L*h

theorem access (p h L : ℝ) (hp : 0 ≤ p) (hh : 0 ≤ h) (hL : 0 ≤ L)
    (bound : 4*h ≤ 1-p) (norm : L^2 = p^2 + 4*p*h) :
    p ≤ L ∧ L^2 ≤ p := by
  constructor
  · nlinarith [mul_nonneg hp hh]
  · nlinarith [mul_le_mul_of_nonneg_left bound hp]

theorem oneMissing (p h L : ℝ) (hL : 0 ≤ L)
    (one : 4*h = 1-p) (norm : L^2 = p^2 + 4*p*h) :
    L = Real.sqrt p := by
  have sq : L^2 = p := by nlinarith [congrArg (fun a => p*a) one]
  rw [← sq, Real.sqrt_sq hL]

#print axioms scale
#print axioms upper
#print axioms attainable
#print axioms access
#print axioms oneMissing
end LostStation
