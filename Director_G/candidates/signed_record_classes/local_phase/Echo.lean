import Mathlib

namespace StationEcho

/-- A numerical bound with x and y the opposite-parity component norms
    and w = sqrt (1 - y^2). Parameter b is sqrt (twice the error ceiling). -/
theorem trade (a x y w b C : ℝ) (hw : 0 ≤ w)
    (hb : 0 ≤ b) (hs : b ≤ 1/2) (unit : w^2+y^2=1)
    (budget : x^2+y^2 ≤ b^2)
    (score : 2*C ≤ 1 - a^2 - x^2 + a*y + x*w) :
    2*C ≤ 1 - b^2 + b := by
  have hxb : x ≤ b := by nlinarith [sq_nonneg y]
  have hw1 : w ≤ 1 := by nlinarith [sq_nonneg y]
  have ht : y^2 ≤ b-x := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hxb) (show 0 ≤ 1-b-x by linarith)]
  have hv : 1-y^2 ≤ w := by nlinarith
  have hgap : 1/2 - b ≤ w/2 - x := by linarith
  have hgap2 : (1/2 - b)^2 ≤ (w/2 - x)^2 :=
    pow_le_pow_left₀ (by linarith) hgap 2
  nlinarith [sq_nonneg (a-y/2)]

theorem unrestricted (a x y w C : ℝ) (unit : w^2+y^2=1)
    (score : 2*C ≤ 1 - a^2 - x^2 + a*y + x*w) : C ≤ 5/8 := by
  nlinarith [sq_nonneg (a-y/2), sq_nonneg (x-w/2)]

/-- D is completion probability at the intervention. -/
theorem return_bound (D b C : ℝ) (hD : 0 ≤ D) (hd : D ≤ 1)
    (h : 2*C ≤ 1-b^2+b) :
    (1-D)^2 + D^2 + 2*D*(1-D)*C ≤ 1 - D*(1-D)*(1-b+b^2) := by
  nlinarith [mul_le_mul_of_nonneg_left h
    (mul_nonneg hD (sub_nonneg.mpr hd))]

/-- A local output isometry with columns (c,b,0) and (0,0,1)
    has an unchanged second input and a b^2 error on the first. -/
theorem achieve (D b c : ℝ) (hc : c^2+b^2=1) :
    (1-D)^2 + D^2 + D*(1-D)*(c^2+b) = 1 - D*(1-D)*(1-b+b^2) := by
  rw [show c^2 = 1-b^2 by linarith]
  ring

#print axioms trade
#print axioms unrestricted
#print axioms return_bound
#print axioms achieve
end StationEcho
