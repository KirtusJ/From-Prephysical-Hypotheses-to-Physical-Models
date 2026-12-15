import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace MotionNull

/- Plus and minus components on future timelike vectors. -/
theorem split {x y a b X Y : ℝ} (hy : Y ≠ 0)
    (h1 : a*b=x*y) (h2 : (X-a)*(Y-b)=(X-x)*(Y-y)) :
    a=x ∨ a=X*y/Y := by
  have h : a*Y+b*X=x*Y+y*X := by nlinarith
  have eq : (a-x)*(a*Y-X*y)=0 := by
    linear_combination a*h - X*h1
  rcases mul_eq_zero.mp eq with h0|h0
  · exact Or.inl (sub_eq_zero.mp h0)
  · exact Or.inr ((eq_div_iff hy).mpr (sub_eq_zero.mp h0))

theorem reflected {x y X Y : ℝ} (hx : X ≠ 0) (hy : Y ≠ 0) :
    (X*y/Y)*(Y*x/X)=x*y ∧
    (X-X*y/Y)*(Y-Y*x/X)=(X-x)*(Y-y) := by
  constructor <;> field_simp <;> ring

theorem orientation {x y X Y : ℝ} (hx : X ≠ 0) (hy : Y ≠ 0) :
    (X*y/Y)*(Y-Y*x/X)-(Y*x/X)*(X-X*y/Y)=
      -(x*(Y-y)-y*(X-x)) := by
  field_simp
  ring

theorem positive {x y X Y : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hu : x<X) (hv : y<Y) : 0 < X*y/Y ∧ X*y/Y < X := by
  have hh := hx.trans hu
  have hk := hy.trans hv
  refine ⟨div_pos (mul_pos hh hy) hk, (div_lt_iff₀ hk).mpr ?_⟩
  exact mul_lt_mul_of_pos_left hv hh

theorem nontrivial {x y X Y : ℝ} (hy : Y ≠ 0)
    (ht : x*(Y-y)-y*(X-x) ≠ 0) : X*y/Y ≠ x := by
  intro h
  apply ht
  have z := (div_eq_iff hy).mp h
  nlinarith

theorem determinant (x y u v : ℝ) :
    ((x+u)*(y+v)-x*y-u*v)^2-4*(x*y)*(u*v)=(x*v-y*u)^2 := by ring

#print axioms split
#print axioms reflected
#print axioms orientation
#print axioms positive
#print axioms nontrivial
#print axioms determinant
end MotionNull
