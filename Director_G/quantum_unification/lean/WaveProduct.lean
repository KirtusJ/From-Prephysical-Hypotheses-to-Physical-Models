import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WaveProduct

theorem move_box (t u v w : ℝ) (ht : t ≠ 0) :
    t^3 * (w/t - 2*v/t^2 + 2*u/t^3) = 2*(u - t*v + t^2*w/2) := by
  field_simp
  ring

theorem product_jet (t v w dv dw space : ℝ) :
    v*w - t*(dv*w+v*dw) + t^2*(2*dv*dw-2*space)/2 =
      (t*dv-v)*(t*dw-w)-t^2*space := by ring

theorem diagonal (j : ℝ) (h : 3 ≤ j) :
    1 - j + j*(j-1)/2 = (j-1)*(j-2)/2 ∧ 0 < (j-1)*(j-2)/2 := by
  constructor
  · ring
  exact half_pos (mul_pos (by linarith) (by linarith))

-- Rotate the spatial frequency into the first axis.
theorem split (w b t : ℝ) (lo : -b < w) (hi : w < b) (far : b < t) :
    ∃ x y : ℝ, -t < x ∧ x < t ∧ 0 < y ∧
          x^2+y^2=t^2 ∧ (b-x)^2+(-y)^2=(w-t)^2 := by
  have bp : 0 < b := by linarith
  let x := (2*t*w+b^2-w^2)/(2*b)
  have bx : 2*b*x=2*t*w+b^2-w^2 := by
    unfold x
    exact mul_div_cancel₀ _ (mul_pos (by norm_num : (0:ℝ)<2) bp).ne'
  have xp : 0 < 2*b*(t+x) := by
    have : 0 < (b+w)*(2*t+b-w) := mul_pos (by linarith) (by linarith)
    nlinarith
  have xm : 0 < 2*b*(t-x) := by
    have : 0 < (b-w)*(2*t-b-w) := mul_pos (by linarith) (by linarith)
    nlinarith
  have p := pos_of_mul_pos_right xp (by linarith : 0 ≤ 2*b)
  have m := pos_of_mul_pos_right xm (by linarith : 0 ≤ 2*b)
  have a : 0 < t^2-x^2 := by nlinarith [mul_pos p m]
  refine ⟨x,Real.sqrt (t^2-x^2),by linarith,by linarith,Real.sqrt_pos_of_pos a,?_,?_⟩
  · rw [Real.sq_sqrt a.le]
    ring
  rw [neg_sq, Real.sq_sqrt a.le]
  nlinarith

theorem low_cos (p k : ℝ) :
    Real.cos p * (2 * Real.cos (k - p)) = Real.cos k + Real.cos (k-2*p) := by
  have h := Real.cos_add (k-p) p
  have q := Real.cos_sub (k-p) p
  rw [sub_add_cancel] at h
  rw [show k-p-p=k-2*p by ring] at q
  linarith

theorem low_sin (p k : ℝ) :
    Real.cos p * (2 * Real.sin (k - p)) = Real.sin k + Real.sin (k-2*p) := by
  have h := Real.sin_add (k-p) p
  have q := Real.sin_sub (k-p) p
  rw [sub_add_cancel] at h
  rw [show k-p-p=k-2*p by ring] at q
  linarith

theorem cross (r L t w : ℝ) (carrier : L ≤ |t|) (small : |w| ≤ r) :
    L-r ≤ |w+t| := by
  have h := abs_sub (w+t) w
  rw [add_sub_cancel_left] at h
  linarith

#print axioms move_box
#print axioms product_jet
#print axioms diagonal
#print axioms split
#print axioms low_cos
#print axioms low_sin
#print axioms cross
end WaveProduct
