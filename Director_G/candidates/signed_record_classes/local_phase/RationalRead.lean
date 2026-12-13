import Mathlib

namespace RationalRead
def cost (x : ℚ) : ℚ :=
  (-8*x^4-8*x^3+2*x^2+4*x+1)/(4*(1+x))

/-- The direct rational three-time construction exceeds even a
    rounded-up value of the proposed grid ceiling. -/
theorem witness : cost (327/1000) = 268832655959/663500000000 ∧
    810347/2000000 < cost (327/1000) ∧
    (40517349243164064:ℚ)/10^17 < 810347/2000000 := by
  norm_num [cost]

/-- Continuous dual majorant for the first hidden word at ratio 2/3. -/
theorem factor (u x : ℝ) (root : 24*u^4+48*u^3+22*u^2-4*u-3=0) :
    let m := -16*u^3-12*u^2+2*u+2
    m+(m-1)*(1-2*x^2)-(3*x-4*x^3)*(1-2*x^2) =
    (1-x)*(x-u)^2*(8*(x+u+1/2)^2+16*u^2+8*u-4) := by
  dsimp
  linear_combination (x-1)*root

theorem majorize (u x : ℝ) (root : 24*u^4+48*u^3+22*u^2-4*u-3=0)
    (lo : 327/1000 ≤ u) (hi : x ≤ 1) :
    let m := -16*u^3-12*u^2+2*u+2
    (3*x-4*x^3)*(1-2*x^2) ≤ m+(m-1)*(1-2*x^2) := by
  dsimp
  apply sub_nonneg.mp
  rw [factor u x root]
  have h : 0 ≤ 16*u^2+8*u-4 := by nlinarith
  exact mul_nonneg (mul_nonneg (sub_nonneg.mpr hi) (sq_nonneg _))
    (by nlinarith [sq_nonneg (x+u+1/2)])

/-- The sign and local clue are both balanced by these weights
    except for the retained first word with coefficient m. -/
theorem mixture (m c h : ℝ) (eq : h=m+(m-1)*c)
    (pos : 0 < c) :
    c/(1+c) - (1/(1+c))*c = 0 ∧
    (h+c)/(1+c)=m := by
  have d : 1+c ≠ 0 := by linarith
  constructor
  · field_simp
  · field_simp
    nlinarith

#print axioms witness
#print axioms factor
#print axioms majorize
#print axioms mixture
end RationalRead
