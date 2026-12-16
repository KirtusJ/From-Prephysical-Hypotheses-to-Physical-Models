import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace CrossingOrder

/-!
Algebraic and order consequences of the crossing proof.
The ODE enclosure, adjoint estimates and parameter domain in the accompanying
note are external hypotheses. No formal ODE solution is assumed to be built.
-/
open Set

theorem terminal (a b c dx df p τ : ℝ)
    (ratio : df = p*dx) (event : a-b+dx*τ = 0) :
    b-c+df*τ = -p*a+(1+p)*b-c := by
  rw [ratio]
  linear_combination p * event

theorem source_signs (p a s g w₁ w₂ w₃ w₄ : ℝ)
    (lp : 48/100 ≤ p) (hp : p ≤ 78/100)
    (ha : 0 < a) (hg : 0 < g)
    (ls : 231/1000 ≤ s) (hs : s ≤ 2315/10000)
    (wl : -p-3/100 ≤ w₁) (wh : w₁ ≤ -p+3/100)
    (h₂ : 1+p ≤ w₂) (h₃ : w₃ < 0) (h₄ : 0 < w₄) :
    3*(1-s)*w₁/5 + s*w₂ > 3/100 ∧
    a*(w₂ - 3*w₁/5) > 0 ∧ -w₃/g^2 > 0 ∧ w₄ > 0 := by
  have h : 0 < w₂-3*w₁/5 := by linarith
  refine ⟨?_, mul_pos ha h, div_pos (neg_pos.mpr h₃) (by positivity), h₄⟩
  have h0 : 0 ≤ s := by linarith
  have h1 : 0 ≤ 1-s := by linarith
  nlinarith [mul_le_mul_of_nonneg_left wl h1, mul_le_mul_of_nonneg_left h₂ h0,
    mul_le_mul_of_nonneg_right ls (by linarith : 0 ≤ 1+p+3*(p+3/100)/5)]

theorem switch_sign (w₁ w₃ δ₁ δ₃ : ℝ) (a : w₁ < 0) (b : w₃ < 0)
    (c : 0 < δ₁) (d : 0 < δ₃) :
    w₁*δ₁+w₃*δ₃ < 0 := add_neg (mul_neg_of_neg_of_pos a c) (mul_neg_of_neg_of_pos b d)

theorem trichotomy {x : ℝ} (hx : 0 < x) (f : ℝ → ℝ)
    (hc : ContinuousOn f (Icc 0 x))
    (hd : ∀ y ∈ Ioo 0 x, deriv f y < 0) (h0 : 0 < f 0) :
    (0 < f x → ∀ y ∈ Icc 0 x, 0 < f y) ∧
    (f x = 0 → ∀ y ∈ Icc 0 x, f y = 0 ↔ y = x) ∧
    (f x < 0 → ∃! y, y ∈ Ioo 0 x ∧ f y = 0) := by
  have hs : StrictAntiOn f (Icc 0 x) :=
    strictAntiOn_of_deriv_neg (convex_Icc _ _) hc (by rw [interior_Icc]; exact hd)
  have he : x ∈ Icc 0 x := ⟨hx.le, le_rfl⟩
  refine ⟨fun h y hy => h.trans_le (hs.antitoneOn hy he hy.2), ?_, ?_⟩
  · intro h y hy
    exact ⟨fun k => hs.injOn hy he (k.trans h.symm), fun k => k ▸ h⟩
  · intro h
    obtain ⟨y,hy,ey⟩ := intermediate_value_Icc' hx.le hc (show 0 ∈ Icc (f x) (f 0)
      from ⟨h.le,h0.le⟩)
    have yl : 0 < y := hy.1.lt_of_ne (by intro e; subst y; linarith)
    have yu : y < x := hy.2.lt_of_ne (by intro e; subst y; linarith)
    exact ⟨y, ⟨⟨yl,yu⟩,ey⟩, fun z hz =>
      hs.injOn (Ioo_subset_Icc_self hz.1) hy (hz.2.trans ey.symm)⟩

theorem critical {a b : ℝ} (hab : a ≤ b) (f : ℝ → ℝ)
    (hc : ContinuousOn f (Icc a b)) (hd : ∀ y ∈ Ioo a b, 0 < deriv f y)
    (neg : f a < 0) (pos : 0 < f b) :
    ∃ u ∈ Icc a b, f u = 0 ∧
      ∀ v ∈ Icc a b, (f v < 0 ↔ v < u) ∧ (0 < f v ↔ u < v) ∧ (f v = 0 ↔ v = u) := by
  have hm : StrictMonoOn f (Icc a b) :=
    strictMonoOn_of_deriv_pos (convex_Icc _ _) hc (by rw [interior_Icc]; exact hd)
  obtain ⟨u,hu,eu⟩ := intermediate_value_Icc hab hc
    (show 0 ∈ Icc (f a) (f b) from ⟨neg.le,pos.le⟩)
  refine ⟨u,hu,eu,fun v hv => ?_⟩
  rw [← eu]
  exact ⟨hm.lt_iff_lt hv hu, hm.lt_iff_lt hu hv, hm.eq_iff_eq hv hu⟩

#print axioms terminal
#print axioms source_signs
#print axioms switch_sign
#print axioms trichotomy
#print axioms critical

end CrossingOrder
