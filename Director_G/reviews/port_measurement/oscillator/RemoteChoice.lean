import Mathlib

/- Scalar and finite-event parts of Three.md. Optical and Hilbert-space
   reductions, the flow existence theorem and dual interpretations are in prose. -/
namespace RemoteChoice
open Real
noncomputable section
variable {ι : Type*}

/-- On a fixed local assignment the true categorical label alone
    pays at least the click term. Other labels cannot reduce the cost. -/
theorem local_bound [DecidableEq ι] (s : Finset ι) (i : ι) (hi : i ∈ s)
    (d : Bool) (b : ι → Bool) :
    (if d then (1:ℝ) else 0) ≤
      ∑ j ∈ s, ((if j = i ∧ b j = false then (1:ℝ) else 0) +
        (if d = true ∧ b j = true then 1 else 0)) := by
  let f (j : ι) : ℝ := (if j = i ∧ b j = false then 1 else 0) +
    (if d = true ∧ b j = true then 1 else 0)
  have a : ∀ j ∈ s, 0 ≤ f j := by intro j _; unfold f; split_ifs <;> norm_num
  refine le_trans ?_ (Finset.single_le_sum a hi)
  cases d <;> cases e : b i <;> simp [f,e]

/-- Distributing a rank-one click among the output capacities. -/
theorem allocation (s : Finset ι) (c : ι → ℝ) (τ : ℝ) (ht : 0 < τ)
    (hc : ∀ i ∈ s, 0 ≤ c i) :
    (∃ p : ι → ℝ, (∀ i ∈ s, 0 ≤ p i ∧ p i ≤ c i) ∧ ∑ i ∈ s, p i = τ) ↔
    τ ≤ ∑ i ∈ s, c i := by
  constructor
  · rintro ⟨p,hp,h⟩
    rw [← h]
    exact Finset.sum_le_sum (fun i hi => (hp i hi).2)
  · intro h
    have hC := ht.trans_le h
    refine ⟨fun i => (τ / ∑ j ∈ s, c j) * c i, ?_, ?_⟩
    · intro i hi
      exact ⟨mul_nonneg (by positivity) (hc i hi),
        mul_le_of_le_one_left (hc i hi) ((div_le_one hC).mpr h)⟩
    · rw [← Finset.mul_sum, div_mul_cancel₀ _ hC.ne']

/-- Strict finite witness, without taking a limit in the Bell score. -/
theorem rank_witness (s : Finset ι) (c h : ι → ℝ) (τ : ℝ) (ht : 0 < τ)
    (hc : ∀ i ∈ s, 0 ≤ c i) (hh : ∀ i ∈ s, 0 ≤ h i)
    (gap : ∑ i ∈ s, c i < τ) :
    ∃ t : ℝ, 0 < t ∧ ∑ i ∈ s, (c i+τ*t*h i)/(1+t*h i) < τ := by
  let H := ∑ i ∈ s, h i
  let C := ∑ i ∈ s, c i
  have hH : 0 ≤ H := Finset.sum_nonneg hh
  have g : 0 < τ-C := sub_pos.mpr gap
  let t := (τ-C)/(1+τ*H)
  have a : 0 < t := by unfold t; positivity
  have e : t*(1+τ*H) = τ-C := div_mul_cancel₀ _ (by positivity)
  refine ⟨t,a,?_⟩
  calc
    _ ≤ ∑ i ∈ s, (c i+τ*t*h i) := by
      apply Finset.sum_le_sum
      intro i hi
      have m := hh i hi
      exact div_le_self (add_nonneg (hc i hi) (by positivity)) (by linarith [mul_nonneg a.le m])
    _ < τ := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum]
      change C + τ*t*H < τ
      linarith

/-- The infimum for a nonzero vacuum entry of a real qubit effect. -/
theorem capacity (x y z t : ℝ) (hx : 0 < x) :
    (∀ r : ℝ, 0 ≤ x*r^2 + 2*y*r + z - t) ↔ t ≤ z-y^2/x := by
  have a : y^2/x * x = y^2 := div_mul_cancel₀ _ hx.ne'
  constructor
  · intro h
    have w := h (-y/x)
    have u : x*(-y/x)^2 + 2*y*(-y/x) = -(y^2/x) := by
      field_simp
      ring
    rw [u] at w
    linarith
  · intro h r
    apply le_of_mul_le_mul_left _ hx
    nlinarith [sq_nonneg (x*r+y), mul_le_mul_of_nonneg_right h hx.le]

/-- Sets on the source side of a two-choice flow cut. -/
theorem cover_cut (click left label right : Prop) :
    click → (click ∧ ¬left) ∨ (left ∧ ¬label) ∨ (label ∧ ¬right) ∨ (click ∧ right) := by
  tauto

theorem binary_order (τ : ℝ) :
    4*(τ/π)/3 ≤ 1-τ ↔ τ ≤ 3*π/(3*π+4) := by
  rw [le_div_iff₀ (by positivity)]
  have p := Real.pi_pos
  rw [← mul_div_assoc, div_div, div_le_iff₀ (by positivity)]
  constructor <;> intro e <;> linarith

theorem optical_gap (τ : ℝ) :
    1-2*(τ/π) < τ ↔ π/(π+2) < τ := by
  rw [div_lt_iff₀ (by positivity)]
  have p := Real.pi_pos
  rw [← mul_div_assoc, sub_lt_comm, lt_div_iff₀ p]
  constructor <;> intro e <;> linarith

theorem thirds : π/(π+2) < 2/3 ∧ (2:ℝ)/3 < 3*π/(3*π+4) := by
  rw [div_lt_iff₀ (by positivity), lt_div_iff₀ (by positivity)]
  constructor <;> linarith [Real.pi_lt_four, Real.pi_gt_three]

/-- Closed optical score from the six signed event contributions. -/
def score (q τ k h r : ℝ) :=
  τ*q - q*(1/2-k^2) -
    2*((q*(1+2*k^2)+h^2*(1-q)-4*h*k*r)/(4*(1+h^2)) + τ*q*h^2/(1+h^2))

theorem gap_formula (q τ k h r : ℝ) :
    2*(1+h^2)*score q τ k h r =
      4*h*k*r-2*q*(1-τ)-h^2*(1+2*q*(τ-k^2)) := by
  unfold score
  have p : 0 < 1+h^2 := by positivity
  field_simp
  ring

theorem calibrated :
    (0.0025:ℝ) < score (1/16) (2/3) (√(2/(3*π))) (1/5) (√15/16) := by
  have a : (0.46065:ℝ) < √(2/(3*π)) := by
    rw [Real.lt_sqrt (by norm_num : (0.46065:ℝ) ≥ 0), lt_div_iff₀ (by positivity)]
    linarith [Real.pi_lt_d4]
  have b : (3.8729:ℝ) < √15 := by
    rw [Real.lt_sqrt (by norm_num : (0:ℝ) ≤ 3.8729)]
    norm_num
  have e := gap_formula (1/16) (2/3) (√(2/(3*π))) (1/5) (√15/16)
  nlinarith [mul_le_mul a.le b.le (by norm_num) (by positivity),
    pow_le_pow_left₀ (by norm_num) a.le 2]

/-- Any pair of setting-conditioned tables with fixed marginals
    must pay twice the one-cell change in total variation. -/
theorem tv_cell (x y z : ℝ) (h : x+y+z=0) :
    2*x ≤ |x|+|y|+|z| := by
  linarith [le_abs_self x, neg_le_abs y, neg_le_abs z]

theorem price (p u v w a b c D : ℝ) (h : a+b+c=p)
    (ha : a ≤ u) (hb : 2*(b-v) ≤ D) (hc : 2*(c-w) ≤ D) :
    p-u-v-w ≤ D := by linarith

theorem ranges (r s t δ : ℝ) (h : δ ≤ r+s) (i : δ ≤ s+t) (j : δ ≤ t+r) :
    3*δ/2 ≤ r+s+t := by linarith

/-- Fill a deficit with every coordinate increment capped at half. -/
theorem filling (r s t δ : ℝ) (hδ : 0 ≤ δ)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (h : δ ≤ r+s) (i : δ ≤ s+t) (j : δ ≤ t+r) :
    ∃ x y z : ℝ, 0 ≤ x ∧ x ≤ r ∧ x ≤ δ/2 ∧ 0 ≤ y ∧ y ≤ s ∧ y ≤ δ/2 ∧
      0 ≤ z ∧ z ≤ t ∧ z ≤ δ/2 ∧ x+y+z = δ := by
  by_cases a : r ≤ δ/2
  · exact ⟨r,δ/2,δ/2-r,by repeat' first | constructor | linarith⟩
  by_cases b : s ≤ δ/2
  · exact ⟨δ/2,s,δ/2-s,by repeat' first | constructor | linarith⟩
  exact ⟨δ/2,δ/2,0,by repeat' first | constructor | linarith⟩

theorem polygon (n t τ : ℝ) (hn : 0 < n) (ht : t = 1/(2*n)) (hτ : 0 < τ) :
    n * (τ*t/(1+t)) < τ := by
  have ht0 : 0 < t := by rw [ht]; positivity
  have h : 2*n*t = 1 := by rw [ht]; field_simp
  rw [← mul_div_assoc, div_lt_iff₀ (by positivity)]
  nlinarith [congrArg (fun a => a*τ) h, mul_pos hτ ht0]

theorem ns_bound (d c : ℝ) (hn : 0 ≤ c) (h : 3*d-2 ≤ c) : d-c ≤ 2/3 := by
  linarith

theorem mixture_cost (d a b w : ℝ) (ha : a ≤ 0) (hb : b ≤ 2/3)
    (hw : 0 ≤ w) (hw' : w ≤ 1) (h : d = (1-w)*a + w*b) : 3*d/2 ≤ w := by
  nlinarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hw') ha,
    mul_le_mul_of_nonneg_left hb hw]

/-- CHSH in event probabilities, with no-signalling marginals.
    The right-hand side is exactly the capacity of a network cut. -/
def corr (u v joint : ℝ) := 1-2*u-2*v+4*joint

theorem cut_identity (d i b c db dc ib ic : ℝ) :
    corr d b db - corr d c dc + corr i b ib + corr i c ic ≤ 2 ↔
    d ≤ (d-db) + (b-ib) + (i-ic) + dc := by
  unfold corr
  constructor <;> intro e <;> linarith

/-- Glue the two remote outcomes conditional on one table cell.
    This applies both to the click flows and the residual capacities. -/
theorem glue {κ : Type*} (s : Finset ι) (t : Finset κ)
    (a : ι → ℝ) (b : κ → ℝ) (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ j ∈ t, 0 ≤ b j)
    (h : ∑ i ∈ s, a i = ∑ j ∈ t, b j) :
    ∃ g : ι → κ → ℝ, (∀ i ∈ s, ∀ j ∈ t, 0 ≤ g i j) ∧
      (∀ i ∈ s, ∑ j ∈ t, g i j = a i) ∧ (∀ j ∈ t, ∑ i ∈ s, g i j = b j) := by
  have p := Finset.sum_nonneg ha
  rcases p.eq_or_lt with e|e
  · refine ⟨fun _ _ => 0, fun _ _ _ _ => le_rfl, ?_, ?_⟩
    · intro i hi
      simpa using le_antisymm (ha i hi) ((Finset.single_le_sum ha hi).trans e.ge)
    · intro j hj
      simpa using le_antisymm (hb j hj) ((Finset.single_le_sum hb hj).trans (e.trans h).ge)
  · refine ⟨fun i j => a i*b j/(∑ i ∈ s, a i), ?_, ?_, ?_⟩
    · intro i hi j hj
      exact div_nonneg (mul_nonneg (ha i hi) (hb j hj)) e.le
    · intro i _
      rw [← Finset.sum_div, ← Finset.mul_sum, ← h, mul_div_cancel_right₀ _ e.ne']
    · intro j _
      rw [← Finset.sum_div, ← Finset.sum_mul, mul_comm, mul_div_cancel_right₀ _ e.ne']

end
#print axioms cut_identity
#print axioms glue
#print axioms ns_bound
#print axioms mixture_cost
#print axioms polygon
#print axioms local_bound
#print axioms allocation
#print axioms rank_witness
#print axioms capacity
#print axioms cover_cut
#print axioms binary_order
#print axioms optical_gap
#print axioms thirds
#print axioms gap_formula
#print axioms calibrated
#print axioms tv_cell
#print axioms price
#print axioms ranges
#print axioms filling
end RemoteChoice
