import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Positivity

namespace CylTuning

/- The critical value is the first zero of the ground-energy function
   with a strictly positive intercept. The bounds are expressed in units
   of the incident vacuum energy for the auxiliary spectral function. -/
open Set

theorem crossing (E : ℝ → ℝ) (c w : ℝ) (hc : 0<c) (hw : 0<w)
    (he : Continuous E) (h0 : E 0=c) (test : ∀ r≥0, E r ≤ c-r*w) :
    ∃ r, 0<r ∧ r ≤ c/w ∧ E r=0 := by
  have u : 0≤c/w := (div_pos hc hw).le
  have d := test (c/w) u
  rw [div_mul_cancel₀ _ hw.ne',sub_self] at d
  obtain ⟨r,hr,hr'⟩ := intermediate_value_Icc' u he.continuousOn
    (show (0:ℝ) ∈ Icc (E (c/w)) (E 0) from ⟨d, h0.symm ▸ hc.le⟩)
  refine ⟨r, lt_of_le_of_ne hr.1 ?_,hr.2,hr'⟩
  intro h
  subst r
  exact hc.ne (hr'.symm.trans h0)

theorem uniqueness (E : ℝ → ℝ) (c : ℝ) (hc : 0<c)
    (conc : ∀ x y : ℝ, 0<x → x<y → (y-x)*c+x*E y ≤ y*E x)
    {x y : ℝ} (hx : 0<x) (hy : 0<y) (h : E x=0) (k : E y=0) : x=y := by
  rcases lt_trichotomy x y with hlt|he|hgt
  · have a := conc x y hx hlt
    rw [h,k,mul_zero,mul_zero,add_zero] at a
    exact False.elim (not_le_of_gt (mul_pos (sub_pos.mpr hlt) hc) a)
  · exact he
  · have a := conc y x hy hgt
    rw [h,k,mul_zero,mul_zero,add_zero] at a
    exact False.elim (not_le_of_gt (mul_pos (sub_pos.mpr hgt) hc) a)

theorem reflection (d : ℝ) (hd : 1<d) (h : d<3) :
    2*(2/(1+d))-1=(3-d)/(1+d) ∧ 0<(3-d)/(1+d) ∧ (3-d)/(1+d)<1 := by
  have g : 0<1+d := by linarith
  refine ⟨?_,div_pos (sub_pos.mpr h) g, (div_lt_iff₀ g).mpr (by linarith)⟩
  field_simp
  ring

theorem measured (c w r m : ℝ) (hc : 0<c)
    (hr : 0<r) (hu : r ≤ c/w) (h : c^2*m ≤ r^2) : m ≤ 1/w^2 := by
  apply le_of_mul_le_mul_left _ (pow_pos hc 2)
  calc
    c^2*m ≤ r^2 := h
    _ ≤ (c/w)^2 := pow_le_pow_left₀ hr.le hu 2
    _ = _ := by ring

theorem identify {t s r : ℝ} (h : 0 < r) (ht : 0 < t)
    (first : t = r*s) (third : t^3 = r*s^3) : r = 1 ∧ s = t := by
  have hs := pos_of_mul_pos_right (first ▸ ht : 0 < r*s) h.le
  have e : t*t^2=t*s^2 := calc
    t*t^2=t^3 := by ring
    _ = r*s^3 := third
    _ = t*s^2 := by rw [first];ring
  have a := mul_left_cancel₀ ht.ne' e
  have b : s = t := by
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp a with q|q
    · exact q.symm
    · linarith
  exact ⟨mul_right_cancel₀ hs.ne' (show r*s = 1*s by rw [← first,one_mul,b]),b⟩

#print axioms crossing
#print axioms uniqueness
#print axioms reflection
#print axioms measured
#print axioms identify
end CylTuning
