import HalfLoss
open MeasureTheory Set
namespace OddRead
variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- An antisymmetric response to two independent draws from the same law. -/
structure Device (Ω : Type*) [MeasurableSpace Ω] where
  K : Ω → Ω → ℝ
  meas : Measurable (Function.uncurry K)
  skew : ∀ x y, K x y = - K y x
  bound : ∀ x y, |K x y| ≤ 1

noncomputable def avg (μ : Measure Ω) (D : Device Ω) (x : Ω) : ℝ := ∫ y, D.K x y ∂μ

lemma measurable_avg (D : Device Ω) : Measurable (avg μ D) :=
  (StronglyMeasurable.integral_prod_right D.meas.stronglyMeasurable).measurable

lemma abs_avg (D : Device Ω) (x : Ω) : |avg μ D x| ≤ 1 := by
  have h : ∀ᵐ y ∂μ, ‖D.K x y‖ ≤ (1:ℝ) :=
    Filter.Eventually.of_forall fun y => by simpa using D.bound x y
  simpa [avg] using norm_integral_le_of_norm_le (integrable_const (1:ℝ)) h

lemma ib {A : Type*} [MeasurableSpace A] {ν : Measure A} [IsFiniteMeasure ν]
    {g : A → ℝ} (hg : Measurable g) {C : ℝ} (hb : ∀ x, |g x| ≤ C) : Integrable g ν :=
  (integrable_const C).mono' hg.aestronglyMeasurable
    (Filter.Eventually.of_forall fun x => by simpa using hb x)

theorem cut (D : Device Ω) (g : Ω → ℝ) (mg : Measurable g)
    (gb : ∀ x, g x = 0 ∨ g x = 1) :
    (∫ x, g x * avg μ D x ∂μ) ≤ (∫ x, g x ∂μ) * (1 - ∫ x, g x ∂μ) := by
  have bg : ∀ x, |g x| ≤ 1 := by intro x; rcases gb x with e | e <;> simp [e]
  have ig : Integrable g μ := ib mg bg
  have ik : Integrable (Function.uncurry (fun x y => g x * D.K x y)) (μ.prod μ) := by
    refine ib ((mg.comp measurable_fst).mul D.meas) (C:=1) ?_
    rintro ⟨x,y⟩
    change |g x * D.K x y| ≤ 1
    rcases gb x with e|e <;> simp [e,D.bound]
  have ik' : Integrable (Function.uncurry (fun x y => g y * D.K y x)) (μ.prod μ) :=
    ik.swap
  have ir : Integrable (Function.uncurry (fun x y => g x * (1-g y))) (μ.prod μ) :=
    ig.mul_prod ((integrable_const 1).sub ig)
  have ir' : Integrable (Function.uncurry (fun x y => g y * (1-g x))) (μ.prod μ) := ir.swap
  have point : ∀ p : Ω × Ω, g p.1 * D.K p.1 p.2 + g p.2 * D.K p.2 p.1 ≤
      g p.1 * (1-g p.2) + g p.2 * (1-g p.1) := by
    rintro ⟨x,y⟩
    obtain ⟨l,u⟩ := abs_le.mp (D.bound x y)
    have v := D.skew y x
    rcases gb x with a|a <;> rcases gb y with b|b <;> simp only [a,b] <;> linarith
  have cmp := integral_mono (ik.add ik') (ir.add ir') point
  simp only [Pi.add_apply] at cmp
  rw [integral_add ik ik', integral_add ir ir', integral_prod _ ik, integral_prod _ ik',
      integral_prod _ ir, integral_prod _ ir'] at cmp
  simp only [Function.uncurry_apply_pair] at cmp
  rw [integral_integral_swap ik', integral_integral_swap ir'] at cmp
  simp only [integral_const_mul, integral_sub (integrable_const (1:ℝ)) ig,
    integral_const, measureReal_univ_eq_one, one_smul, integral_mul_const] at cmp
  unfold avg
  linarith

theorem hinge (D : Device Ω) (c : ℝ) :
    (∫ x, max (avg μ D x - c) 0 ∂μ) ≤ (1-c)^2/4 := by
  let g : Ω → ℝ := fun x => if c < avg μ D x then 1 else 0
  have mg : Measurable g := Measurable.ite (measurableSet_lt measurable_const
    (measurable_avg D)) measurable_const measurable_const
  have gb : ∀ x, g x = 0 ∨ g x = 1 := by intro x; unfold g; split <;> simp
  have bg : ∀ x, |g x| ≤ 1 := by intro x; rcases gb x with e|e <;> simp [e]
  have ih : Integrable (fun x => g x * avg μ D x) μ := by
    refine ib (mg.mul (measurable_avg D)) (C:=1) ?_
    intro x
    rcases gb x with e|e <;> simp [e,abs_avg]
  have h : (fun x => max (avg μ D x - c) 0) =
      (fun x => g x * avg μ D x - c * g x) := by
    funext x
    unfold g
    split
    · rw [max_eq_left (by linarith : 0 ≤ avg μ D x - c)]; ring
    · rw [max_eq_right (by linarith : avg μ D x - c ≤ 0)]; ring
  rw [h, integral_sub ih ((ib mg bg).const_mul c), integral_const_mul]
  nlinarith [cut (μ:=μ) D g mg gb, sq_nonneg (2*(∫ x, g x ∂μ)-(1-c))]

open HalfLoss

noncomputable def g (t L c : ℝ) := 2*t^2/(weight t L c)^3

lemma cg {t L : ℝ} (ht : 0 < t) (hL : t < L) :
    ContinuousOn (g t L) (Icc (-1) 1) := by
  exact continuousOn_const.div (by unfold weight; fun_prop)
    (fun _ h => pow_ne_zero 3 (weight_pos ht hL h).ne')

lemma represent {t L x : ℝ} (ht : 0 < t) (hL : t < L)
    (hx : x ∈ Icc (-1:ℝ) 1) :
    (∫ c in (-1:ℝ)..1, g t L c * max (x-c) 0) =
      1 / weight t L x - (1 / (L+t) + t/(L+t)^2 * (x+1)) := by
  obtain ⟨hx1,hx2⟩ := hx
  have h : IntervalIntegrable (fun c => g t L c * max (x-c) 0) volume (-1) 1 := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)]
    exact (cg ht hL).mul (by fun_prop)
  have h1 := h.mono_set (show uIcc (-1:ℝ) x ⊆ uIcc (-1:ℝ) 1 by
    rw [uIcc_of_le hx1,uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)]
    exact Icc_subset_Icc le_rfl hx2)
  have h2 := h.mono_set (show uIcc x 1 ⊆ uIcc (-1:ℝ) 1 by
    rw [uIcc_of_le hx2,uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)]
    exact Icc_subset_Icc hx1 le_rfl)
  rw [← intervalIntegral.integral_add_adjacent_intervals h1 h2]
  have e : (∫ c in x..1, g t L c * max (x-c) 0) = ∫ _ in x..1, (0:ℝ) := by
    apply intervalIntegral.integral_congr
    rw [uIcc_of_le hx2]
    intro c hc
    simp [max_eq_right (sub_nonpos.mpr hc.1)]
  rw [e]
  simp only [intervalIntegral.integral_zero, add_zero]
  let F := fun c => 1 / weight t L c + t/(weight t L c)^2 * (x-c)
  have der : ∀ c ∈ uIcc (-1:ℝ) x, HasDerivAt F (g t L c * max (x-c) 0) c := by
    intro c hc
    rw [uIcc_of_le hx1] at hc
    have hw := weight_pos ht hL (show c ∈ Icc (-1:ℝ) 1 from ⟨hc.1,le_trans hc.2 hx2⟩)
    have d : HasDerivAt (weight t L) (-t) c := by
      simpa [weight] using ((hasDerivAt_id' c).const_mul t).const_sub L
    have de := ((hasDerivAt_const c (1:ℝ)).div d hw.ne').add
      (((hasDerivAt_const c t).div (d.pow 2) (pow_ne_zero _ hw.ne')).mul
        ((hasDerivAt_id' c).const_sub x))
    rw [max_eq_left (sub_nonneg.mpr hc.2)]
    convert de using 1
    simp only [g, Nat.cast_ofNat]
    field_simp
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt der h1]
  simp [F,weight]

lemma major {t L : ℝ} (ht : 0 < t) (hL : t < L)
    (h : (L+t)/(L-t) ≤ Real.exp (2*t)) :
    IntervalIntegrable (fun c => g t L c * ((1-c)^2/4)) volume (-1) 1 ∧
    (∫ c in (-1:ℝ)..1, g t L c * ((1-c)^2/4)) ≤
      1 - (1 / (L+t) + t/(L+t)^2) := by
  have ig : IntervalIntegrable (fun c => g t L c * ((1-c)^2/4)) volume (-1) 1 := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)]
    exact (cg ht hL).mul (by fun_prop)
  refine ⟨ig, ?_⟩
  obtain ⟨hi,hi2⟩ := reciprocal ht hL h
  let F := fun c => -(L-t)/(t*weight t L c) + (L-t)^2/(4*t*weight t L c ^ 2)
  have der : ∀ c ∈ uIcc (-1:ℝ) 1,
      HasDerivAt F (g t L c * ((1-c)^2/4) - (1/2)*(1 / weight t L c)) c := by
    intro c hc
    rw [uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)] at hc
    have hw := weight_pos ht hL hc
    have d : HasDerivAt (weight t L) (-t) c := by
      simpa [weight] using ((hasDerivAt_id' c).const_mul t).const_sub L
    have de := ((hasDerivAt_const c (-(L-t))).div (d.const_mul t)
      (mul_ne_zero ht.ne' hw.ne')).add
      ((hasDerivAt_const c ((L-t)^2)).div ((d.pow 2).const_mul (4*t))
        (by positivity : (4:ℝ)*t*weight t L c ^ 2 ≠ 0))
    convert de using 1
    simp only [g, Nat.cast_ofNat]
    field_simp
    unfold weight
    ring
  have hft := intervalIntegral.integral_eq_sub_of_hasDerivAt der (ig.sub (hi.const_mul (1/2)))
  rw [intervalIntegral.integral_sub ig (hi.const_mul (1/2)), intervalIntegral.integral_const_mul] at hft
  have k : F 1 - F (-1) = -(1 / (L+t) + t/(L+t)^2) := by
    have hm : 0 < L-t := by linarith
    have hp : 0 < L+t := by linarith
    simp only [F,weight,mul_one,mul_neg,sub_neg_eq_add]
    field_simp
    ring
  rw [k] at hft
  linarith


/-- The only distributional inputs needed for the analytic comparison. -/
structure Score (μ : Measure Ω) where
  X : Ω → ℝ
  meas : Measurable X
  bound : ∀ x, |X x| ≤ 1
  mean : (∫ x, X x ∂μ) ≤ 0
  stop : ∀ c : ℝ, (∫ x, max (X x-c) 0 ∂μ) ≤ (1-c)^2/4

noncomputable def deviceScore (μ : Measure Ω) [IsProbabilityMeasure μ] (D : Device Ω) :
    Score μ where
  X := avg μ D
  meas := measurable_avg D
  bound := abs_avg D
  mean := by
    simpa using (cut (μ:=μ) D (fun _ => 1) measurable_const (fun _ => Or.inr rfl))
  stop := hinge D

theorem averaged (D : Score μ) {t L : ℝ} (ht : 0 < t) (hL : t < L)
    (h : (L+t)/(L-t) ≤ Real.exp (2*t)) :
    Integrable (fun x => 1 / weight t L (D.X x)) μ ∧
    (∫ x, 1 / weight t L (D.X x) ∂μ) ≤ 1 := by
  let ν := volume.restrict (Ioc (-1:ℝ) 1)
  have hv : ∀ᵐ c ∂ν, c ∈ Icc (-1:ℝ) 1 := by
    filter_upwards [ae_restrict_mem (μ:=volume) (measurableSet_Ioc (a:=(-1:ℝ)) (b:=1))]
      with c hc using ⟨le_of_lt hc.1,hc.2⟩
  let H := fun (x : Ω) c => g t L c * max (D.X x - c) 0
  have hX : ∀ x, D.X x ∈ Icc (-1:ℝ) 1 := fun x => abs_le.mp (D.bound x)
  have iH : Integrable (Function.uncurry H) (μ.prod ν) := by
    obtain ⟨C,hC⟩ := isCompact_Icc.exists_bound_of_continuousOn (cg ht hL)
    have kg : Measurable (g t L) := by unfold g weight; fun_prop
    have ka : Measurable (Function.uncurry H) := by
      exact (kg.comp measurable_snd).mul ((((D.meas).comp measurable_fst).sub
        measurable_snd).max measurable_const)
    refine (integrable_const (C*2)).mono' ka.aestronglyMeasurable ?_
    filter_upwards [(Measure.quasiMeasurePreserving_snd (μ:=μ)).ae hv] with p hp
    unfold Function.uncurry H
    rw [norm_mul]
    apply mul_le_mul (hC _ hp) _ (norm_nonneg _) (le_trans (norm_nonneg _) (hC _ hp))
    rw [Real.norm_eq_abs,abs_of_nonneg (le_max_right _ _)]
    exact max_le (by linarith [(hX p.1).2, hp.1]) (by norm_num)
  obtain ⟨im,hm⟩ := major ht hL h
  rw [intervalIntegral.integral_of_le (by norm_num : (-1:ℝ) ≤ 1)] at hm
  have iq : Integrable (fun c => g t L c * ((1-c)^2/4)) ν :=
    im.1
  have cmp : (∫ x, ∫ c, H x c ∂ν ∂μ) ≤ 1 - (1 / (L+t) + t/(L+t)^2) := by
    rw [integral_integral_swap iH]
    apply le_trans _ hm
    refine integral_mono_ae iH.integral_prod_right iq ?_
    filter_upwards [hv] with c hc
    change (∫ x, g t L c * max (D.X x - c) 0 ∂μ) ≤ g t L c * ((1-c)^2/4)
    rw [integral_const_mul]
    exact mul_le_mul_of_nonneg_left (D.stop c) (by
      have h0 := weight_pos ht hL hc
      unfold g
      positivity)
  have ha : Integrable (D.X) μ := ib (D.meas) (D.bound)
  have hp : 0 < L+t := by linarith
  have ir : Integrable (fun x => 1 / weight t L (D.X x)) μ := by
    have mm : Measurable (D.X) := D.meas
    refine ib (by unfold weight; fun_prop) (C:=1/(L-t)) ?_
    intro x
    have hw := weight_pos ht hL (hX x)
    rw [abs_of_pos (one_div_pos.mpr hw)]
    exact one_div_le_one_div_of_le (by linarith) (by unfold weight; nlinarith [(hX x).2])
  refine ⟨ir, ?_⟩
  have e : (fun x => ∫ c, H x c ∂ν) = (fun x =>
      1 / weight t L (D.X x) - (1/(L+t) + t/(L+t)^2 * (D.X x+1))) := by
    funext x
    have ee := represent ht hL (hX x)
    rw [intervalIntegral.integral_of_le (by norm_num : (-1:ℝ) ≤ 1)] at ee
    exact ee
  have ih : Integrable (fun x => t/(L+t)^2 * (D.X x + 1)) μ :=
    (ha.add (integrable_const _)).const_mul _
  have ia : Integrable (fun x => 1/(L+t) + t/(L+t)^2 * (D.X x + 1)) μ :=
    (integrable_const _).add ih
  rw [e, integral_sub ir ia, integral_add (integrable_const _) ih,
    integral_const_mul, integral_add ha (integrable_const _)] at cmp
  have hzero := D.mean
  simp only [integral_const, measureReal_univ_eq_one, one_smul, one_mul, sub_self] at cmp
  linarith [mul_nonpos_of_nonneg_of_nonpos (by positivity : 0 ≤ t/(L+t)^2) hzero]


/- The spin-conditioned amplitudes have been reflected into a common
    pointer coordinate. E includes the spin label and any purification. -/
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem support (D : Score μ) (F : Ω → E) (hf : Integrable F μ)
    (hi : Integrable (fun x => ‖F x‖^2) μ)
    {t L : ℝ} (ht : 0 < t) (hL : t < L)
    (h : (L+t)/(L-t) ≤ Real.exp (2*t)) :
    t * (∫ x, D.X x * ‖F x‖^2 ∂μ) + ‖∫ x, F x ∂μ‖^2 ≤ L * (∫ x, ‖F x‖^2 ∂μ) := by
  obtain ⟨ir,hr⟩ := averaged (μ:=μ) D ht hL h
  have it : Integrable (fun x => D.X x * ‖F x‖^2) μ :=
    hi.bdd_mul (D.meas).aestronglyMeasurable ⟨1,fun x => by
      simpa using (D.bound x)⟩
  let m := ‖∫ x, F x ∂μ‖
  have mn : 0 ≤ m := norm_nonneg _
  have cm : m ≤ ∫ x, ‖F x‖ ∂μ := norm_integral_le_integral_norm _
  have point : ∀ x, 2*m*‖F x‖ ≤ L*‖F x‖^2 - t*(D.X x * ‖F x‖^2)
        + m^2*(1 / weight t L (D.X x)) := by
    intro x
    have hw := weight_pos ht hL (show D.X x ∈ Icc (-1:ℝ) 1 from abs_le.mp (D.bound x))
    rw [← mul_div_assoc (m^2) 1 _, ← sub_le_iff_le_add', le_div_iff₀ hw]
    unfold weight
    nlinarith only [sq_nonneg ((L-t*D.X x)*‖F x‖-m)]
  have cmp := integral_mono (hf.norm.const_mul (2*m))
    (((hi.const_mul L).sub (it.const_mul t)).add (ir.const_mul (m^2))) point
  have ia : Integrable (fun x => L*‖F x‖^2-t*(D.X x*‖F x‖^2)) μ :=
    (hi.const_mul L).sub (it.const_mul t)
  simp only [Pi.add_apply,Pi.sub_apply] at cmp
  rw [integral_add ia (ir.const_mul (m^2)), integral_sub (hi.const_mul L) (it.const_mul t)] at cmp
  simp only [integral_const_mul] at cmp
  change t*_+m^2 ≤ L*_
  linarith [mul_le_mul_of_nonneg_left hr (sq_nonneg m),mul_le_mul_of_nonneg_left cm mn]

lemma cuts (D : Score μ) (F : Ω → E) (hf : Integrable F μ)
    (hi : Integrable (fun x => ‖F x‖^2) μ) (hn : (∫ x, ‖F x‖^2 ∂μ) = 1)
    {a b : ℝ} (ha : a = ∫ x, D.X x * ‖F x‖^2 ∂μ)
    (hb : b ≤ ‖∫ x, F x ∂μ‖^2) :
    a+b ≤ 1.314 ∧ 4*a+b ≤ 4.003 := by
  constructor
  · have s := support D F hf hi (t:=1) (L:=1.314) (by norm_num) (by norm_num)
      (by have he := exp_bound 2; norm_num at he ⊢; linarith)
    rw [hn] at s
    linarith
  · have s := support D F hf hi (t:=4) (L:=4.003) (by norm_num) (by norm_num)
      (by have he := exp_bound 8; norm_num at he ⊢; linarith)
    rw [hn] at s
    linarith

theorem limits {a b z r c : ℝ} (pa : 0 ≤ a) (pb : 0 ≤ b)
    (h1 : a+b ≤ 1.314) (h4 : 4*a+b ≤ 4.003)
    (ht : a^2 - c^2 + z^2 ≤ 1) (hv : b ≤ (1+r)/2)
    (hz : 0.08 ≤ |z|) (hc : |c| ≤ 0.01) (hr : r ≤ 0.1) :
    2 * Real.sqrt (a^2 + b^2) < 1.994 := by
  have hx := pow_le_pow_left₀ (abs_nonneg c) hc 2
  have hy := pow_le_pow_left₀ (by norm_num) hz 2
  rw [sq_abs] at hx hy
  have top : a ≤ 0.99685 := by nlinarith
  have goal : a^2+b^2 < 0.997^2 := by
    by_cases h : a ≤ 0.764
    · nlinarith
    by_cases h' : a ≤ 0.896
    · nlinarith only [h, h', top, mul_nonneg (sub_nonneg.mpr (le_of_not_ge h)) (sub_nonneg.mpr h'),
        pow_le_pow_left₀ pb (show b ≤ 1.314-a by linarith) 2]
    · nlinarith only [h, h', top, mul_nonneg (sub_nonneg.mpr (le_of_not_ge h')) (sub_nonneg.mpr top),
        pow_le_pow_left₀ pb (show b ≤ 4.003-4*a by linarith) 2]
  have hs := (Real.sqrt_lt (by positivity : 0 ≤ a^2+b^2)
    (by norm_num : (0:ℝ) ≤ 0.997)).mpr goal
  linarith

/-- No assumption of perfect parity. The actual spin calibration is imposed
    on the component transverse to T's axial correlation. -/
theorem calibrated (D : Score μ) (F : Ω → E) (hf : Integrable F μ)
    (hi : Integrable (fun x => ‖F x‖^2) μ) (hn : (∫ x, ‖F x‖^2 ∂μ) = 1)
    {a b z r c : ℝ} (ha : a = ∫ x, D.X x * ‖F x‖^2 ∂μ)
    (hb : b ≤ ‖∫ x, F x ∂μ‖^2) (pa : 0 ≤ a) (pb : 0 ≤ b)
    (ht : a^2 - c^2 + z^2 ≤ 1) (hv : b ≤ (1+r)/2)
    (hz : 0.08 ≤ |z|) (hc : |c| ≤ 0.01) (hr : r ≤ 0.1) :
    2 * Real.sqrt (a^2 + b^2) < 1.994 := by
  obtain ⟨h1,h4⟩ := cuts D F hf hi hn ha hb
  exact limits pa pb h1 h4 ht hv hz hc hr

/-- Each amplitude can be subnormalized. No reflection trick is necessary
    if both signed scores satisfy the integral condition. -/
structure Branch (μ : Measure Ω) (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  D : Score μ
  F : Ω → E
  hf : Integrable F μ
  hi : Integrable (fun x => ‖F x‖^2) μ

noncomputable def Branch.mass (p : Branch μ E) := ∫ x, ‖p.F x‖^2 ∂μ
noncomputable def Branch.a (p : Branch μ E) := ∫ x, p.D.X x * ‖p.F x‖^2 ∂μ
noncomputable def Branch.b (p : Branch μ E) := ‖∫ x, p.F x ∂μ‖^2

theorem combined (p q : Branch μ E) (hn : p.mass + q.mass = 1)
    {a b : ℝ} (ha : a = p.a+q.a) (hb : b ≤ p.b+q.b)
    {t L : ℝ} (ht : 0 < t) (hL : t < L) (h : (L+t)/(L-t) ≤ Real.exp (2*t)) :
    t*a+b ≤ L := by
  have h₁ : t*p.a+p.b ≤ L*p.mass := support p.D p.F p.hf p.hi ht hL h
  have h₂ : t*q.a+q.b ≤ L*q.mass := support q.D q.F q.hf q.hi ht hL h
  rw [ha]
  linarith [congrArg (fun x => L*x) hn]


/-- The normalized difference variable absorbs the quadrature scale into h. -/
noncomputable def oddDetector (h : ℝ → ℝ) (hm : Measurable h) (ho : ∀ x, h (-x) = -h x)
    (hb : ∀ x, |h x| ≤ 1) : Device ℝ where
  K x y := h (x-y)
  meas := hm.comp (measurable_fst.sub measurable_snd)
  skew := by
    intro x y
    rw [← ho, neg_sub]
  bound := fun _ _ => hb _

open scoped InnerProductSpace

/-- This does not require the correlation vectors to be orthogonal. -/
theorem spin_score {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (u v A B : V) (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1) :
    |⟪u, A + B⟫_ℝ + ⟪v, A - B⟫_ℝ| ≤ 2*Real.sqrt (‖A‖^2+‖B‖^2) := by
  have s : ‖A+B‖+‖A-B‖ ≤ 2*Real.sqrt (‖A‖^2+‖B‖^2) := by
    have hp := parallelogram_law_with_norm ℝ A B
    have h := Real.sq_sqrt (show 0 ≤ ‖A‖^2+‖B‖^2 by positivity)
    apply le_of_sq_le_sq _ (by positivity)
    nlinarith only [hp,h,sq_nonneg (‖A+B‖-‖A-B‖)]
  refine (abs_add_le _ _).trans ((add_le_add ?_ ?_).trans s)
  · exact (abs_real_inner_le_norm _ _).trans (mul_le_of_le_one_left (norm_nonneg _) hu)
  · exact (abs_real_inner_le_norm _ _).trans (mul_le_of_le_one_left (norm_nonneg _) hv)

/-- Off-diagonal amplitude bound for a transverse spin component.
    x and y are the two squared component norms. -/
theorem transverse (x y q a c z : ℝ) (hn : x+y = 1) (hz : x-y = z)
    (hc : q^2 ≤ x*y) (ha : a^2-c^2 = 4*q^2) : a^2-c^2+z^2 ≤ 1 := by
  nlinarith [congrArg (fun r : ℝ => r^2) hn,congrArg (fun r : ℝ => r^2) hz]

/-- Projections onto the vacuum of a subset of modes can be refined
    by a further positive effect. The spin imbalance is a difference
    of two nonnegative masses, each bounded by its own spin population. -/
theorem effect (x y b r v : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hu : x ≤ (1+r)/2) (hl : y ≤ (1+r)/2)
    (hb : b = |x-y|) (hv : x+y ≤ v) : b ≤ v ∧ b ≤ (1+r)/2 := by
  rw [hb]
  constructor <;> rw [abs_le] <;> constructor <;> linarith

theorem chsh {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (u v A B : V) (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1)
    (D : Device Ω) (F : Ω → E) (hf : Integrable F μ)
    (hi : Integrable (fun x => ‖F x‖^2) μ) (hn : (∫ x, ‖F x‖^2 ∂μ) = 1)
    {z r c : ℝ} (ha : ‖A‖ = ∫ x, avg μ D x * ‖F x‖^2 ∂μ)
    (hb : ‖B‖ ≤ ‖∫ x, F x ∂μ‖^2)
    (ht : ‖A‖^2 - c^2 + z^2 ≤ 1) (hp : ‖B‖ ≤ (1+r)/2)
    (hz : 0.08 ≤ |z|) (hc : |c| ≤ 0.01) (hr : r ≤ 0.1) :
    |⟪u, A + B⟫_ℝ + ⟪v, A - B⟫_ℝ| < 1.994 :=
  lt_of_le_of_lt (spin_score u v A B hu hv)
    (calibrated (deviceScore μ D) F hf hi hn ha hb (norm_nonneg _) (norm_nonneg _) ht hp hz hc hr)

/-- Calibrated result allowing separate positive and negative response laws.
    For a balanced non-odd bin the Gaussian comparison producing Score
    is a paper input. For an odd bin it is proved above by deviceScore. -/
theorem balanced {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (u v A B : V) (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1)
    (p q : Branch μ E) (hn : p.mass + q.mass = 1)
    {z r c : ℝ} (ha : ‖A‖ = p.a+q.a) (hb : ‖B‖ ≤ p.b+q.b)
    (ht : ‖A‖^2 - c^2 + z^2 ≤ 1) (hp : ‖B‖ ≤ (1+r)/2)
    (hz : 0.08 ≤ |z|) (hc : |c| ≤ 0.01) (hr : r ≤ 0.1) :
    |⟪u, A + B⟫_ℝ + ⟪v, A - B⟫_ℝ| < 1.994 := by
  apply lt_of_le_of_lt (spin_score u v A B hu hv)
  apply limits (norm_nonneg _) (norm_nonneg _) _ _ ht hp hz hc hr
  · have s := combined p q hn ha hb (t:=1) (L:=1.314) (by norm_num) (by norm_num)
      (by have he := exp_bound 2; norm_num at he ⊢; linarith)
    linarith
  · exact combined p q hn ha hb (t:=4) (L:=4.003) (by norm_num) (by norm_num)
      (by have he := exp_bound 8; norm_num at he ⊢; linarith)

/-- Correcting a small vacuum bias produces an admissible bounded response. -/
theorem center (h m : ℝ) (hh : |h| ≤ 1) : |(h-m)/(1+|m|)| ≤ 1 := by
  rw [abs_div, abs_of_pos (by positivity : 0 < 1+|m|), div_le_iff₀ (by positivity)]
  linarith [abs_sub h m]

theorem calibration (c z m : ℝ) (hc : |c| ≤ 0.0099)
    (hz : |z| ≤ 0.1) (hm : |m| ≤ 0.001) : |(c-m*z)/(1+|m|)| ≤ 0.01 := by
  rw [abs_div, abs_of_pos (by positivity : 0 < 1+|m|), div_le_iff₀ (by positivity)]
  have e := abs_sub c (m*z)
  rw [abs_mul] at e
  nlinarith [abs_nonneg m]

/-- Fixed spin axes. Only the quadrature vector changes under recentering. -/
theorem tolerance {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (u v A B R : V) (m : ℝ) (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1)
    (ha : ‖A‖ ≤ 1) (hr : ‖R‖ ≤ 0.1) (hm : |m| ≤ 0.001)
    (h : |⟪u, A + B⟫_ℝ + ⟪v, A - B⟫_ℝ| < 1.994) :
    let Y := (1+|m|) • A + m • R
    |⟪u, Y + B⟫_ℝ + ⟪v, Y - B⟫_ℝ| < 1.9962 := by
  let Δ := |m| • A + m • R
  have hΔ : ‖Δ‖ ≤ 0.0011 := by
    have b := norm_add_le (|m| • A) (m • R)
    rw [norm_smul,norm_smul,Real.norm_eq_abs,Real.norm_eq_abs,abs_abs] at b
    unfold Δ
    nlinarith [abs_nonneg m]
  have d : |⟪u, Δ⟫_ℝ + ⟪v, Δ⟫_ℝ| ≤ 0.0022 := by
    have t := abs_add_le ⟪u, Δ⟫_ℝ ⟪v, Δ⟫_ℝ
    nlinarith [abs_real_inner_le_norm u Δ, abs_real_inner_le_norm v Δ, norm_nonneg Δ]
  have e : (1+|m|) • A + m • R = A + Δ := by
    simp [Δ,add_smul,add_assoc]
  dsimp only
  rw [e,show A + Δ + B = A+B+Δ by abel,show A + Δ - B = A-B+Δ by abel,
    inner_add_right,show ⟪v, A-B+Δ⟫_ℝ = ⟪v, A-B⟫_ℝ + ⟪v, Δ⟫_ℝ by rw [inner_add_right],
    add_add_add_comm]
  exact lt_of_le_of_lt (abs_add_le _ _) (by linarith)

#print axioms center
#print axioms calibration
#print axioms tolerance
#print axioms balanced
#print axioms combined
#print axioms cut
#print axioms hinge
#print axioms represent
#print axioms major
#print axioms averaged
#print axioms support
#print axioms oddDetector
#print axioms spin_score
#print axioms transverse
#print axioms effect
#print axioms chsh

end OddRead
