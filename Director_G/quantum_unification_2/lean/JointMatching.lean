import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr

namespace JointMatching

/- Independent analytic part of a rectangular residual certificate.
   Coordinates have already been divided by their radii. -/
open Metric
open scoped NNReal
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {f : E → E} {P : E →ₗ[ℝ] E} {k : ℝ}

def step (P : E →ₗ[ℝ] E) (f : E → E) (x : E) : E := x - P (f x)

structure Controls (P : E →ₗ[ℝ] E) (f : E → E) (k : ℝ) : Prop where
  lower : 0 ≤ k
  upper : k < 1
  image : ∀ x, ‖x‖ ≤ 1 → ‖step P f x‖ ≤ k
  lip : ∀ x y, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 →
    dist (step P f x) (step P f y) ≤ k * dist x y

theorem lower_slope (c : Controls P f k) (x y : E)
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    (1 - k) * dist x y ≤ ‖P (f x - f y)‖ := by
  have a := c.lip x y hx hy
  rw [dist_eq_norm] at a
  have b := norm_add_le (step P f x - step P f y) (P (f x - f y))
  have e : step P f x - step P f y + P (f x - f y) = x - y := by
    simp only [step, map_sub]
    abel
  rw [e, ← dist_eq_norm] at b
  linarith

theorem unique_target (c : Controls P f k) (x y : E)
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) (he : f x = f y) : x = y := by
  by_contra h
  have a := lower_slope c x y hx hy
  rw [he, sub_self, map_zero, norm_zero] at a
  exact (not_lt_of_ge a) (mul_pos (sub_pos.mpr c.upper) (dist_pos.mpr h))

variable [FiniteDimensional ℝ E]

theorem range_ball (c : Controls P f k) (z : E) (hz : ‖z‖ ≤ 1 - k) :
    ∃ x, ‖x‖ ≤ 1 ∧ P (f x) = z := by
  let g : E → E := fun x => step P f x + z
  have hs : Set.MapsTo g (closedBall 0 1) (closedBall 0 1) := by
    intro x hx
    rw [mem_closedBall, dist_zero_right] at hx ⊢
    exact (norm_add_le _ _).trans ((add_le_add (c.image x hx) hz).trans (by linarith))
  let K : ℝ≥0 := ⟨k,c.lower⟩
  have hc : ContractingWith K (hs.restrict g _ _) := by
    refine ⟨NNReal.coe_lt_one.mp c.upper,lipschitzWith_iff_dist_le_mul.mpr ?_⟩
    intro x y
    change dist (step P f x + z) (step P f y + z) ≤ k * dist x.val y.val
    rw [dist_add_right]
    exact c.lip _ _ (by simpa only [mem_closedBall, dist_zero_right] using x.property)
      (by simpa only [mem_closedBall, dist_zero_right] using y.property)
  obtain ⟨x,hx,hfix,_⟩ := ContractingWith.exists_fixedPoint'
    isClosed_closedBall.isComplete hs hc (mem_closedBall_self (by norm_num : (0:ℝ) ≤ 1))
    (edist_ne_top _ _)
  refine ⟨x,by simpa only [mem_closedBall, dist_zero_right] using hx,?_⟩
  change x - P (f x) + z = x at hfix
  exact add_left_cancel (a := x - P (f x)) (by rw [sub_add_cancel, hfix])


theorem bijective_left (c : Controls P f k) : Function.Bijective P := by
  have onto : Function.Surjective P := by
    intro y
    let r : ℝ := (1-k) / (‖y‖+1)
    have hr : 0 < r := div_pos (sub_pos.mpr c.upper) (by positivity)
    have hbound : ‖r • y‖ ≤ 1-k := by
      rw [norm_smul,Real.norm_eq_abs,abs_of_pos hr]
      calc
        _ ≤ r * (‖y‖+1) := (mul_le_mul_of_nonneg_left (by linarith) hr.le)
        _ = _ := div_mul_cancel₀ _ (by positivity)
    obtain ⟨x,_,hx⟩ := range_ball c (r • y) hbound
    exact ⟨r⁻¹ • f x, by rw [map_smul,hx,inv_smul_smul₀ hr.ne']⟩
  exact ⟨LinearMap.injective_iff_surjective.mpr onto,onto⟩

theorem solution_in_box (c : Controls P f k) (b : E) (hb : ‖P b‖ ≤ 1-k) :
    ∃! x, ‖x‖ ≤ 1 ∧ f x = b := by
  obtain ⟨x,hx,he⟩ := range_ball c (P b) hb
  have ha := (bijective_left c).1 he
  exact ⟨x,⟨hx,ha⟩,fun y hy => unique_target c _ _ hy.1 hx (hy.2.trans ha.symm)⟩

theorem zero_in_box (c : Controls P f k) :
    ∃! x, ‖x‖ ≤ 1 ∧ f x = 0 :=
  solution_in_box c 0 (by rw [map_zero, norm_zero]; exact (sub_pos.mpr c.upper).le)


/-- Each row gets its own allowance for the center error. -/
theorem from_rows {ι : Type*} [Fintype ι]
    {Q : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)} {F : (ι → ℝ) → (ι → ℝ)}
    {k : ℝ} (hk : 0 ≤ k) (hk' : k < 1) (r : ι → ℝ)
    (hr : ∀ i, 0 ≤ r i)
    (hb : ∀ i, ‖step Q F 0 i‖ + r i ≤ k)
    (h : ∀ x y, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 → ∀ i,
      ‖step Q F x i - step Q F y i‖ ≤ r i * ‖x-y‖) : Controls Q F k := by
  refine ⟨hk,hk',?_,?_⟩
  · intro x hx
    apply (pi_norm_le_iff_of_nonneg hk).mpr
    intro i
    have a := h x 0 hx (by simp) i
    rw [sub_zero] at a
    have b := a.trans (mul_le_mul_of_nonneg_left hx (hr i))
    rw [mul_one] at b
    have d := norm_add_le (step Q F x i - step Q F 0 i) (step Q F 0 i)
    rw [sub_add_cancel] at d
    linarith [hb i]
  · intro x y hx hy
    rw [dist_eq_norm,dist_eq_norm]
    apply (pi_norm_le_iff_of_nonneg (mul_nonneg hk (norm_nonneg _))).mpr
    intro i
    exact (h x y hx hy i).trans (mul_le_mul_of_nonneg_right
      (by linarith [hb i,norm_nonneg (step Q F 0 i)]) (norm_nonneg _))

theorem row_estimate {ι : Type*} [Fintype ι] (x y b a : ι → ℝ)
    (e : ∀ j, ‖b j‖ ≤ a j) :
    ‖∑ j, b j * (x j-y j)‖ ≤ (∑ j, a j) * ‖x-y‖ := by
  refine (norm_sum_le _ _).trans ?_
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro j _
  rw [norm_mul]
  exact mul_le_mul (e j) (norm_le_pi_norm (x-y) j) (norm_nonneg _) ((norm_nonneg _).trans (e j))


/- Matching at Q=X, with inverse couplings multiplied by 8π².
   a=log(X/M_HC), b=log(X/M_Sigma), d=8π²η. -/
section Gauge
variable {x y z g a b d : ℝ}

theorem gauge_projections (hx : x = g + (2/5)*a - d)
    (hy : y = g+2*b-3*d) (hz : z = g+a+3*b+2*d) :
    -5*x+3*y+2*z = 12*b ∧ -x+3*y-2*z = -(12/5)*a-12*d ∧
    5*x+3*y-2*z = 6*g-18*d := by
  rw [hx,hy,hz]
  exact ⟨by ring,by ring,by ring⟩

theorem reconstruct_couplings (hk : -5*x+3*y+2*z = 12*b)
    (hj : -x+3*y-2*z = -(12/5)*a-12*d) (hs : 5*x+3*y-2*z = 6*g-18*d) :
    x = g + (2/5)*a - d ∧ y = g+2*b-3*d ∧ z = g+a+3*b+2*d := by
  exact ⟨by linarith,by linarith,by linarith⟩

theorem eliminate_scale (hk : -5*x+3*y+2*z = 12*b)
    (hj : -x+3*y-2*z = -(12/5)*a-12*d) :
    (4/15)*(-5*x+12*y-7*z) = (12/5)*(b/3-a)-12*d := by
  linear_combination (1/15)*hk+hj

theorem mssm_one_loop_independence (s : ℝ) :
    -5*(x-33/5*s)+12*(y-s)-7*(z+3*s) = -5*x+12*y-7*z := by ring

theorem correction_exceeds_residual (x y z t w : ℝ)
    (hx : 23/100 ≤ x) (hy : 36/100 ≤ y) (hz : 57/100 ≤ z)
    (ht : t ≤ 1/2) (hw : 0 < w) (hw' : w ≤ 4/100)
    (p : ℝ) (hp : 0 < p) (hp' : p ≤ 158) :
    2*w < (24*z - 6*t + 25*y + (9/5)*x)/p ∧
    2*w < (24*z)/p := by
  constructor <;> rw [lt_div_iff₀ hp] <;> nlinarith [mul_nonneg (sub_nonneg.mpr hp') hw.le]

end Gauge

#print axioms lower_slope
#print axioms unique_target
#print axioms range_ball
#print axioms bijective_left
#print axioms solution_in_box
#print axioms zero_in_box
#print axioms from_rows
#print axioms row_estimate
#print axioms gauge_projections
#print axioms reconstruct_couplings
#print axioms eliminate_scale
#print axioms mssm_one_loop_independence
#print axioms correction_exceeds_residual

end JointMatching
