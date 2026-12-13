import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HistoryPairRead

/-- For oriented real/imaginary pairs x+iy and a+ib the ordinary and
    reversed two-atom interference contrasts separate the two products. -/
theorem imaginary_product (x y a b : ℝ) :
    (2*(x*a+y*b) - 2*(x*a-y*b))/4 = y*b := by ring

/-- One nonzero pivot determines the entire imaginary vector up to orientation. -/
theorem pivot_orientation {ι : Type*} (a b : ι → ℝ) (p : ι) (hp : a p ≠ 0)
    (cross : ∀ i, a i * a p = b i * b p) :
    b = a ∨ b = fun i => -a i := by
  have h : (b p - a p)*(b p + a p) = 0 := by nlinarith [cross p]
  rcases mul_eq_zero.mp h with h | h
  · left
    have e : b p = a p := by linarith
    funext i
    have hi := cross i
    rw [e] at hi
    exact (mul_right_cancel₀ hp hi).symm
  · right
    have e : b p = -a p := by linarith
    funext i
    have hi := cross i
    rw [e] at hi
    have hzero : (b i + a i)*a p = 0 := by nlinarith [hi]
    have hev := (mul_eq_zero.mp hzero).resolve_right hp
    linarith

theorem diagonal_test (x y : ℝ) :
    2*(x^2+y^2)=0 ↔ x=0 ∧ y=0 := by
  constructor
  · intro h
    have hx : x*x = 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
    have hy : y*y = 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
    exact ⟨(mul_eq_zero.mp hx).elim id id,(mul_eq_zero.mp hy).elim id id⟩
  · rintro ⟨rfl,rfl⟩
    ring

#print axioms pivot_orientation
#print axioms diagonal_test
end HistoryPairRead
