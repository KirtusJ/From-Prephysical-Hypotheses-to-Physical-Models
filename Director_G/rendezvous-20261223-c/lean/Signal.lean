import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Signal

lemma affine {a b c d x y : ℝ} (xy : x < y)
    (h : a + b*x = c + d*x) (g : a + b*y = c + d*y) :
    ∀ z : ℝ, a + b*z = c + d*z := by
  have e : (b-d)*(y-x) = 0 := by linarith
  have ed := (mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr xy.ne')
  have he : b = d := sub_eq_zero.mp ed
  subst d
  have ha : a = c := by linarith
  subst c
  exact fun _ => rfl

lemma opp {a b c d x y : ℝ} (xy : x < y)
    (h : a + b*x = -(c + d*x)) (g : a + b*y = -(c + d*y)) :
    ∀ z : ℝ, a + b*z = -(c + d*z) := by
  have e := affine (a := a) (b := b) (c := -c) (d := -d) xy (by linarith) (by linarith)
  intro t
  linarith [e t]

/-- Three distinct ties force identity, so a nontrivial comparison has at most two ties. -/
theorem threeTies {a b c d x y z : ℝ} (xy : x < y) (yz : y < z)
    (hx : |a + b*x| = |c + d*x|) (hy : |a + b*y| = |c + d*y|)
    (hz : |a + b*z| = |c + d*z|) :
    ∀ t : ℝ, |a + b*t| = |c + d*t| := by
  intro t
  apply abs_eq_abs.mpr
  rcases abs_eq_abs.mp hx with h|h
  · rcases abs_eq_abs.mp hy with i|i
    · exact Or.inl (affine xy h i t)
    rcases abs_eq_abs.mp hz with j|j
    · exact Or.inl (affine (lt_trans xy yz) h j t)
    · exact Or.inr (opp yz i j t)
  · rcases abs_eq_abs.mp hy with i|i
    · rcases abs_eq_abs.mp hz with j|j
      · exact Or.inl (affine yz i j t)
      · exact Or.inr (opp (lt_trans xy yz) h j t)
    exact Or.inr (opp xy h i t)

/-- Positivity rule for the quadratic cell coefficients, excluding the left endpoint. -/
theorem cell {a b c t : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 < c)
    (ht : 0 < t) (hu : t ≤ 1) :
    0 < a*(1-t)^2 + 2*b*t*(1-t) + c*t^2 := by
  have h1 := mul_nonneg ha (sq_nonneg (1-t))
  have h2 := mul_nonneg (mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) hb)
    ht.le) (sub_nonneg.mpr hu)
  exact add_pos_of_nonneg_of_pos (add_nonneg h1 h2) (mul_pos hc (pow_pos ht _))

#print axioms Signal.threeTies
#print axioms Signal.cell
end Signal
