import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.FinCases

namespace ConeEnergy

open MeasureTheory Set intervalIntegral


/- Secant comparison for energy profiles. The variable z is r².
   a, b are the squared radii of the two interior cuts. -/
structure Cuts (a b : ℝ) : Prop where
  low : 1 < a
  ord : a < b
  high : b < 4
  moment : 2*(b^3-a^3) = 63
  product : a*b = 4

variable {a b : ℝ}

theorem connectedGap (c : Cuts a b) :
    2*(b-a)^3+24*(b-a)=63 := by
  linear_combination c.moment - 6*(b-a)*c.product

theorem cubicBounds {x : ℝ} (hx : 0 < x) (h : 2*x^3+24*x=63) :
    31937160085048/10^14 < (2*x-3)/3 ∧ (2*x-3)/3 < 31937160085049/10^14 := by
  have inc : ∀ p q : ℝ, 0 < p → p ≤ q → 2*p^3+24*p ≤ 2*q^3+24*q := by
    intro p q hp hpq
    linarith [pow_le_pow_left₀ hp.le hpq 3]
  constructor
  · by_contra! hz
    have hh := inc x ((3+3*(31937160085048/10^14))/2) hx (by linarith)
    norm_num at hh
    linarith
  · by_contra! hz
    have hh := inc ((3+3*(31937160085049/10^14))/2) x (by norm_num) (by linarith)
    norm_num at hh
    linarith

theorem inverseMoment (c : Cuts a b) :
    2*(1/a^3-1/b^3)=63/64 := by
  have ha : 0 < a := by linarith [c.low]
  have hb := lt_trans ha c.ord
  have e : a^3*b^3=64 := by rw [← mul_pow,c.product]; norm_num
  field_simp
  linarith [c.moment]

noncomputable def model (u v z : ℝ) := u*z^2 + v/z^4
noncomputable def prim (u v z : ℝ) := (u*z^3-v/z^3)/3-z

theorem primitive (u v : ℝ) {z : ℝ} (hz : 0 < z) :
    HasDerivAt (prim u v) (model u v z - 1) z := by
  have d := (hasDerivAt_id' z).pow 3
  have e := (((d.const_mul u).sub ((hasDerivAt_const z v).div d
    (by positivity))).div_const (3:ℝ)).sub (hasDerivAt_id' z)
  convert e using 1
  unfold model
  norm_num
  field_simp
  ring

theorem modelInt (u v s t : ℝ) (hs : 0 < s) (hst : s ≤ t) :
    IntervalIntegrable (fun z => model u v z - 1) volume s t := by
  apply ContinuousOn.intervalIntegrable_of_Icc hst
  intro z hz
  have hp := lt_of_lt_of_le hs hz.1
  apply ContinuousAt.continuousWithinAt
  unfold model
  exact ((continuousAt_const.mul (continuousAt_id.pow 2)).add
    (continuousAt_const.div (continuousAt_id.pow 4) (by simp; positivity))).sub continuousAt_const

theorem evalInt (u v s t : ℝ) (hs : 0 < s) (hst : s ≤ t) :
    (∫ z in s..t, model u v z - 1) = prim u v t - prim u v s := by
  apply integral_eq_sub_of_hasDerivAt _ (modelInt u v s t hs hst)
  rw [uIcc_of_le hst]
  exact fun z hz => primitive u v (lt_of_lt_of_le hs hz.1)

theorem modelDual (c : Cuts a b) (u v : ℝ) :
    (∫ z in (1:ℝ)..a, model u v z - 1) - (∫ z in a..b, model u v z - 1)
      + (∫ z in b..(4:ℝ), model u v z - 1) = 2*(b-a)-3 := by
  have ha : 0 < a := by linarith [c.low]
  have hb := lt_trans ha c.ord
  rw [evalInt u v 1 a (by norm_num) c.low.le,
      evalInt u v a b ha c.ord.le, evalInt u v b 4 hb c.high.le]
  unfold prim
  linear_combination -(u/3)*c.moment - (v/3)*(inverseMoment c)

theorem slopeConvex {s : Set ℝ} {G : ℝ → ℝ} (cg : ConvexOn ℝ s G)
    (u v : ℝ) : ConvexOn ℝ s (fun x => G x - (u*x+v)) := by
  refine ⟨cg.1,?_⟩
  intro x hx y hy p q hp hq h
  have e := cg.2 hx hy hp hq h
  simp only [smul_eq_mul] at e ⊢
  linarith only [e,congrArg (fun a : ℝ => a*v) h]

theorem middle {s : Set ℝ} {x y z : ℝ} {f : ℝ → ℝ}
    (c : ConvexOn ℝ s f) (hx : x ∈ s) (hz : z ∈ s)
    (hxy : x < y) (hyz : y < z) :
    (f x = 0 → f z = 0 → f y ≤ 0) ∧
    (f y = 0 → f z = 0 → 0 ≤ f x) ∧
    (f x = 0 → f y = 0 → 0 ≤ f z) := by
  have h := (div_le_div_iff₀ (sub_pos.mpr hxy) (sub_pos.mpr hyz)).mp
    (c.slope_mono_adjacent hx hz hxy hyz)
  refine ⟨?_,?_,?_⟩
  · intro u v
    rw [u,v] at h
    exact nonpos_of_mul_nonpos_left (by linarith only [h] : f y * (z-x) ≤ 0)
      (sub_pos.mpr (hxy.trans hyz))
  · intro u v
    rw [u,v] at h
    exact nonneg_of_mul_nonneg_left (by linarith only [h] : 0 ≤ f x * (z-y))
      (sub_pos.mpr hyz)
  · intro u v
    rw [u,v] at h
    exact nonneg_of_mul_nonneg_left (by linarith only [h] : 0 ≤ f z * (y-x))
      (sub_pos.mpr hxy)

def valid (h : ℝ → ℝ) : Prop :=
  ∃ G : ℝ → ℝ, ConvexOn ℝ (Ioo 1 (4^6)) G ∧ ∀ z ∈ Ioo (1:ℝ) 4, G (z^6) = z^4*h z

theorem six {x : ℝ} (h : x ∈ Ioo (1:ℝ) 4) : x^6 ∈ Ioo (1:ℝ) (4^6) := by
  refine ⟨one_lt_pow₀ h.1 (by decide),pow_lt_pow_left₀ h.2 ?_ (by decide)⟩
  linarith [h.1]

def Signed (f : ℝ → ℝ) (a b : ℝ) : Prop :=
  (∀ x ∈ Ioo 1 a, 0 ≤ f x) ∧ (∀ x ∈ Ioo a b, f x ≤ 0) ∧ (∀ x ∈ Ioo b 4, 0 ≤ f x)

theorem chord (c : Cuts a b) {h : ℝ → ℝ} (hh : valid h) :
    ∃ u v, Signed (fun x => h x - model u v x) a b := by
  obtain ⟨G,hG,eG⟩ := hh
  have ha : 0 < a := by linarith [c.low]
  have hb := lt_trans ha c.ord
  have ha6 := six (show a ∈ Ioo (1:ℝ) 4 from ⟨c.low,c.ord.trans c.high⟩)
  have hb6 := six (show b ∈ Ioo (1:ℝ) 4 from ⟨c.low.trans c.ord,c.high⟩)
  have h6 : a^6 < b^6 := pow_lt_pow_left₀ c.ord ha.le (by decide)
  let u := (G (b^6)-G (a^6))/(b^6-a^6)
  let v := G (a^6)-u*a^6
  let g := fun x => G x-(u*x+v)
  have ca : g (a^6) = 0 := by unfold g v; ring
  have cb : g (b^6) = 0 := by
    have ev : u*(b^6-a^6)=G (b^6)-G (a^6) := div_mul_cancel₀ _ (sub_ne_zero.mpr h6.ne')
    unfold g v
    linarith only [ev]
  have cg : ConvexOn ℝ (Ioo 1 (4^6)) g := slopeConvex hG u v
  have form : ∀ z ∈ Ioo (1:ℝ) 4, g (z^6) = (h z - model u v z)*z^4 := by
    intro z hz
    have p : 0 < z := by linarith [hz.1]
    unfold g model
    rw [eG z hz]
    field_simp
    ring
  refine ⟨u,v,?_,?_,?_⟩
  · intro z hz
    have hz' : z ∈ Ioo (1:ℝ) 4 := ⟨hz.1,hz.2.trans (c.ord.trans c.high)⟩
    have p : 0 < z := by linarith [hz.1]
    have e := (middle cg (six hz') hb6 (pow_lt_pow_left₀ hz.2 p.le (by decide)) h6).2.1 ca cb
    rw [form z hz'] at e
    exact nonneg_of_mul_nonneg_left e (by positivity)
  · intro z hz
    have hz' : z ∈ Ioo (1:ℝ) 4 := ⟨c.low.trans hz.1,hz.2.trans c.high⟩
    have p := ha.trans hz.1
    have e := (middle cg ha6 hb6 (pow_lt_pow_left₀ hz.1 ha.le (by decide))
      (pow_lt_pow_left₀ hz.2 p.le (by decide))).1 ca cb
    rw [form z hz'] at e
    exact nonpos_of_mul_nonpos_left e (by positivity)
  · intro z hz
    have hz' : z ∈ Ioo (1:ℝ) 4 := ⟨(c.low.trans c.ord).trans hz.1,hz.2⟩
    have p := hb.trans hz.1
    have e := (middle cg ha6 (six hz') h6 (pow_lt_pow_left₀ hz.1 hb.le (by decide))).2.2 ca cb
    rw [form z hz'] at e
    exact nonneg_of_mul_nonneg_left e (by positivity)

theorem pieces {f : ℝ → ℝ} (c : Cuts a b) (hi : IntervalIntegrable f volume 1 4) :
    IntervalIntegrable f volume 1 a ∧ IntervalIntegrable f volume a b ∧
    IntervalIntegrable f volume b 4 := by
  have hab4 : a < 4 := c.ord.trans c.high
  have h1b : 1 < b := c.low.trans c.ord
  have h : (1:ℝ) ≤ 4 := by norm_num
  refine ⟨hi.mono_set ?_,hi.mono_set ?_,hi.mono_set ?_⟩
  · rw [uIcc_of_le c.low.le,uIcc_of_le h]
    exact Icc_subset_Icc le_rfl hab4.le
  · rw [uIcc_of_le c.ord.le,uIcc_of_le h]
    exact Icc_subset_Icc c.low.le c.high.le
  · rw [uIcc_of_le c.high.le,uIcc_of_le h]
    exact Icc_subset_Icc h1b.le le_rfl

theorem annularLower (c : Cuts a b) {h : ℝ → ℝ} (hh : valid h)
    (hi : IntervalIntegrable (fun z => |h z - 1|) volume 1 4) :
    2*(b-a)-3 ≤ ∫ z in (1:ℝ)..4, |h z - 1| := by
  obtain ⟨u,v,h1,h2,h3⟩ := chord c hh
  obtain ⟨ia,ib,ic⟩ := pieces c hi
  have j := modelInt u v 1 4 (by norm_num) (by norm_num)
  obtain ⟨ja,jb,jc⟩ := pieces c j
  have ef := integral_add_adjacent_intervals ia ib
  have eg := integral_add_adjacent_intervals (ia.trans ib) ic
  have e1 := integral_mono_on_of_le_Ioo c.low.le ja ia
    (fun z hz => (sub_le_sub (sub_nonneg.mp (h1 z hz)) le_rfl).trans (le_abs_self (h z - 1)))
  have e3 := integral_mono_on_of_le_Ioo c.high.le jc ic
    (fun z hz => (sub_le_sub (sub_nonneg.mp (h3 z hz)) le_rfl).trans (le_abs_self (h z - 1)))
  have e2 := integral_mono_on_of_le_Ioo c.ord.le jb.neg ib
    (fun z hz => (neg_le_neg (sub_le_sub (sub_nonpos.mp (h2 z hz)) le_rfl)).trans (neg_le_abs (h z - 1)))
  change (∫ z in a..b, -(model u v z-1)) ≤ _ at e2
  rw [intervalIntegral.integral_neg] at e2
  rw [← modelDual c u v,← eg,← ef,sub_eq_add_neg]
  exact add_le_add (add_le_add e1 e2) e3

theorem fraction (c : Cuts a b) :
    31937160085048/10^14 < (2*(b-a)-3)/3 ∧
    (2*(b-a)-3)/3 < 31937160085049/10^14 :=
  cubicBounds (sub_pos.mpr c.ord) (connectedGap c)

theorem cutsExist : ∃ a b : ℝ, Cuts a b := by
  let f : ℝ → ℝ := fun a => 2*((4/a)^3-a^3)
  have hf : ContinuousOn f (Icc 1 2) := by
    intro x hx
    have hp : 0 < x := by linarith [hx.1]
    apply ContinuousAt.continuousWithinAt
    exact continuousAt_const.mul (((continuousAt_const.div continuousAt_id hp.ne').pow 3).sub
      (continuousAt_id.pow 3))
  obtain ⟨a,ha,he⟩ := intermediate_value_Icc' (by norm_num : (1:ℝ) ≤ 2) hf
    (show (63:ℝ) ∈ Icc (f 2) (f 1) by norm_num [f])
  have p : 0 < a := by linarith [ha.1]
  have lo : 1 < a := by
    rcases lt_or_eq_of_le ha.1 with h|h
    · exact h
    · rw [← h] at he
      norm_num [f] at he
  have hi : a < 2 := by
    rcases lt_or_eq_of_le ha.2 with h|h
    · exact h
    · rw [h] at he
      norm_num [f] at he
  refine ⟨a,4/a,lo,?_,?_,he,?_⟩
  · apply (lt_div_iff₀ p).mpr
    nlinarith
  · apply (div_lt_iff₀ p).mpr
    linarith
  · field_simp

noncomputable def den (a b : ℝ) := a^4+a^2*b^2+b^4
noncomputable def U (a b : ℝ) := (a^2+b^2)/den a b
noncomputable def V (a b : ℝ) := (a^4*b^4)/den a b

theorem factor (c : Cuts a b) {z : ℝ} (hz : 0 < z) :
    model (U a b) (V a b) z - 1 =
      ((z^2-a^2)*(z^2-b^2))*((a^2+b^2)*z^2+a^2*b^2)/(z^4*den a b) := by
  have ha : 0 < a := by linarith [c.low]
  have hb := ha.trans c.ord
  have hd : 0 < den a b := by unfold den; positivity
  unfold model U V
  field_simp
  unfold den
  ring

theorem signs (c : Cuts a b) :
    (∀ z ∈ Icc (1:ℝ) a, 0 ≤ model (U a b) (V a b) z - 1) ∧
    (∀ z ∈ Icc a b, model (U a b) (V a b) z - 1 ≤ 0) ∧
    (∀ z ∈ Icc b 4, 0 ≤ model (U a b) (V a b) z - 1) := by
  have ha : 0 < a := by linarith [c.low]
  have hb := ha.trans c.ord
  have hd : 0 < den a b := by unfold den; positivity
  refine ⟨?_,?_,?_⟩
  · intro z hz
    have p : 0 < z := by linarith [hz.1]
    rw [factor c p]
    have t := mul_nonneg_of_nonpos_of_nonpos
      (sub_nonpos.mpr (pow_le_pow_left₀ p.le hz.2 2))
      (sub_nonpos.mpr (pow_le_pow_left₀ p.le (hz.2.trans c.ord.le) 2))
    exact div_nonneg (mul_nonneg t (by positivity)) (by positivity)
  · intro z hz
    have p := ha.trans_le hz.1
    rw [factor c p]
    have t := mul_nonpos_of_nonneg_of_nonpos
      (sub_nonneg.mpr (pow_le_pow_left₀ ha.le hz.1 2))
      (sub_nonpos.mpr (pow_le_pow_left₀ p.le hz.2 2))
    exact div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg t
      (by positivity)) (by positivity)
  · intro z hz
    have p := hb.trans_le hz.1
    rw [factor c p]
    have t := mul_nonneg
      (sub_nonneg.mpr (pow_le_pow_left₀ ha.le (c.ord.le.trans hz.1) 2))
      (sub_nonneg.mpr (pow_le_pow_left₀ hb.le hz.1 2))
    exact div_nonneg (mul_nonneg t (by positivity)) (by positivity)

theorem modelValid (u v : ℝ) : valid (model u v) := by
  refine ⟨fun x => u*x+v, ⟨convex_Ioo _ _,?_⟩,?_⟩
  · intro x _ y _ r s _ _ h
    simp only [smul_eq_mul]
    exact le_of_eq (by linear_combination -v*h)
  · intro z hz
    have p : 0 < z := by linarith [hz.1]
    unfold model
    field_simp
    ring

theorem sharp (c : Cuts a b) :
    (∫ z in (1:ℝ)..4, |model (U a b) (V a b) z - 1|) = 2*(b-a)-3 := by
  let f := fun z => model (U a b) (V a b) z - 1
  obtain ⟨s,t,u⟩ := signs c
  have h1 : (∫ z in (1:ℝ)..a, |f z|) = ∫ z in (1:ℝ)..a, f z := by
    apply intervalIntegral.integral_congr
    rw [uIcc_of_le c.low.le]
    exact fun x hx => abs_of_nonneg (s x hx)
  have h2 : (∫ z in a..b, |f z|) = -∫ z in a..b, f z := by
    rw [← intervalIntegral.integral_neg]
    apply intervalIntegral.integral_congr
    rw [uIcc_of_le c.ord.le]
    exact fun x hx => abs_of_nonpos (t x hx)
  have h3 : (∫ z in b..(4:ℝ), |f z|) = ∫ z in b..(4:ℝ), f z := by
    apply intervalIntegral.integral_congr
    rw [uIcc_of_le c.high.le]
    exact fun x hx => abs_of_nonneg (u x hx)
  have hi : IntervalIntegrable (fun z => |f z|) volume 1 4 :=
    (modelInt (U a b) (V a b) 1 4 (by norm_num) (by norm_num)).abs
  obtain ⟨ia,ib,ic⟩ := pieces c hi
  change (∫ z in (1:ℝ)..4, |f z|) = _
  rw [← integral_add_adjacent_intervals (ia.trans ib) ic,
      ← integral_add_adjacent_intervals ia ib, h1,h2,h3,← sub_eq_add_neg]
  exact modelDual c (U a b) (V a b)

/- The scalar inequality is expressed in the logarithm of radius s.
   Its geometric inputs, in particular co-closedness and zero periods,
   are proved separately. -/
section Profiles

open Real
noncomputable def S (x : ℝ) := log x / 12
noncomputable def E (x : ℝ) := exp (8*S x)
noncomputable def G (h : ℝ → ℝ) (x : ℝ) := E x * h (S x)
noncomputable def G1 (h p : ℝ → ℝ) (x : ℝ) := E x/(12*x) * (8*h (S x)+p (S x))
noncomputable def G2 (h p q : ℝ → ℝ) (x : ℝ) :=
  E x/(144*x^2) * (q (S x)+4*p (S x)-32*h (S x))

theorem ds {x : ℝ} (hx : 0 < x) : HasDerivAt S (x⁻¹/12) x :=
  (hasDerivAt_log hx.ne').div_const 12

theorem de {x : ℝ} (hx : 0 < x) :
    HasDerivAt E (E x * (8 * (x⁻¹/12))) x :=
  ((ds hx).const_mul 8).exp

theorem dg {x : ℝ} {h p : ℝ → ℝ} (hx : 0 < x)
    (hd : HasDerivAt h (p (S x)) (S x)) :
    HasDerivAt (G h) (G1 h p x) x := by
  convert (de hx).mul (hd.comp x (ds hx)) using 1
  unfold G1
  simp only [Function.comp_apply]
  field_simp
  ring

theorem dg1 {x : ℝ} {h p q : ℝ → ℝ} (hx : 0 < x)
    (hd : HasDerivAt h (p (S x)) (S x)) (hp : HasDerivAt p (q (S x)) (S x)) :
    HasDerivAt (G1 h p) (G2 h p q x) x := by
  have f := (de hx).div ((hasDerivAt_id' x).const_mul 12) (by positivity)
  have g := ((hd.comp x (ds hx)).const_mul 8).add (hp.comp x (ds hx))
  convert f.mul g using 1
  unfold G2
  simp only [Function.comp_apply]
  field_simp
  ring

theorem radialConvex {h p q : ℝ → ℝ}
    (hyp : ∀ x ∈ Ioo (1:ℝ) (4^6),
      HasDerivAt h (p (S x)) (S x) ∧ HasDerivAt p (q (S x)) (S x) ∧
      32*h (S x) ≤ q (S x) + 4*p (S x)) :
    valid (fun z => h (log z / 2)) := by
  have d : ∀ x ∈ Ioo (1:ℝ) (4^6), HasDerivAt (G h) (G1 h p x) x := by
    intro x hx
    exact dg (by linarith [hx.1]) (hyp x hx).1
  have dd : ∀ x ∈ Ioo (1:ℝ) (4^6), HasDerivAt (deriv (G h)) (G2 h p q x) x := by
    intro x hx
    apply (dg1 (by linarith [hx.1] : 0 < x) (hyp x hx).1 (hyp x hx).2.1).congr_of_eventuallyEq
    filter_upwards [isOpen_Ioo.mem_nhds hx] with y hy using (d y hy).deriv
  refine ⟨G h,?_,?_⟩
  · apply convexOn_of_deriv2_nonneg' (convex_Ioo _ _)
    · exact fun x hx => (d x hx).differentiableAt.differentiableWithinAt
    · exact fun x hx => (dd x hx).differentiableAt.differentiableWithinAt
    · intro x hx
      change 0 ≤ deriv (deriv (G h)) x
      rw [(dd x hx).deriv]
      unfold G2 E
      exact mul_nonneg (by positivity) (sub_nonneg.mpr (hyp x hx).2.2)
  · intro z hz
    have hp : 0 < z := by linarith [hz.1]
    have he : S (z^6) = log z / 2 := by
      rw [S,log_pow]
      norm_num
      ring
    unfold G E
    rw [he,show 8*(log z/2) = log (z^4) by rw [log_pow]; norm_num; ring,
      exp_log (by positivity : 0 < z^4)]

theorem energyInequality {a0 b0 p q c h1 h2 y : ℝ}
    (h : y = a0+b0)
    (first : h1 = 4*c - 4*a0)
    (second : h2 = 4*(p+q-2*c) - 8*(c-2*a0))
    (alpha : 8*a0 ≤ p) (beta : 8*b0 ≤ q) :
    32*y ≤ h2+4*h1 := by
  linarith

end Profiles

/- The single statement joining the differential inequality to the
   numerical lower endpoint. Interior smoothness and finite discrepancy
   suffice. The scalar statement allowing infinite discrepancy is immediate. -/
theorem finiteGap {h p q : ℝ → ℝ}
    (hyp : ∀ x ∈ Ioo (1:ℝ) (4^6),
      HasDerivAt h (p (S x)) (S x) ∧ HasDerivAt p (q (S x)) (S x) ∧
      32*h (S x) ≤ q (S x) + 4*p (S x))
    (hi : IntervalIntegrable (fun z => |h (Real.log z / 2) - 1|) volume 1 4) :
    31937160085048 / 10^14 < (∫ z in (1:ℝ)..4, |h (Real.log z / 2) - 1|)/3 := by
  obtain ⟨a,b,c⟩ := cutsExist
  exact lt_of_lt_of_le (fraction c).1 (div_le_div_of_nonneg_right
    (annularLower c (radialConvex hyp) hi) (by norm_num))

/- A constant-norm sum of lifted rotations requires dimension at least
   three in the subspace perpendicular to the negative-mode vector.
   The separate geometric argument supplies the orthogonality. -/
theorem liftedEnergy (n r u v : ℝ) :
    (4/3)*(1+n^2)*u^2*r^2 - 8*n*u*v*r + 24*v^2 =
    (4*(1-n^2)/6+4*n^2/9+2*(1-n^2)/3+20*n^2/9)*u^2*r^2 +
    2*((-8/3)*n-(4/3)*n)*u*v*r + (16+8)*v^2 := by ring

theorem isotropy {a b d k : ℝ} (e1 : a = k) (e2 : b = k)
    (ep : a+b+2*d = 2*k) : a = b ∧ d = 0 :=
  ⟨e1.trans e2.symm,by linarith⟩

/- Subtract the value at any reference point on the link after removing
   the angularly constant term. x and y are sixth powers of radii. -/
theorem separate {k m x y : ℝ} (hne : x ≠ y)
    (e : x*k+m = 0) (f : y*k+m = 0) : k = 0 ∧ m = 0 := by
  have eq : (x-y)*k = 0 := by linarith only [e,f]
  have h := (mul_eq_zero.mp eq).resolve_left (sub_ne_zero.mpr hne)
  exact ⟨h,by simpa [h] using e⟩

theorem rankFour {W : Type*} [AddCommGroup W] [Module ℝ W] [Module.Finite ℝ W]
    (L : (Fin 4 → ℝ) →ₗ[ℝ] W)
    (inner : W → W → ℝ) (hz : inner 0 0 = 0)
    {k m : ℝ} (hk : 0 < k) (hm : 0 < m)
    (gram : ∀ v, inner (L v) (L v) =
      k*(v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2) + m*v 3 ^ 2) :
    4 ≤ Module.finrank ℝ W := by
  have hi : Function.Injective L := by
    intro x y he
    have hu := gram (x-y)
    rw [map_sub,he,sub_self,hz] at hu
    simp only [Pi.sub_apply] at hu
    have ha := mul_nonneg hk.le (sq_nonneg (x 0 - y 0))
    have hb := mul_nonneg hk.le (sq_nonneg (x 1 - y 1))
    have hc := mul_nonneg hk.le (sq_nonneg (x 2 - y 2))
    have hd := mul_nonneg hm.le (sq_nonneg (x 3 - y 3))
    have s0 := (mul_eq_zero.mp (le_antisymm (by linarith) ha)).resolve_left hk.ne'
    have s1 := (mul_eq_zero.mp (le_antisymm (by linarith) hb)).resolve_left hk.ne'
    have s2 := (mul_eq_zero.mp (le_antisymm (by linarith) hc)).resolve_left hk.ne'
    have s3 := (mul_eq_zero.mp (le_antisymm (by linarith) hd)).resolve_left hm.ne'
    funext i
    fin_cases i
    · exact sub_eq_zero.mp (sq_eq_zero_iff.mp s0)
    · exact sub_eq_zero.mp (sq_eq_zero_iff.mp s1)
    · exact sub_eq_zero.mp (sq_eq_zero_iff.mp s2)
    · exact sub_eq_zero.mp (sq_eq_zero_iff.mp s3)
  simpa using LinearMap.finrank_le_finrank_of_injective hi

/- Here a,b are squared normal and tangential energies on the
   boundary, including the coarea weight, e is interior energy and
   r is radius. The boundary and stress estimates use the same
   nonnegative error d, inflated to dominate metric remainders. -/
theorem fluxSlope {e a b d r : ℝ} (he : 0 ≤ e) (hd : 0 ≤ d)
    (boundary : (8-d)*e ≤ r*(2*a+b))
    (stress : (2-d)*e-d*r*(a+b) ≤ r*(b-a)) :
    (6-3*d)*e ≤ r*(a+b) := by
  have f : (18-3*d)*e ≤ (3+d)*(r*(a+b)) := by
    linarith only [boundary,stress]
  apply le_of_mul_le_mul_left _ (by linarith : 0 < 3+d)
  linarith only [f,mul_nonneg (sq_nonneg d) he]

theorem integratedSlope {i j k r t : ℝ} (hr : 0 < r) (ht : 0 < t)
    (h : (6-3*k)*i ≤ r*j) :
    0 ≤ (t/r^6)*(j+((3*k-6)/r)*i) := by
  have q : 0 ≤ j+((3*k-6)/r)*i := by
    apply nonneg_of_mul_nonneg_right _ hr
    field_simp
    linarith
  exact mul_nonneg (by positivity) q

#print axioms connectedGap
#print axioms cubicBounds
#print axioms inverseMoment
#print axioms primitive
#print axioms modelInt
#print axioms evalInt
#print axioms modelDual
#print axioms slopeConvex
#print axioms middle
#print axioms six
#print axioms chord
#print axioms pieces
#print axioms annularLower
#print axioms fraction
#print axioms cutsExist
#print axioms factor
#print axioms signs
#print axioms modelValid
#print axioms sharp
#print axioms ds
#print axioms de
#print axioms dg
#print axioms dg1
#print axioms radialConvex
#print axioms energyInequality
#print axioms finiteGap
#print axioms liftedEnergy
#print axioms isotropy
#print axioms separate
#print axioms rankFour
#print axioms fluxSlope
#print axioms integratedSlope

end ConeEnergy
