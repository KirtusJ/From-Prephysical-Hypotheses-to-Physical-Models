import Mathlib

/- A record table has one pair of signs and two number bits at every leaf.
   The six-source inequality does not assume Hilbert-space effects.
   See Table.md for the optical implementation and observable aggregation. -/
namespace RecordTable
open Real
noncomputable section

def cost (w : ℝ) (click : Bool) (vac one : ℝ) : ℝ :=
  w^2*vac + if click then one/16 + 15*vac else one

/-- plus and minus are equal superpositions. up and down use amplitude
    ratios +16 and -16. e, ep and em bound local mixture residuals. -/
theorem leaf (w : ℝ) (click : Bool) (vac one plus minus up down e ep em : ℝ)
    (hw : w = -1 ∨ w = 0 ∨ w = 1)
    (ho : 0 ≤ one)
    (hp : 0 ≤ plus) (hm : 0 ≤ minus) (hu : 0 ≤ up) (hd : 0 ≤ down)
    (h : plus + minus - vac - one ≤ e)
    (ht : 257*up + 16*minus - 256*vac - one - 16*plus ≤ ep)
    (hb : 257*down + 16*plus - 256*vac - one - 16*minus ≤ em) (e0 : 0 ≤ e) (ep0 : 0 ≤ ep) (em0 : 0 ≤ em) :
    w*(plus-minus) ≤ cost w click vac one + e + (ep+em)/16 := by
  rcases hw with rfl|rfl|rfl <;> cases click <;> norm_num [cost] <;> linarith

theorem pooled {ι : Type*} (s : Finset ι)
    (w : ι → ℝ) (click : ι → Bool) (vac one plus minus up down : ι → ℝ)
    (hw : ∀ i ∈ s, w i = -1 ∨ w i = 0 ∨ w i = 1)
    (hn : ∀ i ∈ s, 0 ≤ vac i ∧ 0 ≤ one i ∧ 0 ≤ plus i ∧
      0 ≤ minus i ∧ 0 ≤ up i ∧ 0 ≤ down i)
    (h : ∀ i ∈ s, plus i + minus i = vac i + one i)
    (ht : ∀ i ∈ s, 257*up i + 16*minus i = 256*vac i + one i + 16*plus i)
    (hb : ∀ i ∈ s, 257*down i + 16*plus i = 256*vac i + one i + 16*minus i) :
    ∑ i ∈ s, w i*(plus i-minus i) ≤ ∑ i ∈ s, cost (w i) (click i) (vac i) (one i) := by
  apply Finset.sum_le_sum
  intro i hi
  obtain ⟨_,b,c,d,e,f⟩ := hn i hi
  have z := leaf _ (click i) (vac i) _ _ _ _ _ 0 0 0 (hw i hi) b c d e f
    (by linarith [h i hi])
    (by linarith [ht i hi])
    (by linarith [hb i hi]) le_rfl le_rfl le_rfl
  simpa using z

theorem equal_thirds :
    (0.046:ℝ) < 2*√(2/(3*π)) - (1/2 + 1/3 + (2/3)/16) := by
  have a : (0.4605:ℝ) < √(2/(3*π)) := by
    rw [Real.lt_sqrt (by norm_num : (0:ℝ) ≤ 0.4605), lt_div_iff₀ (by positivity)]
    linarith [Real.pi_lt_d4]
  linarith

/-- Number-background and count probabilities are absolute probabilities. -/
theorem robust (L S Q V δ : ℝ) (hl : 2*√(2/(3*π)) - δ ≤ L)
    (hs : S ≤ 1/2 + δ) (hq : Q ≤ 1/3 + δ) (hv : V ≤ δ)
    (hδ : δ ≤ 1/400) :
    S + Q + (1-Q)/16 + 15*V < L := by
  linarith [equal_thirds]

/-- Real quadrature component of a positive two-level effect.
    The discriminant hypothesis follows from positivity. -/
theorem effect_leaf (x y c w : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hc : c^2 ≤ x*y) :
    2*w*c - w^2*x ≤ y := by
  rcases hx.eq_or_lt with h|h
  · subst x
    have : c = 0 := by nlinarith
    simpa [this] using hy
  · apply le_of_mul_le_mul_left _ h
    nlinarith [sq_nonneg (w*x-c)]

/-- A table on the vacuum/single-quantum sector. The hypotheses are
    projections onto observed moments, after eliminating zero-vacuum leaves. -/
theorem necessary {ι : Type*} (s : Finset ι) (x y c w : ι → ℝ) (a b d : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ x i ∧ 0 ≤ y i ∧ (c i)^2 ≤ x i*y i)
    (hm : ∑ i ∈ s, w i*c i = a^2+b^2)
    (hs : ∑ i ∈ s, (w i)^2*x i = a^2+b^2)
    (hn : ∑ i ∈ s, y i = d) :
    a^2+b^2 ≤ d := by
  have h : ∑ i ∈ s, (2*w i*c i - (w i)^2*x i) ≤ ∑ i ∈ s, y i := by
    apply Finset.sum_le_sum
    intro i hi
    obtain ⟨p,q,r⟩ := hp i hi
    exact effect_leaf _ _ _ _ p q r
  simp_rw [mul_assoc (2:ℝ)] at h
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hm, hs, hn] at h
  linarith

/-- Four times the no-count leaf quadratic form for real amplitudes.
    Apply to both real and imaginary parts for a complex vector. -/
theorem constructive (a b s t d x y : ℝ) (hs : s^2 = 1) (ht : t^2 = 1)
    (h : a^2+b^2 ≤ d) :
    0 ≤ x^2 + 2*(a*s+b*t)*x*y+(d+2*a*b*s*t)*y^2 := by
  have e : (a*s+b*t)^2 = a^2+b^2+2*a*b*s*t := by
    rw [add_sq, mul_pow, mul_pow, hs, ht]
    ring
  have z := mul_nonneg (sub_nonneg.mpr h) (sq_nonneg y)
  nlinarith [sq_nonneg (x+(a*s+b*t)*y), congrArg (fun u => u*y^2) e]

theorem threshold (η L : ℝ) :
    2*η/π + 2*L/π ≤ 1-η-L ↔ η+L ≤ π/(π+2) := by
  rw [← add_div, div_le_iff₀ Real.pi_pos, le_div_iff₀ (by positivity)]
  constructor <;> intro e <;> linarith

theorem different :
    (1/3:ℝ) ≤ (1-1/3)/2 ∧ π/(π+2) < (1/3:ℝ)+1/3 := by
  refine ⟨by norm_num, ?_⟩
  rw [div_lt_iff₀ (by positivity)]
  linarith [Real.pi_lt_four]

/-- For a product spin-mode output let p denote spin-1 probability,
    q nonvacuum probability, x and y the local means. -/
theorem product_memory (p q x y : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) (hq : 0 ≤ q)
    (hx : x^2 ≤ 4*p*(1-p)) (hy : y^2 ≤ 4*q) :
    x*y ≤ 4*((1-p)*q)+p := by
  have a := mul_le_mul hx hy (sq_nonneg y) (by nlinarith)
  have b := mul_nonneg (sub_nonneg.mpr hp') hq
  nlinarith [sq_nonneg (4*((1-p)*q)-p)]

theorem memory_example : (0.17:ℝ) < √(2/(3*π)) * (√7/4) - 1/8 := by
  have a : (0.4605:ℝ) < √(2/(3*π)) := by linarith [equal_thirds]
  have b : (2.64:ℝ) < √7 := by rw [Real.lt_sqrt (by norm_num : (0:ℝ) ≤ 2.64)]; norm_num
  nlinarith

/-- A finite-sector witness for a common retained vacuum label. -/
theorem bell_sector (k d q : ℝ) (hq : 0 < q) :
    1 < 4*q*(1-q)*k^2 + (1-2*d*q)^2 ↔ q*(k^2-d^2) < k^2-d := by
  constructor
  · intro h
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_left hn hq.le]
  · intro h
    nlinarith [mul_lt_mul_of_pos_left h hq]

theorem loss_fraction (η L θ : ℝ) (hL : L < 1) :
    η / (1-L) ≤ θ ↔ η ≤ θ*(1-L) := div_le_iff₀ (sub_pos.mpr hL)

/-- Sum of the three one-sided mixture error budgets. -/
theorem tv_budget (D ep em e loss : ℝ) (h : loss ≤ e+(ep+em)/16)
    (h0 : e ≤ 2*D) (hp : ep ≤ 273*D) (hm : em ≤ 273*D) :
    loss ≤ 36.125*D := by linarith

/-- Any quadratic-form response on the two-level input respects all
    three preparation equalities, for either sign of the cross term. -/
theorem equivalent_sources (x y z : ℝ) :
    let f := fun r : ℝ => (r^2*x + 2*r*y + z)/(1+r^2)
    f 1 + f (-1) = x + z ∧
    257*f 16 + 16*f (-1) = 256*x + z + 16*f 1 ∧
    257*f (-16) + 16*f 1 = 256*x + z + 16*f (-1) := by
  dsimp only
  constructor
  · ring
  · constructor <;> ring

/-- Couple two arbitrary complete response distributions at one hidden state.
    The rows can each contain an entire adaptive measurement history. -/
theorem pair_responses {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (a : ι → ℝ) (b : κ → ℝ) (ha : ∑ i ∈ s, a i = 1) (hb : ∑ j ∈ t, b j = 1) :
    (∀ i, ∑ j ∈ t, a i*b j = a i) ∧ (∀ j, ∑ i ∈ s, a i*b j = b j) := by
  constructor
  · intro i
    rw [← Finset.mul_sum, hb, mul_one]
  · intro j
    rw [← Finset.sum_mul, ha, one_mul]

end
#print axioms tv_budget
#print axioms equivalent_sources
#print axioms pair_responses
#print axioms loss_fraction
#print axioms bell_sector
#print axioms memory_example
#print axioms leaf
#print axioms pooled
#print axioms equal_thirds
#print axioms robust
#print axioms effect_leaf
#print axioms necessary
#print axioms constructive
#print axioms threshold
#print axioms different
#print axioms product_memory
end RecordTable
