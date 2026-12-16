import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination


namespace HiggsThreshold

/-!
Dimensionless positive inputs a = mu/m and b = mA/m are evaluated at one
common scale. The trigonometric factor uses t = tan beta. This module
examines the supplied one-loop expression, without inference about running.
-/

open Filter Topology Real

noncomputable def window (x : ℝ) := if x = 0 then (1 : ℝ) else x / sinh x
noncomputable def loop (a b : ℝ) := b * window (log (a/b))
noncomputable def response (a b t : ℝ) := (2*t/(1+t^2)) * loop a b

theorem window_limit :
    Tendsto (fun x : ℝ => x / sinh x) (𝓝[≠] 0) (𝓝 1) := by
  have h : Tendsto (fun x : ℝ => sinh x / x) (𝓝[≠] 0) (𝓝 1) := by
    simpa only [zero_add, sinh_zero, sub_zero, cosh_zero, smul_eq_mul,
      div_eq_mul_inv, mul_comm] using (hasDerivAt_sinh 0).tendsto_slope_zero
  simpa only [inv_div, inv_one] using h.inv₀ one_ne_zero

theorem on_diagonal {a : ℝ} (ha : 0 < a) : loop a a = a := by
  simp [loop, div_self ha.ne', window]

theorem off_diagonal {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (hne : a ≠ b) :
    loop a b = a*b^2*log (a^2 / b^2)/(a^2-b^2) := by
  have hp : 0 < a/b := div_pos ha hb
  have hn : log (a/b) ≠ 0 := by
    intro e
    apply hne
    have e' : a / b = 1 := by simpa [exp_log hp] using congrArg exp e
    exact (div_eq_one_iff_eq hb.ne').mp e'
  have hn2 : a^2 - b^2 ≠ 0 := by
    rw [sq_sub_sq]
    exact mul_ne_zero (by positivity) (sub_ne_zero.mpr hne)
  have hd : a/b - (a/b)⁻¹ = (a^2 - b^2)/(a*b) := by
    rw [inv_div]
    field_simp
    ring
  unfold loop window
  rw [if_neg hn, sinh_log hp, hd, ← div_pow, log_pow]
  norm_num
  field_simp
  ring

theorem convex_sinh : ConvexOn ℝ (Set.Ici (0 : ℝ)) sinh := by
  apply convexOn_of_deriv2_nonneg (convex_Ici 0) continuous_sinh.continuousOn
    differentiable_sinh.differentiableOn
  · rw [Real.deriv_sinh]
    exact differentiable_cosh.differentiableOn
  · intro x hx
    change 0 ≤ deriv (deriv sinh) x
    rw [Real.deriv_sinh, Real.deriv_cosh, sinh_nonneg_iff]
    exact interior_subset hx

theorem window_even (x : ℝ) : window |x| = window x := by
  rcases le_total 0 x with h|h
  · rw [abs_of_nonneg h]
  · rw [abs_of_nonpos h]
    simp [window, sinh_neg]

theorem window_bound {x R : ℝ} (hx : 0 ≤ x) (h : x ≤ R) (hR : 0 < R) :
    R / sinh R ≤ window x ∧ window x ≤ 1 := by
  have hr : 0 < sinh R := sinh_pos_iff.mpr hR
  by_cases e : x=0
  · subst x
    simp only [window, if_true, le_refl, and_true]
    exact (div_le_one hr).mpr (self_le_sinh_iff.mpr hR.le)
  have hx' : 0 < x := lt_of_le_of_ne hx (Ne.symm e)
  have hs : 0 < sinh x := sinh_pos_iff.mpr hx'
  rw [window, if_neg e]
  refine ⟨?_, (div_le_one hs).mpr (self_le_sinh_iff.mpr hx)⟩
  have aux := convex_sinh.2 (Set.left_mem_Ici (a := (0:ℝ)))
    (show R ∈ Set.Ici (0:ℝ) from hR.le) (show 0 ≤ 1-x/R from
      sub_nonneg.mpr ((div_le_one hR).mpr h)) (div_nonneg hx hR.le) (by ring)
  simp only [smul_eq_mul, mul_zero, zero_add, div_mul_cancel₀ _ hR.ne', sinh_zero] at aux
  rw [div_le_div_iff₀ hr hs]
  rw [div_mul_eq_mul_div] at aux
  rw [mul_comm R]
  exact (le_div_iff₀ hR).mp aux

theorem box {a b : ℝ} (ha : 1/2 ≤ a) (ha' : a ≤ 2)
    (hb : 1/2 ≤ b) (hb' : b ≤ 2) :
    8 * log 2 / 15 ≤ loop a b ∧ loop a b ≤ 2 := by
  have pa : 0 < a := by linarith
  have pb : 0 < b := by linarith
  have hp := log_pos (show (1:ℝ)<4 by norm_num)
  have hab : |log (a/b)| ≤ log 4 := by
    rw [abs_le]
    constructor
    · rw [neg_le, ← log_inv, inv_div]
      exact log_le_log (by positivity) ((div_le_iff₀ pa).mpr (by linarith))
    · exact log_le_log (by positivity) ((div_le_iff₀ pb).mpr (by linarith))
  have e := window_bound (abs_nonneg _) hab hp
  rw [window_even, sinh_log (by norm_num : (0:ℝ)<4)] at e
  have u : log 4 = 2*log 2 := by
    have h := log_pow (2 : ℝ) 2
    norm_num at h
    exact h
  rw [u] at e
  have pl := log_pos (show (1:ℝ)<2 by norm_num)
  unfold loop
  constructor
  · calc
      _ = 1/2 * ((2 * log 2) / ((4 - (4:ℝ)⁻¹)/2)) := by ring
      _ ≤ _ := mul_le_mul hb e.1 (by norm_num; positivity) pb.le
  · exact (mul_le_of_le_one_right pb.le e.2).trans hb'

theorem lower_attained : loop 2 (1/2) = 8 * log 2 / 15 := by
  rw [off_diagonal (by norm_num) (by norm_num) (by norm_num)]
  have u := log_pow (2:ℝ) 4
  norm_num at u ⊢
  rw [u]
  ring

theorem supplied : response 1 1 (11/5) = 55/73 := by
  rw [response, on_diagonal (by norm_num)]
  norm_num
theorem upper_attained : loop 2 2 = 2 := on_diagonal (by norm_num)

theorem threshold_box {a b t : ℝ} (ha : 1/2 ≤ a) (ha' : a ≤ 2)
    (hb : 1/2 ≤ b) (hb' : b ≤ 2) (ht : 0 < t) :
    2*t/(1+t^2) * (8*log 2/15) ≤ response a b t ∧
    response a b t ≤ 4*t/(1+t^2) := by
  obtain ⟨l,u⟩ := box ha ha' hb hb'
  have p : 0 < 2*t/(1+t^2) := by positivity
  unfold response
  refine ⟨mul_le_mul_of_nonneg_left l p.le, ?_⟩
  convert mul_le_mul_of_nonneg_left u p.le using 1
  ring

theorem lower_branch {a b t : ℝ} (ha : 1/2 ≤ a) (ha' : a ≤ 2)
    (hb : 1/2 ≤ b) (hb' : b ≤ 2) (ht : 3 ≤ t) :
    response a b t ≤ 6/5 := by
  apply (threshold_box ha ha' hb hb' (by linarith : 0 < t)).2.trans
  rw [div_le_iff₀ (by positivity)]
  nlinarith

theorem unit_possible {a b t : ℝ} (ha : 1/2 ≤ a) (ha' : a ≤ 2)
    (hb : 1/2 ≤ b) (hb' : b ≤ 2) (ht : 0 < t)
    (hu : 1 ≤ response a b t) : (t-2)^2 ≤ 3 := by
  have e := hu.trans (threshold_box ha ha' hb hb' ht).2
  rw [le_div_iff₀ (by positivity)] at e
  linarith

theorem scaled_ratio {m g w x : ℝ} (hm : 0 < m) (hg : 0 < g) (hw : 0 < w) :
    (3 * (w * (m + m * x)) * g) / (w * (3*g*m)) = 1+x := by
  field_simp
  ring

theorem continuous_window : Continuous window := by
  apply continuous_iff_continuousAt.mpr
  intro x
  by_cases e : x = 0
  · subst x
    rw [← continuousWithinAt_compl_self]
    change Tendsto window (𝓝[≠] (0:ℝ)) (𝓝 (window 0))
    rw [show window 0 = 1 by simp [window]]
    apply window_limit.congr'
    filter_upwards [self_mem_nhdsWithin] with y hy
    simp [window, show y ≠ 0 from hy]
  · have h : ContinuousAt (fun z : ℝ => z/sinh z) x :=
      continuousAt_id.div continuous_sinh.continuousAt (mt sinh_eq_zero.mp e)
    apply h.congr_of_eventuallyEq
    filter_upwards [eventually_ne_nhds e] with y hy
    simp [window, hy]

theorem attainable {x t : ℝ} (ht : 0 < t) :
    (∃ a b, (1:ℝ)/2 ≤ a ∧ a ≤ 2 ∧ 1/2 ≤ b ∧ b ≤ 2 ∧ response a b t = x) ↔
    2*t/(1+t^2) * (8*log 2/15) ≤ x ∧ x ≤ 4*t/(1+t^2) := by
  constructor
  · rintro ⟨a,b,ha,ha',hb,hb',rfl⟩
    exact threshold_box ha ha' hb hb' ht
  · intro hx
    have h : ContinuousOn (fun b : ℝ => response 2 b t) (Set.Icc (1/2) 2) := by
      intro b hb
      have p : 0 < b := by linarith [hb.1]
      have hc : ContinuousAt (fun b : ℝ => (2:ℝ)/b) b :=
        continuousAt_const.div continuousAt_id p.ne'
      exact (continuousAt_const.mul (continuousAt_id.mul
        (continuous_window.continuousAt.comp (hc.log (by positivity))))).continuousWithinAt
    have hi := intermediate_value_Icc (show (1:ℝ)/2 ≤ 2 by norm_num) h
    have hx' : x ∈ Set.Icc (response 2 (1/2) t) (response 2 2 t) := by
      rw [response, response, lower_attained, upper_attained]
      rw [show 2*t/(1+t^2) * 2 = 4*t/(1+t^2) by ring]
      exact hx
    obtain ⟨b,hb,e⟩ := hi hx'
    exact ⟨2,b,by norm_num,le_rfl,hb.1,hb.2,e⟩

/-- A model for the signed, rescaled, one-loop masses at one common scale.
    The optional parameter d isolates a deformation in the adjoint direction. -/
def spectrum (x y z m L d : ℝ) : Prop :=
  5*x = 33*m + 3*L - 5*d ∧ y = m+L-3*d ∧ z = -3*m+2*d

theorem residual {x y z m L d : ℝ} (h : spectrum x y z m L d) :
    5*x - 3*y + 10*z = 24*d := by
  obtain ⟨a,b,c⟩ := h
  linarith

theorem inverse_test {x y z t : ℝ} (ht : 0 < t) :
    (∃ m a b, 0 < m ∧ 1/2 ≤ a ∧ a ≤ 2 ∧ 1/2 ≤ b ∧ b ≤ 2 ∧
      spectrum x y z m (m * response a b t) 0) ↔
    z < 0 ∧ 5*x - 3*y + 10*z = 0 ∧
      2*t/(1+t^2)*(8*log 2/15) ≤ y / (-z/3) - 1 ∧ y / (-z/3) - 1 ≤ 4*t/(1+t^2) := by
  constructor
  · rintro ⟨m,a,b,hm,ha,ha',hb,hb',h⟩
    have r := residual h
    obtain ⟨_,u,v⟩ := h
    refine ⟨by linarith, by linarith, ?_⟩
    rw [show -z/3 = m by linarith, u]
    rw [show (m + m * response a b t - 3*0) / m - 1 = response a b t by
      field_simp]
    exact threshold_box ha ha' hb hb' ht
  · rintro ⟨hz,hr,hx⟩
    obtain ⟨a,b,ha,ha',hb,hb',e⟩ := (attainable ht).mpr hx
    have hm : 0 < -z/3 := by linarith
    have he : y = (-z/3) + (-z/3) * response a b t := by
      rw [e, mul_sub, mul_div_cancel₀ _ hm.ne', mul_one]
      ring
    refine ⟨-z/3,a,b,hm,ha,ha',hb,hb',?_⟩
    unfold spectrum
    refine ⟨?_,?_,?_⟩ <;> linarith

/-- Algebraic projection of the matching coefficients of Evans, Nagata and
Olive, Eqs. 36–38. X is the rescaled unified mass, M is unscaled. The
low Higgs threshold is added separately under a transport assumption. -/
theorem matching_projection (X M A B H d L : ℝ) :
    let x := X - (10*M-10*(A-B)-(2/5)*H) - d + 3*L/5
    let y := X - (6*M-6*A+4*B) - 3*d + L
    let z := X - (4*M-4*A+B-H) + 2*d
    5*x - 3*y + 10*z = 12*(X-6*M+6*A-4*B+H+2*d) := by
  dsimp
  ring

theorem leading_alignment (m d L : ℝ) :
    let x := -3*m - (-10*(0-(-m))-(2/5)*(-m)) - d + 3*L/5
    let y := -3*m - (4*(-m)) - 3*d + L
    let z := -3*m - ((-m)-(-m)) + 2*d
    spectrum x y z m L d := by
  dsimp [spectrum]
  refine ⟨?_,?_,?_⟩ <;> ring

#print axioms window_limit
#print axioms on_diagonal
#print axioms off_diagonal
#print axioms convex_sinh
#print axioms window_even
#print axioms window_bound
#print axioms box
#print axioms lower_attained
#print axioms supplied
#print axioms upper_attained
#print axioms threshold_box
#print axioms lower_branch
#print axioms unit_possible
#print axioms scaled_ratio
#print axioms continuous_window
#print axioms attainable
#print axioms residual
#print axioms inverse_test
#print axioms matching_projection
#print axioms leading_alignment

end HiggsThreshold
