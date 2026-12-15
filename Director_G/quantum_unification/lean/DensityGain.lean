import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Pointwise algebra of the effective detector and of the inverse for
d log Ω. The analytic existence of the data is treated in the text. -/
namespace DensityGain

theorem density (c a v p m : ℝ) (hc : 0 < c) :
    c^4*(a/c^2*v^2 + m*p^2/2) = a*(c*v)^2 + c^2*m*(c*p)^2/2 := by
  field_simp
  ring

theorem massScale (c m₀ v : ℝ) (hc : 0<c) :
    c^2*(m₀/c^2)=m₀ ∧ c*(v/c)=v := by
  constructor <;> field_simp

theorem determinant (a b c d y z : ℝ) (h : a*d-b*c ≠ 0)
    (u : y*b=z*a) (v : y*d=z*c) : y=0 := by
  have hk : y*(a*d-b*c)=0 := by
    linear_combination a*v-c*u
  exact (mul_eq_zero.mp hk).resolve_right h

/-- A single nonzero 2 by 2 minor suffices to solve the wedge system. -/
theorem injective {ι : Type} (X Y a b : ι → ℝ) (i j : ι)
    (hn : X i*Y j-X j*Y i ≠ 0)
    (hx : ∀ k l, a k*X l-a l*X k=b k*X l-b l*X k)
    (hy : ∀ k l, a k*Y l-a l*Y k=b k*Y l-b l*Y k) : a=b := by
  have hi : a i-b i=0 :=
    determinant _ _ _ _ _ (a j-b j) hn (by linarith [hx i j]) (by linarith [hy i j])
  have hp : X i ≠ 0 ∨ Y i ≠ 0 := by
    by_cases h : X i=0
    · right; intro h'
      apply hn;rw [h,h'];ring
    · exact Or.inl h
  funext k
  have hi' := sub_eq_zero.mp hi
  apply sub_eq_zero.mp
  rcases hp with g|g
  · have r := hx k i
    rw [hi'] at r
    exact (mul_eq_zero.mp (show (a k-b k)*X i=0 by linarith)).resolve_right g
  · have r := hy k i
    rw [hi'] at r
    exact (mul_eq_zero.mp (show (a k-b k)*Y i=0 by linarith)).resolve_right g

/-- If two linear functionals agree in magnitude, the measurements
split into the zero sets of their difference and their sum. -/
theorem magnitude (a b : ℝ) (h : a^2=b^2) : a=b ∨ a= -b := by
  rcases mul_eq_zero.mp (show (a-b)*(a+b)=0 by nlinarith) with g|g
  · left;linarith
  · right;linarith

theorem response (q v : ℝ) (hq : 0<q) :
    (16*(1+2*v^2/q)^2-4)/q^4 = 12/q^4+64*v^2/q^5+64*v^4/q^6 := by
  field_simp
  ring

#print axioms density
#print axioms massScale
#print axioms determinant
#print axioms injective
#print axioms magnitude
#print axioms response
end DensityGain
