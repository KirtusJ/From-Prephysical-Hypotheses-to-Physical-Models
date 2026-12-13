import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OccupiedVertex.Reversal

/-- The displayed quadratic is E|a + i*b + u*U + v*V|² for unit phases
with E U = E V = x + i*y and C = Re E[conj U * V]. -/
theorem real_contrast_range (x y C : ℝ)
    (gram : ∀ a b u v : ℝ, 0 ≤ a^2 + b^2 + u^2 + v^2 +
      2*(u+v)*(a*x+b*y) + 2*u*v*C) :
    2*(x^2+y^2)-1 ≤ C ∧ C ≤ 1 := by
  constructor
  · nlinarith only [gram (-2*x) (-2*y) 1 1]
  · linarith only [gram 0 0 1 (-1)]

/-- After rotating the mean to the real axis, use equally likely phases r±i*s.
Keeping the sign gives unit contrast. Flipping it gives the lower endpoint. -/
theorem two_phase_endpoints (r s : ℝ) (unit : r^2+s^2 = 1) :
    r*r+s*s = 1 ∧ r*r-s*s = 2*r^2-1 := by
  constructor <;> nlinarith only [unit]


/-- The exact gap in one coordinate. It vanishes only at x = 0 or x = 1. -/
private theorem coordinate_gap (x A : ℝ) (hx : x ≤ 1) (hA : 0 ≤ A)
    (hAx : A^2 = 1+x) :
    (Real.sqrt 2-1)^2*x^2 ≤ (A-1)^2 ∧
    ((Real.sqrt 2-1)^2*x^2 = (A-1)^2 → x = 0 ∨ x = 1) := by
  let r := Real.sqrt 2
  have hr : r^2 = 2 := Real.sq_sqrt (by norm_num)
  have hr1 : 1 < r := by nlinarith [Real.sqrt_nonneg 2]
  have hAr : A ≤ r := by nlinarith
  have root : (r-1)*(r+1) = 1 := by nlinarith
  have factor : (A-1)^2 - (r-1)^2*x^2 =
      (A-1)^2*(r-1)^2*(r-A)*(r+A+2) := calc
    _ = (A-1)^2*(((r-1)*(r+1))^2 - (r-1)^2*(A+1)^2) := by
      rw [root, show x = (A-1)*(A+1) by nlinarith]
      ring
    _ = _ := by ring
  have lastpos : 0 < r+A+2 := by linarith
  have nonneg := mul_nonneg (mul_nonneg (mul_nonneg (sq_nonneg (A-1))
    (sq_nonneg (r-1))) (sub_nonneg.mpr hAr)) lastpos.le
  change (r-1)^2*x^2 ≤ (A-1)^2 ∧ _
  refine ⟨by linarith only [factor, nonneg], ?_⟩
  intro equality
  change (r-1)^2*x^2 = (A-1)^2 at equality
  have zero : (A-1)^2*(r-1)^2*(r-A)*(r+A+2) = 0 := by
    linarith only [factor, equality]
  have rne : r-1 ≠ 0 := ne_of_gt (sub_pos.mpr hr1)
  simp [rne, lastpos.ne', sub_eq_zero] at zero
  obtain h | h := zero
  · left
    rw [h] at hAx
    linarith
  · right
    rw [← h] at hAx
    linarith

/-- Four-history reduction on the unit circle. Exactly the positive coordinate
axes attain the minimum, with the corresponding nonnegative square roots. -/
theorem four_history_bound (x y A B : ℝ) (circle : x^2+y^2 = 1)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hAx : A^2 = 1+x) (hBy : B^2 = 1+y) :
    (Real.sqrt 2-1)^2 ≤ (A-1)^2+(B-1)^2 ∧
    ((A-1)^2+(B-1)^2 = (Real.sqrt 2-1)^2 ↔
      (x = 1 ∧ y = 0) ∨ (x = 0 ∧ y = 1)) := by
  have hx : x ≤ 1 := by nlinarith [sq_nonneg y]
  have hy : y ≤ 1 := by nlinarith [sq_nonneg x]
  obtain ⟨ax, ex⟩ := coordinate_gap x A hx hA hAx
  obtain ⟨by', ey⟩ := coordinate_gap y B hy hB hBy
  have split : (Real.sqrt 2-1)^2*x^2 + (Real.sqrt 2-1)^2*y^2 =
      (Real.sqrt 2-1)^2 := by rw [← mul_add, circle, mul_one]
  refine ⟨by linarith only [ax, by', split], ?_, ?_⟩
  · intro same
    rcases ex (by linarith only [same, ax, by', split]) with x0 | x1 <;>
      rcases ey (by linarith only [same, ax, by', split]) with y0 | y1
    · nlinarith
    · exact Or.inr ⟨x0, y1⟩
    · exact Or.inl ⟨x1, y0⟩
    · nlinarith
  · have hr := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
    have hr0 := Real.sqrt_nonneg 2
    rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · rw [show A = Real.sqrt 2 by nlinarith, show B = 1 by nlinarith]
      ring
    · rw [show B = Real.sqrt 2 by nlinarith, show A = 1 by nlinarith]
      ring

end OccupiedVertex.Reversal
