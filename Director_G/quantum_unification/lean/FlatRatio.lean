import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.LinearCombination

namespace FlatRatio

open Real Set

private theorem rises {f g : ℝ → ℝ}
    (d : ∀ x, HasDerivAt f (g x) x)
    (p : ∀ x, 0 < x → 0 < g x) (z : f 0 = 0)
    {x : ℝ} (hx : 0 < x) : 0 < f x := by
  have hf : StrictMonoOn f (Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici 0)
    · exact (continuous_iff_continuousAt.mpr fun t => (d t).continuousAt).continuousOn
    · intro t ht
      rw [interior_Ici] at ht
      rw [(d t).deriv]
      exact p t ht
  exact z ▸ hf (left_mem_Ici) (mem_Ici.mpr hx.le) hx

theorem slope {x : ℝ} (hx : 0 < x) : 0 < x*cosh x - sinh x := by
  apply rises (f := fun t => t*cosh t - sinh t) (g := fun t => t*sinh t) _ _ _ hx
  · intro t
    convert (((hasDerivAt_id' t).mul (hasDerivAt_cosh t)).sub
      (hasDerivAt_sinh t)) using 1
    ring
  · exact fun t ht => mul_pos ht (sinh_pos_iff.mpr ht)
  · simp

noncomputable def den (x : ℝ) := x*cosh x*sinh x + x^2 - 2*sinh x^2

theorem den_slope {x : ℝ} (hx : 0 < x) :
    0 < 2*x*sinh x^2 + 3*x - 3*cosh x*sinh x := by
  apply rises (f := fun t => 2*t*sinh t^2 + 3*t - 3*cosh t*sinh t)
    (g := fun t => 4*sinh t*(t*cosh t - sinh t)) _ _ _ hx
  · intro t
    have a := hasDerivAt_id' t
    have b := hasDerivAt_sinh t
    have c := hasDerivAt_cosh t
    convert ((((a.const_mul 2).mul (b.pow 2)).add
      (a.const_mul 3)).sub ((c.const_mul 3).mul b)) using 1
    linear_combination 3 * cosh_sq_sub_sinh_sq t
  · exact fun t ht => mul_pos (mul_pos (by norm_num) (sinh_pos_iff.mpr ht)) (slope ht)
  · simp

theorem den_pos {x : ℝ} (hx : 0 < x) : 0 < den x := by
  apply rises (f := den) (g := fun t => 2*t*sinh t^2 + 3*t - 3*cosh t*sinh t)
    _ (fun _ ht => den_slope ht) _ hx
  · intro t
    have a := hasDerivAt_id' t
    have b := hasDerivAt_sinh t
    have c := hasDerivAt_cosh t
    unfold den
    convert ((((a.mul c).mul b).add (a.pow 2)).sub ((b.pow 2).const_mul 2)) using 1
    linear_combination -t * cosh_sq_sub_sinh_sq t
  · simp [den]

theorem slope_bound {x : ℝ} (hx : 0 < x) :
    x*cosh x - sinh x ≤ (2+x)*(sinh x - x) := by
  apply le_of_sub_nonneg
  apply le_of_lt
  apply rises (f := fun t => (2+t)*(sinh t-t) - (t*cosh t - sinh t))
    (g := fun t => sinh t-t + (2+t)*(cosh t - 1) - t*sinh t) _ _ _ hx
  · intro t
    have a := hasDerivAt_id' t
    have b := hasDerivAt_sinh t
    have c := hasDerivAt_cosh t
    convert (((a.const_add 2).mul (b.sub a)).sub ((a.mul c).sub b)) using 1
    ring
  · intro t ht
    have h₁ : t < sinh t := by
      simpa using sinh_sub_id_strictMono ht
    have h₂ : 0 ≤ (exp t - 1 - t) * (1 - exp (-t)) :=
      mul_nonneg (by linarith [add_one_le_exp t]) (by linarith [exp_lt_one_iff.mpr (neg_lt_zero.mpr ht)])
    have h₃ : exp t * exp (-t) = 1 := by rw [← exp_add, add_neg_cancel, exp_zero]
    dsimp only
    rw [sinh_eq, cosh_eq]
    rw [sinh_eq] at h₁
    linarith
  · simp

theorem weight_bound {x : ℝ} (hx : 0 < x) :
    (2+x)*sinh x ≤ (exp x)^2*(sinh x+x) := by
  have hs := sinh_pos_iff.mpr hx
  have h₁ : 2+x ≤ (exp x)^2 + exp x := by
    rw [sq, ← exp_add]
    linarith [add_one_le_exp x, add_one_le_exp (x+x)]
  have h₂ : sinh x ≤ exp x * x := by
    apply le_of_mul_le_mul_left _ (exp_pos (-x))
    rw [sinh_eq, ← mul_assoc, ← exp_add, neg_add_cancel, exp_zero, mul_div_assoc']
    have h₃ : exp (-x) * exp x = 1 := by rw [← exp_add, neg_add_cancel, exp_zero]
    have h₄ := add_one_le_exp (-x + -x)
    rw [exp_add] at h₄
    linarith
  linarith [mul_le_mul_of_nonneg_right h₁ hs.le, mul_le_mul_of_nonneg_left h₂ (exp_pos x).le]

theorem upper_den {x : ℝ} (hx : 0 < x) :
    den x * cosh x ≤ x*sinh x*(sinh x*cosh x-x) := by
  have hs := sinh_pos_iff.mpr hx
  have a := mul_le_mul_of_nonneg_left (slope_bound hx) hs.le
  have b := mul_le_mul_of_nonneg_right (weight_bound hx) (sub_nonneg.mpr (self_le_sinh_iff.mpr hx.le))
  have eq : (cosh x-sinh x)*(exp x) = 1 := by
    rw [cosh_sub_sinh, ← exp_add, neg_add_cancel, exp_zero]
  have h : sinh x*(x*cosh x-sinh x) ≤ (exp x)^2*(sinh x^2-x^2) := by linarith
  apply le_of_mul_le_mul_left _ (exp_pos x)
  unfold den
  rw [← cosh_add_sinh] at h eq ⊢
  linear_combination h + sinh x*(x*cosh x-sinh x) * eq

theorem product_sinh {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    (x+y)*sinh x*sinh y ≤ x*y*sinh (x+y) := by
  rw [sinh_add]
  have a := (slope hx).le
  have b := (slope hy).le
  have s := sinh_pos_iff.mpr hx
  have z := sinh_pos_iff.mpr hy
  linear_combination (y*sinh y)*a + (x*sinh x)*b

theorem tangent {x b : ℝ} (hx : 0 < x) (hb : 1 < b) :
    (b-1)*sinh (b*x)*(cosh x*sinh x-x) ≤
      (b*cosh (b*x)*sinh x - cosh x*sinh (b*x))*sinh x := by
  have hy : 0 < b*x-x := by nlinarith
  have h := product_sinh hx hy
  rw [show x + (b*x-x) = b*x by ring, sinh_sub] at h
  apply le_of_mul_le_mul_left _ hx
  linear_combination h

theorem direction {x b : ℝ} (hx : 0 < x) (hb : 1 < b) :
    (b*cosh (b*x)+sinh (b*x))*sinh x ≤
      (b*cosh x+sinh x)*sinh (b*x) := by
  have a := sinh_pos_iff.mpr (show 0 < b*x-x by nlinarith)
  rw [sinh_sub] at a
  have bp : 0 < b := by linarith
  linear_combination b*a.le

theorem geometry {x b : ℝ} (hx : 0 < x) (hb : 1 < b) :
    2*(b*cosh x+sinh x)*den x ≤
      (b+1)*x*exp x*(cosh x*sinh x-x) := by
  have hc := cosh_pos x
  have hs := sinh_pos_iff.mpr hx
  have df : 0 < cosh x-sinh x := sub_pos.mpr (sinh_lt_cosh x)
  have hp : 0 < cosh x*sinh x-x := by
    nlinarith [show x < sinh x by simpa using sinh_sub_id_strictMono hx, one_le_cosh x]
  have hb' : 0 < b := by linarith
  have h : 2*sinh x*(b*cosh x+sinh x) ≤ (b+1)*cosh x*exp x := by
    rw [← cosh_add_sinh]
    linear_combination ((b+1)*cosh x+2*sinh x)*df.le
  apply le_of_mul_le_mul_left _ hc
  linear_combination 2*(b*cosh x+sinh x)*upper_den hx + (x*(cosh x*sinh x-x))*h

noncomputable def ratio (b x : ℝ) :=
  2*x*exp x*(b*cosh (b*x)*sinh x-cosh x*sinh (b*x)) /
    (den x*(b*cosh (b*x)+sinh (b*x)))

theorem ratio_lower {x b : ℝ} (hx : 0 < x) (hb : 1 < b) :
    4*(b-1)/(b+1) ≤ ratio b x := by
  have hd := den_pos hx
  have bp : 0 < b := by linarith
  have bm : 0 < b-1 := by linarith
  have hc := cosh_pos (b*x)
  have hs := sinh_pos_iff.mpr (mul_pos bp hx)
  have q := sinh_pos_iff.mpr hx
  have he := exp_pos x
  unfold ratio
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  apply le_of_mul_le_mul_left _ q
  linear_combination 4*(b-1)*den x*direction hx hb +
    2*(b-1)*sinh (b*x)*geometry hx hb +
    2*x*exp x*(b+1)*tangent hx hb

theorem strict_third {x b : ℝ} (hx : 0 < x) (hb : 0 < b) (sqb : b^2 = 3/2) :
    (1:ℝ)/3 < ratio b x := by
  have hp : (13:ℝ)/11 < b := by nlinarith
  apply lt_of_lt_of_le _ (ratio_lower hx (show 1 < b by linarith))
  rw [lt_div_iff₀ (by positivity)]
  linarith

theorem excludes_balance {x b J E q : ℝ} (hx : 0 < x) (hb : 0 < b) (sqb : b^2 = 3/2)
    (hj : 0 < J) (pressure : 3*E ≤ J) (cost : q ≤ E)
    (profile : q = J * ratio b x) : False := by
  linarith [mul_lt_mul_of_pos_left (strict_third hx hb sqb) hj]

#print axioms slope
#print axioms den_slope
#print axioms den_pos
#print axioms slope_bound
#print axioms weight_bound
#print axioms upper_den
#print axioms product_sinh
#print axioms tangent
#print axioms direction
#print axioms geometry
#print axioms ratio_lower
#print axioms strict_third
#print axioms excludes_balance
end FlatRatio
