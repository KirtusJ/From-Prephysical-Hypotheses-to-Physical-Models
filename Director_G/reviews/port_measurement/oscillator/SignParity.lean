import Mathlib

/- Analytic certificates for the parity and sign threshold.
   The optical reduction, Gaussian hypercontractivity and changes of
   variables are separate inputs, detailed in Edge.md. -/
namespace SignParity
open Real MeasureTheory
noncomputable section

theorem boundary (η : ℝ) (h' : η < 1) :
    (η/(1-η))^2 ≤ 2 ↔ η ≤ 2-√2 := by
  rw [div_pow, div_le_iff₀ (pow_pos (sub_pos.mpr h') 2)]
  have a := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have b := Real.sqrt_nonneg 2
  constructor
  · intro e
    by_contra! n
    nlinarith [mul_pos (show 0 < √2-(2-η) by linarith)
      (show 0 < √2+(2-η) by linarith)]
  · intro e
    nlinarith [mul_nonneg (show 0 ≤ (2-η)-√2 by linarith)
      (show 0 ≤ (2-η)+√2 by linarith)]

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}

theorem angular (a : Ω → ℝ) (ha : ∀ i, 1 ≤ a i)
    (x y : ℝ) (hxy : x ≤ y)
    (hx : Integrable (fun i => exp (-x * a i)) μ)
    (hy : Integrable (fun i => exp (-y * a i)) μ) :
    exp y * (∫ i, exp (-y * a i) ∂μ) ≤ exp x * (∫ i, exp (-x * a i) ∂μ) := by
  rw [← integral_const_mul, ← integral_const_mul]
  apply integral_mono (hy.const_mul _) (hx.const_mul _)
  intro i
  simp only [Pi.le_def, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  nlinarith [mul_nonneg (sub_nonneg.mpr hxy) (sub_nonneg.mpr (ha i))]

def ratio (u v x F : ℝ) := exp ((1-1/u)*x) * F^(1-v/2)

theorem ratio_order (u v x y F G : ℝ) (hu : 0 < u) (hv : v ≤ 2) (huv : u*v ≤ 2)
    (hxy : x ≤ y) (hf : 0 < F) (hg : 0 < G) (h : exp y * G ≤ exp x * F) :
    ratio u v y G ≤ ratio u v x F := by
  have a := Real.log_le_log (by positivity) h
  rw [Real.log_mul (by positivity) hg.ne', Real.log_mul (by positivity) hf.ne',
    Real.log_exp, Real.log_exp] at a
  have b : v/2 ≤ 1/u := by rw [le_div_iff₀ hu]; nlinarith
  unfold ratio
  apply (Real.log_le_log_iff (by positivity) (by positivity)).mp
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_exp, Real.log_exp, Real.log_rpow hg, Real.log_rpow hf]
  linarith [mul_le_mul_of_nonneg_left a (show 0 ≤ 1-v/2 by linarith),
    mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr hxy)]

/-- Anti-correlated change of density on the folded reference law. -/
theorem compare_density [IsProbabilityMeasure μ] (r g : Ω → ℝ)
    (hr : Integrable r μ) (hg : Integrable g μ) (hrg : Integrable (fun i => r i * g i) μ)
    (hn : ∫ i, r i ∂μ = 1)
    (h : ∀ i j, (r i - r j)*(g i - g j) ≤ 0) :
    ∫ i, r i * g i ∂μ ≤ ∫ i, g i ∂μ := by
  let I := ∫ i, r i * g i ∂μ
  let J := ∫ i, g i ∂μ
  have s : ∀ j, I + r j * g j ≤ g j + r j * J := by
    intro j
    have e := integral_mono (hrg.add (integrable_const (r j*g j)))
      ((hr.mul_const (g j)).add (hg.const_mul (r j)))
      (show ∀ i, r i*g i+r j*g j ≤ r i*g j+r j*g i from fun i => by linarith [h i j])
    simp only [Pi.add_apply, integral_add hrg (integrable_const _),
      integral_add (hr.mul_const _) (hg.const_mul _), integral_mul_const,
      integral_const_mul, integral_const, Measure.real, measure_univ, ENNReal.toReal_one, one_smul, hn, one_mul] at e
    exact e
  have e := integral_mono ((integrable_const I).add hrg) (hg.add (hr.mul_const J)) s
  simp only [Pi.add_apply, integral_add (integrable_const _) hrg,
    integral_add hg (hr.mul_const _), integral_mul_const, integral_const,
    Measure.real, measure_univ, ENNReal.toReal_one, one_smul, hn, one_mul] at e
  change I + I ≤ J + J at e
  change I ≤ J
  linarith

theorem mobius (z c : ℝ) (h : 0 < 1-c*z) :
    1-((z-c)/(1-c*z))^2 = (1-c^2)*(1-z^2)/(1-c*z)^2 := by
  field_simp
  ring

theorem weighted (w m t v : ℝ) (hw : 0 < w) (hm : 0 ≤ m)
    (ht : 0 < t) (ht' : t < 1) (e : v*(1-t)=t) :
    m^t ≤ t*(w*m)+(1-t)*w^(-v) := by
  have a := Real.geom_mean_le_arith_mean2_weighted ht.le (sub_pos.mpr ht').le
    (mul_nonneg hw.le hm) (Real.rpow_nonneg hw.le (-v)) (by ring)
  rw [Real.mul_rpow hw.le hm, ← Real.rpow_mul hw.le,
      show -v*(1-t) = -t by linarith, Real.rpow_neg hw.le] at a
  have b : 0 < w^t := by positivity
  field_simp at a
  exact a

theorem ou_step (w m : Ω → ℝ) (t v B : ℝ) (ht : 0 < t) (ht' : t < 1)
    (e : v*(1-t)=t) (hw : ∀ i, 0 < w i) (hm : ∀ i, 0 ≤ m i)
    (ha : Integrable (fun i => w i*m i) μ)
    (hb : Integrable (fun i => (w i)^(-v)) μ)
    (hc : Integrable (fun i => (m i)^t) μ)
    (hon : ∫ i, w i*m i ∂μ = 1)
    (hbeta : ∫ i, (w i)^(-v) ∂μ ≤ 1)
    (hB : 0 ≤ B) (nelson : B^t ≤ ∫ i, (m i)^t ∂μ) : B ≤ 1 := by
  have a := integral_mono hc ((ha.const_mul t).add (hb.const_mul (1-t)))
    (show ∀ i, (m i)^t ≤ t*(w i*m i)+(1-t)*(w i)^(-v) from
      fun i => weighted _ _ _ _ (hw i) (hm i) ht ht' e)
  simp only [Pi.add_apply, integral_add (ha.const_mul _) (hb.const_mul _),
    integral_const_mul, hon] at a
  apply (Real.rpow_le_rpow_iff hB (by norm_num : (0:ℝ) ≤ 1) ht).mp
  rw [Real.one_rpow]
  linarith [mul_le_mul_of_nonneg_left hbeta (sub_pos.mpr ht').le]

theorem squeeze (u v : ℝ) (hu : 0 < u) (hv : 0 < v) (h : 2 < u*v) :
    ∃ z : ℝ, 0 < z ∧ 2/(v+z) < u/(1+u*z) := by
  let z := (u*v-2)/(2*u)
  have hz : 0 < z := div_pos (by linarith) (by positivity)
  have e : (2*u)*z = u*v-2 := by unfold z; field_simp
  refine ⟨z,hz,?_⟩
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith

/-- C includes the squared visibility of any residual branch coherence. -/
theorem finite_witness (α β C : ℝ) (hd : β < α) (hc : 0 < C) :
    ∃ D : ℝ, 0 < D ∧ ∀ a b : ℝ, 1-a^2 ≤ exp (-α*D) →
      b^2 = C*exp (-β*D) → 1 < a^2+b^2 := by
  let D := 1/(C*(α-β))
  have h : 0 < α-β := sub_pos.mpr hd
  have d : 0 < D := by unfold D; positivity
  have e : C*((α-β)*D) = 1 := by unfold D; field_simp
  have p : 1 < C * exp ((α-β)*D) := by
    linarith [mul_le_mul_of_nonneg_left (Real.add_one_le_exp ((α-β)*D)) hc.le]
  refine ⟨D,d,?_⟩
  intro a b ha hb
  have l := mul_lt_mul_of_pos_right p (exp_pos (-α*D))
  rw [one_mul, mul_assoc, ← Real.exp_add, show (α-β)*D+-α*D = -β*D by ring] at l
  linarith

theorem pair_order (v x y : ℝ) (hv : 0 < v) (hx : 0 ≤ x) (hxy : x ≤ y) (hy : y < 1) :
    (1-x)^(-v)+(1+x)^(-v) ≤ (1-y)^(-v)+(1+y)^(-v) := by
  let f := fun z : ℝ => (1-z)^(-v)+(1+z)^(-v)
  have d : ∀ z ∈ Set.Icc x y, HasDerivAt f
      (v*((1-z)^(-v-1)-(1+z)^(-v-1))) z := by
    intro z hz
    have a : 0 < 1-z := by linarith [hz.2]
    have b : 0 < 1+z := by linarith [hz.1]
    have i := hasDerivAt_id' z
    convert (((i.const_sub 1).rpow_const (p := -v) (Or.inl a.ne')).add
      ((i.const_add 1).rpow_const (p := -v) (Or.inl b.ne'))) using 1
    ring
  have c : ContinuousOn f (Set.Icc x y) := fun z hz => (d z hz).continuousAt.continuousWithinAt
  refine monotoneOn_of_deriv_nonneg (convex_Icc x y) c
    (fun z hz => (d z (interior_subset hz)).differentiableAt.differentiableWithinAt)
    ?_ (Set.left_mem_Icc.mpr hxy) (Set.right_mem_Icc.mpr hxy) hxy
  intro z hz
  have h : z ∈ Set.Icc x y := interior_subset hz
  rw [(d z h).deriv]
  apply mul_nonneg hv.le
  exact sub_nonneg.mpr (Real.rpow_le_rpow_of_nonpos (by linarith [h.2])
    (by linarith [h.1]) (by linarith))

/-- Intertwining on the two spin sectors. A is odd, T is the unsigned
    parity multiplier and P is reflection. The original lower component
    is reflected in this embedding. -/
theorem block {V : Type*} [AddCommGroup V] [Module ℝ V]
    (P A T : V →ₗ[ℝ] V) (pp : ∀ x, P (P x) = x)
    (pa : ∀ x, A (P x) = -P (A x)) (pt : ∀ x, T (P x) = P (T x))
    (c s ε : ℝ) (he : ε^2 = 1) (x : V) :
    let y := ε • P x
    let b := c • A x + (ε*s) • T x
    (c • A x + s • T (P y), s • T (P x) - c • A y) = (b, ε • P b) := by
  dsimp only
  simp only [map_smul, map_add, pp, pa, pt, smul_neg, sub_neg_eq_add, smul_add, smul_smul]
  rw [show ε * (ε*s) = s by rw [← mul_assoc, ← sq, he, one_mul],
    mul_comm s ε, mul_comm c ε, add_comm (s • P (T x))]

theorem record_threshold (a b visibility : ℝ) (h : 0 < b) (hv : 0 ≤ visibility)
    (ha : 0 ≤ 1-a^2) :
    1 < a^2 + (visibility*b)^2 ↔ √(1-a^2)/b < visibility := by
  rw [div_lt_iff₀ h, Real.sqrt_lt ha (by positivity)]
  constructor <;> intro e <;> linarith

end
#print axioms pair_order
#print axioms block
#print axioms record_threshold
#print axioms boundary
#print axioms angular
#print axioms ratio_order
#print axioms compare_density
#print axioms mobius
#print axioms weighted
#print axioms ou_step
#print axioms squeeze
#print axioms finite_witness
end SignParity
