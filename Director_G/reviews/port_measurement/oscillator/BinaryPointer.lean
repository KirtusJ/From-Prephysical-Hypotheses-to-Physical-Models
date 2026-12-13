import HalfLoss

/- Scalar consequences of the calibrated Gaussian and vacuum-loss formulas.
   See Binary.md for the physical reduction and attainment constructions. -/
namespace BinaryPointer
open Real MeasureTheory Set
noncomputable section

def J (y : ℝ) := 2 * ∫ u in (0:ℝ)..y, exp (-(u^2))
def score (x y : ℝ) := x * J y + exp (-(y^2))
def G (t : ℝ) := score (t / √π) (t / √π)

lemma dJ (y : ℝ) : HasDerivAt J (2 * exp (-(y^2))) y := by
  have c : Continuous (fun u : ℝ => exp (-(u^2))) := by fun_prop
  exact (intervalIntegral.integral_hasDerivAt_right (c.intervalIntegrable 0 y)
    (c.stronglyMeasurableAtFilter _ _) c.continuousAt).const_mul 2

lemma ds (x y : ℝ) : HasDerivAt (score x) (2*(x-y)*exp (-(y^2))) y := by
  convert ((dJ y).const_mul x).add (((hasDerivAt_id' y).pow 2).neg.exp) using 1
  ring

theorem support (x y : ℝ) : score x y ≤ score x x := by
  have hf : Differentiable ℝ (score x) := fun u => (ds x u).differentiableAt
  rcases le_total y x with h|h
  · refine monotoneOn_of_deriv_nonneg (convex_Iic x) hf.continuous.continuousOn
      hf.differentiableOn ?_ (show y ∈ Iic x from h) (right_mem_Iic) h
    intro z hz
    rw [(ds x z).deriv]
    exact mul_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr
      (show z ∈ Iic x from interior_subset hz))) (exp_pos _).le
  · refine antitoneOn_of_deriv_nonpos (convex_Ici x) hf.continuous.continuousOn
      hf.differentiableOn ?_ (left_mem_Ici) (show y ∈ Ici x from h) h
    intro z hz
    rw [(ds x z).deriv]
    exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos (by norm_num)
      (sub_nonpos.mpr (show z ∈ Ici x from interior_subset hz))) (exp_pos _).le

theorem gaussian (t v w c p q : ℝ) (hv : 0 < v) (hd : 1/4 ≤ v*w-c^2) :
    t * (J (p / √(2*v)) / √π) +
      exp (-(w*p^2-2*c*p*q+v*q^2)/(2*(v*w-c^2))) / (2*√(v*w-c^2)) ≤ G t := by
  have hd' : 0 < v*w-c^2 := by linarith
  have hr : 1 ≤ 2*√(v*w-c^2) := by
    nlinarith [Real.sq_sqrt hd'.le, Real.sqrt_nonneg (v*w-c^2)]
  have e : -(w*p^2-2*c*p*q+v*q^2)/(2*(v*w-c^2)) ≤ -((p/√(2*v))^2) := by
    rw [div_pow, Real.sq_sqrt (by positivity : 0 ≤ 2*v), ← neg_div]
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [sq_nonneg (v*q-c*p)]
  refine le_trans ?_ (support (t/√π) (p/√(2*v)))
  unfold score
  rw [show t * (J (p / √(2*v)) / √π) = t/√π * J (p/√(2*v)) by ring]
  exact add_le_add le_rfl ((div_le_self (exp_pos _).le hr).trans (exp_le_exp.mpr e))

theorem mixture {ι : Type*} (s : Finset ι) (w f : ι → ℝ) (t : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hn : ∑ i ∈ s, w i = 1)
    (hb : ∀ i ∈ s, f i ≤ G t) : ∑ i ∈ s, w i * f i ≤ G t := by
  calc
    _ ≤ ∑ i ∈ s, w i * G t := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (hb i hi) (hw i hi)
    _ = _ := by rw [← Finset.sum_mul, hn, one_mul]

lemma increasing {f d : ℝ → ℝ} (hd : ∀ x, HasDerivAt f (d x) x)
    (h : ∀ x, 0 ≤ x → 0 ≤ d x) (x : ℝ) (hx : 0 ≤ x) : f 0 ≤ f x := by
  have hf : Differentiable ℝ f := fun z => (hd z).differentiableAt
  refine monotoneOn_of_deriv_nonneg (convex_Ici (0:ℝ)) hf.continuous.continuousOn
    hf.differentiableOn ?_ left_mem_Ici (show x ∈ Ici 0 from hx) hx
  intro z hz
  rw [(hd z).deriv]
  exact h z (show z ∈ Ici 0 from interior_subset hz)

lemma expUpper (x : ℝ) (hx : 0 ≤ x) : exp (-x) ≤ 1-x+x^2/2 := by
  have h : ∀ z : ℝ, HasDerivAt (fun y => 1-y+y^2/2-exp (-y)) (-1+z+exp (-z)) z := by
    intro z
    convert (((hasDerivAt_id' z).const_sub 1).add
      (((hasDerivAt_id' z).pow 2).div_const 2)).sub (hasDerivAt_id' z).neg.exp using 1
    ring
  have e := increasing h (fun z _ => by linarith [Real.add_one_le_exp (-z)]) x hx
  norm_num at e
  linarith

lemma jUpper (x : ℝ) (hx : 0 ≤ x) : J x ≤ 2*x-2*x^3/3+x^5/5 := by
  have h : ∀ z : ℝ, HasDerivAt (fun y => 2*y-2*y^3/3+y^5/5-J y)
      (2-2*z^2+z^4-2*exp (-(z^2))) z := by
    intro z
    have i := hasDerivAt_id' z
    convert (((i.const_mul 2).sub (((i.pow 3).const_mul 2).div_const 3)).add
      ((i.pow 5).div_const 5)).sub (dJ z) using 1
    ring
  have e := increasing h (fun z _ => by linarith [expUpper (z^2) (sq_nonneg _)]) x hx
  have j : J 0 = 0 := by simp [J]
  rw [j] at e
  linarith

theorem polynomial (x : ℝ) (hx : 0 ≤ x) :
    score x x ≤ 1+x^2-x^4/6+x^6/30 := by
  have h : ∀ z : ℝ, HasDerivAt (fun y => 1+y^2-y^4/6+y^6/30-score y y)
      (2*z-2*z^3/3+z^5/5-J z) z := by
    intro z
    have i := hasDerivAt_id' z
    convert ((((i.pow 2).const_add 1).sub ((i.pow 4).div_const 6)).add
      ((i.pow 6).div_const 30)).sub ((i.mul (dJ z)).add (i.pow 2).neg.exp) using 1
    ring
  have e := increasing h (fun z hz => sub_nonneg.mpr (jUpper z hz)) x hx
  have j : score 0 0 = 1 := by simp [score]
  rw [j] at e
  linarith

theorem finite_example :
    G (3/2) < 1.644 ∧ (1.65:ℝ) < (3/2)*(744/(391*√(2*π)))+200/391 := by
  constructor
  · let x : ℝ := (3/2)/√π
    have hx : 0 ≤ x := by unfold x; positivity
    have hx2 : x^2 = (3/2:ℝ)^2/π := by unfold x; rw [div_pow, Real.sq_sqrt pi_pos.le]
    have a : 0.716 ≤ x^2 := by rw [hx2, le_div_iff₀ pi_pos]; linarith [pi_lt_d4]
    have b : x^2 ≤ 0.7163 := by rw [hx2, div_le_iff₀ pi_pos]; linarith [pi_gt_d4]
    refine lt_of_le_of_lt (polynomial x hx) ?_
    linarith [pow_le_pow_left₀ (by norm_num) a 2, pow_le_pow_left₀ (sq_nonneg x) b 3]
  · have h : √(2*π) ≤ 2.5067 := by rw [Real.sqrt_le_iff]; constructor <;> linarith [pi_lt_d4]
    have p : 0 < √(2*π) := by positivity
    generalize √(2*π) = u at *
    field_simp
    rw [lt_div_iff₀ (by positivity)]
    linarith

def Q (t : ℝ) := t*(exp (2*t)+1)/(exp (2*t)-1)

theorem common (t : ℝ) (ht : 0 < t) (f : ℝ → ℝ)
    (hf : IntervalIntegrable f volume (-1) 1)
    (hf2 : IntervalIntegrable (fun u => f u ^ 2) volume (-1) 1)
    (hu2 : IntervalIntegrable (fun u => u * f u ^ 2) volume (-1) 1)
    (hn : (∫ u in (-1:ℝ)..1, f u ^ 2) = 2)
    (B : ℝ) (hb : B ≤ ((∫ u in (-1:ℝ)..1, f u) / 2)^2) :
    t * ((∫ u in (-1:ℝ)..1, u * f u ^ 2) / 2) + B ≤ Q t := by
  have e : 0 < exp (2*t)-1 := sub_pos.mpr (Real.one_lt_exp_iff.mpr (by linarith))
  have l : t < Q t := by unfold Q; rw [lt_div_iff₀ e]; linarith
  have r : (Q t+t)/(Q t-t) ≤ exp (2*t) := by
    rw [div_le_iff₀ (sub_pos.mpr l)]
    unfold Q
    field_simp
    exact le_of_eq (by ring)
  exact (add_le_add le_rfl hb).trans (HalfLoss.envelope ht l r f hf hf2 hu2 hn)

theorem leakage (a b a' b' t L D ea eb u v : ℝ) (ht : 0 ≤ t)
    (h : t*a+b ≤ L) (h' : t*a'+b' ≤ L) (ha : a-a' ≤ 2*D)
    (hb : b'-b ≤ 2*D) (hu : u ≤ a+ea) (hv : v ≤ b'+eb) :
    t*u+v ≤ L+t*ea+eb+2*min t 1*D := by
  rcases le_total t 1 with z|z
  · rw [min_eq_left z]
    nlinarith [mul_le_mul_of_nonneg_left ha ht, mul_le_mul_of_nonneg_left hu ht]
  · rw [min_eq_right z]
    nlinarith [mul_le_mul_of_nonneg_left hu ht]

theorem bet (p p₀ q : ℝ) (hp : p ≤ p₀) (h₀ : 0 < p₀) (h₁ : p₀ < 1)
    (hq : p₀ ≤ q) : p*(q/p₀)+(1-p)*((1-q)/(1-p₀)) ≤ 1 := by
  have h := sub_pos.mpr h₁
  field_simp
  rw [div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hq)]

/-- Supporting line for simultaneous sign-threshold offsets. -/
theorem shifted (z δ y : ℝ) (hz : 0 < z) (hδ : 0 ≤ δ) :
    z * exp (2*δ*z+δ^2) * J (y+δ) + exp (-(y^2)) ≤
    z * exp (2*δ*z+δ^2) * J (z+δ) + exp (-(z^2)) := by
  let f := fun s : ℝ => z * exp (2*δ*z+δ^2) * J (s+δ) + exp (-(s^2))
  have hd : ∀ s, HasDerivAt f (2*exp (-(s^2))*(z*exp (2*δ*(z-s))-s)) s := by
    intro s
    have h := (((dJ (s+δ)).comp s ((hasDerivAt_id' s).add_const δ)).const_mul
      (z * exp (2*δ*z+δ^2))).add (((hasDerivAt_id' s).pow 2).neg.exp)
    convert h using 1
    rw [show -(s+δ)^2 = -(s^2) + (2*δ*(z-s)) + (-(2*δ*z+δ^2)) by ring,
      Real.exp_add _ (-(2*δ*z+δ^2)), Real.exp_add (-(s^2)) (2*δ*(z-s)), Real.exp_neg (2*δ*z+δ^2)]
    field_simp
    ring
  have hf : Differentiable ℝ f := fun u => (hd u).differentiableAt
  change f y ≤ f z
  rcases le_total y z with h|h
  · refine monotoneOn_of_deriv_nonneg (convex_Iic z) hf.continuous.continuousOn
      hf.differentiableOn ?_ (show y ∈ Iic z from h) right_mem_Iic h
    intro s hs
    have e : s ≤ z := (show s ∈ Iic z from interior_subset hs)
    have a : 1 ≤ exp (2*δ*(z-s)) := Real.one_le_exp_iff.mpr
      (mul_nonneg (by positivity) (sub_nonneg.mpr e))
    rw [(hd s).deriv]
    exact mul_nonneg (by positivity) (sub_nonneg.mpr (e.trans (le_mul_of_one_le_right hz.le a)))
  · refine antitoneOn_of_deriv_nonpos (convex_Ici z) hf.continuous.continuousOn
      hf.differentiableOn ?_ left_mem_Ici (show y ∈ Ici z from h) h
    intro s hs
    have e : z ≤ s := (show s ∈ Ici z from interior_subset hs)
    have a : exp (2*δ*(z-s)) ≤ 1 := Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonneg_of_nonpos (by positivity) (sub_nonpos.mpr e))
    rw [(hd s).deriv]
    exact mul_nonpos_of_nonneg_of_nonpos (by positivity)
      (sub_nonpos.mpr ((mul_le_of_le_one_right hz.le a).trans e))

/-- Pair positive and negative quadrature values after random reversal.
    The input densities at these positions are r and s. -/
theorem reversal (r s a b : ℝ) (ha : |a| ≤ 1) (hb : |b| ≤ 1) :
    |(a-b)/2*r + (b-a)/2*s| ≤ |r-s| := by
  rw [show (a-b)/2*r + (b-a)/2*s = (a-b)/2*(r-s) by ring, abs_mul]
  apply mul_le_of_le_one_left (abs_nonneg _)
  rw [abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2)]
  linarith [abs_sub a b]

theorem robustG (t y A B : ℝ) (ht : 0 ≤ t)
    (ha : |A| ≤ J |y| / √π) (hb : B ≤ exp (-(y^2))) :
    t*A+B ≤ G t := by
  refine le_trans ?_ (support (t/√π) |y|)
  unfold score
  rw [sq_abs, show t/√π * J |y| = t * (J |y| / √π) by ring]
  exact add_le_add (mul_le_mul_of_nonneg_left ((le_abs_self _).trans ha) ht) hb

/-- Rearrangement of a nonnegative scalar envelope at u and -u.
    Mass and first moment of the amplitude are both unchanged by sorting. -/
theorem sortPair (r s a u : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s) (ha : |a| ≤ u) :
    a*(r^2-s^2) ≤ u*((max r s)^2-(min r s)^2) ∧
    max r s + min r s = r+s ∧ (max r s)^2+(min r s)^2 = r^2+s^2 := by
  rcases le_total r s with h|h
  · rw [max_eq_right h, min_eq_left h]
    refine ⟨?_, add_comm _ _, add_comm _ _⟩
    linarith [mul_le_mul_of_nonneg_right (abs_le.mp ha).1 (sub_nonneg.mpr (pow_le_pow_left₀ hr h 2))]
  · rw [max_eq_left h, min_eq_right h]
    exact ⟨mul_le_mul_of_nonneg_right (abs_le.mp ha).2
      (sub_nonneg.mpr (pow_le_pow_left₀ hs h 2)), rfl, rfl⟩

end
#print axioms reversal
#print axioms robustG
#print axioms sortPair
#print axioms shifted
#print axioms support
#print axioms gaussian
#print axioms mixture
#print axioms polynomial
#print axioms finite_example
#print axioms common
#print axioms leakage
#print axioms bet
end BinaryPointer
