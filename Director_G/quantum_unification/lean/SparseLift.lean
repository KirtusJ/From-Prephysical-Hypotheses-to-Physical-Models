import GaussMove

namespace SparseLift
open Finset
noncomputable section

/- a and b are the extreme square roots of normalized Born entries in a
   cell of diameter h. Inputs to the first two statements come from the
   Lipschitz norm bound and the polarization estimate. -/
theorem enters {h a b x y : ℝ} (hp : 0 < h)
    (lip : b ≤ a+h) (pos : 0 ≤ b) (upper : x ≤ b^2+h^2)
    (lower : a^2-h^2 ≤ y) (mark : 16*h^2 < x) :
    4*h^2 ≤ y := by
  have hb : 7*h/2 ≤ b := by
    by_contra! hn
    nlinarith [sq_nonneg h]
  nlinarith [sq_nonneg (a-5*h/2)]

theorem sparse {h a b x : ℝ} (hp : 0 < h)
    (lip : b ≤ a+h) (pos : 0 ≤ b)
    (lower : a^2-h^2 ≤ x) (mark : x ≤ 16*h^2) :
    b^2 ≤ 36*h^2 := by
  have ha : a ≤ 5*h := by
    by_contra! hn
    nlinarith [sq_nonneg (a-5*h)]
  nlinarith [sq_nonneg (6*h-b)]

theorem clip_range {ι : Type} (s : Finset ι) (r p : ι → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ p i) (unit : ∑ i ∈ s, p i = 1)
    {a b : ℝ} (ba : b ≤ a)
    (sep : ∀ i ∈ s, a < r i → ∀ j ∈ s, b ≤ r j) :
    let delta := max ((∑ i ∈ s, p i*r i) - b) 0 - ∑ i ∈ s, p i * max (r i - a) 0
    0 ≤ delta ∧ delta ≤ a-b ∧ ((∀ i ∈ s, a ≤ r i) → delta = a-b) := by
  let R := ∑ i ∈ s, p i*r i
  let Y := ∑ i ∈ s, p i * max (r i - a) 0
  have comp (c : ℝ) : ∑ i ∈ s, p i * (r i - c) = R - c := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul, unit, one_mul, R]
  have y0 : 0 ≤ Y :=
    sum_nonneg fun i hi => mul_nonneg (pos i hi) (le_max_right _ _)
  have y1 : R - a ≤ Y := by
    rw [← comp]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (le_max_left _ _) (pos i hi)
  change 0 ≤ max (R - b) 0 - Y ∧ max (R - b) 0 - Y ≤ a-b ∧
    ((∀ i ∈ s, a ≤ r i) → max (R - b) 0 - Y = a-b)
  refine ⟨?_,?_,?_⟩
  · by_cases ex : ∃ i ∈ s, a < r i
    · obtain ⟨i,hi,h⟩ := ex
      apply sub_nonneg.mpr
      apply le_trans _ (le_max_left _ _)
      rw [← comp]
      apply sum_le_sum
      intro j hj
      exact mul_le_mul_of_nonneg_left
        (max_le (by linarith) (sub_nonneg.mpr (sep i hi h j hj))) (pos j hj)
    · push_neg at ex
      have : Y=0 := sum_eq_zero fun i hi => by
        rw [max_eq_right (sub_nonpos.mpr (ex i hi)), mul_zero]
      rw [this, sub_zero]
      exact le_max_right _ _
  · rw [sub_le_iff_le_add]
    exact max_le (by linarith) (by linarith)
  · intro full
    have eq : Y = R - a := by
      rw [← comp]
      exact sum_congr rfl fun i hi => by rw [max_eq_left (sub_nonneg.mpr (full i hi))]
    rw [max_eq_left (by linarith : 0 ≤ R-b)]
    linarith

theorem bernoulli (n : ℕ) {u : ℝ} (hi : u ≤ 1) :
    1 - n*u ≤ (1-u)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    nlinarith [mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hi),
      mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) (sq_nonneg u)]

theorem correction (n : ℕ) {u : ℝ} (hi : u ≤ 1)
    (few : n*u ≤ 1/2) : 1/2 ≤ (1-u)^n ∧
      0 ≤ 1/(2*(1-u)^n) ∧ 1/(2*(1-u)^n) ≤ 1 ∧
      ∀ q : ℝ, (1-(1-2*q))*(1-u)^n*(1/(2*(1-u)^n)) = q := by
  have h : 1/2 ≤ (1-u)^n := by linarith [bernoulli n hi]
  have pos : 0 < 2*(1-u)^n := by linarith
  refine ⟨h,div_nonneg zero_le_one pos.le,(div_le_iff₀ pos).mpr (by linarith),?_⟩
  intro q
  rw [← mul_div_assoc, div_eq_iff pos.ne']
  ring

theorem thin {p q ρ a b : ℝ} (mass : q*ρ=p) :
    q*(ρ*a+(1-ρ)*b) = p*a+(q-p)*b := by
  rw [← mass]
  ring

theorem fallback {y y' s s' α β z d : ℝ} (change : s'-s = z-d) :
    (α*y' - s'*β) - (α*y-s*β) = α*(y'-y) + (d-z)*β := by
  rw [show s'=s+(z-d) by linarith]
  ring

#print axioms enters
#print axioms sparse
#print axioms clip_range
#print axioms bernoulli
#print axioms correction
#print axioms thin
#print axioms fallback
end
end SparseLift
