import FixedLevel
import Mathlib.Tactic.FieldSimp

namespace Routes
open Finset
noncomputable section
set_option maxHeartbeats 600000
variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- Only the displayed comparisons are needed. Basis rates are common
    across labels, including all phases of the occupied one. A legal row
    at level zero has a single Gaussian unit and zeros elsewhere. -/
structure Readout (K : ℕ) (p : ℕ → Row ι → ι → ℝ) (b : ℝ) : Prop where
  normalized : ∀ k, k ≤ K → ∀ x, level k x → ∑ i, p k x i = 1
  basis : ∀ x, level 0 x → ∀ i, p 0 x i =
    if wt (x i) = 0 then b else 1 - ((Fintype.card ι : ℝ)-1) * b
  same : ∀ k, k < K → ∀ z, level k z → ∀ i,
    p (k+1) (fun l => lift (z l)) i = p k z i
  first : 1 ≤ K → ∀ x, level 1 x → ∀ i j,
    wt (x i) = 1 → wt (x j) = 1 → p 1 x i = p 1 x j
  spectator : ∀ k, k ≤ K → ∀ x, level k x → ∀ {i j}, i ≠ j → ∀ {u v},
    pair (x i) (x j) u v → ∀ l, l ≠ i → l ≠ j →
    p k x l = p k (edit x i j u v) l

/-- Residual after clearing denominators. -/
def err (p : ℕ → Row ι → ι → ℝ) (b : ℝ) (k : ℕ) (x : Row ι) (i : ι) :=
  2^k * (p k x i - b) - (1 - Fintype.card ι * b) * wt (x i)

variable {K : ℕ} {p : ℕ → Row ι → ι → ℝ} {b : ℝ}

omit [DecidableEq ι] in
theorem baseWeight {x : Row ι} (h : level 0 x) (i : ι) :
    wt (x i) = 0 ∨ wt (x i) = 1 := by
  classical
  have s := single_le_sum (s:=univ) (f:=fun j => wt (x j))
      (fun j _ => wt_nonneg _) (mem_univ i)
  have l := wt_nonneg (x i)
  unfold level at h
  rw [pow_zero] at h
  change wt (x i) ≤ ∑ j, wt (x j) at s
  rw [h] at s
  omega

theorem err_zero_base (P : Readout K p b) (x : Row ι) (h : level 0 x) (i : ι) :
    err p b 0 x i = 0 := by
  unfold err
  rw [P.basis _ h i]
  rcases baseWeight h i with e|e
  · rw [e]
    norm_num
  · rw [e]
    norm_num
    ring

theorem err_total (P : Readout K p b) (k : ℕ) (hk : k ≤ K) (x : Row ι) (h : level k x) :
    ∑ i, err p b k x i = 0 := by
  have w : ∑ i, (wt (x i) : ℝ) = 2^k := by
    unfold level at h
    exact_mod_cast h
  simp only [err, sum_sub_distrib, ← mul_sum, P.normalized k hk x h, w,
    sum_const, card_univ, nsmul_eq_mul]
  ring

theorem err_lift (P : Readout K p b) {k : ℕ} (hk : k < K) {x : Row ι} (h : level k x)
    (i : ι) : err p b (k+1) (fun l => lift (x l)) i = 2 * err p b k x i := by
  unfold err
  simp only [P.same k hk x h i, lift_wt, Int.cast_mul, Int.cast_ofNat, pow_succ]
  ring

theorem err_zero (size : 4 ≤ Fintype.card ι) (P : Readout K p b)
    (k : ℕ) (hk : k ≤ K) : ∀ x, level k x → ∀ i, err p b k x i = 0 := by
  induction k with
  | zero => exact err_zero_base P
  | succ k ih =>
    have R : Residual (k+1) (err p b (k+1)) := by
      refine ⟨err_total P _ hk, ?_, ?_, ?_⟩
      · intro x hx f i
        obtain ⟨z,hz,ze⟩ := down_level hx f
        rw [ze, err_lift P hk hz, ih (by omega) z hz, mul_zero]
      · intro one x hx i j a c
        have k0 : k = 0 := by omega
        subst k
        unfold err
        rw [P.first hk x hx i j a c, a, c]
      · intro x hx i j d u v h l di dj
        unfold err
        rw [P.spectator _ hk _ hx d h l di dj, edit_l x di dj]
    exact fun _ hx i => fixed_zero size R hx i

/-- Four labels suffice at any finite resolution, without parallel products,
    positivity, unused slots, limiting continuity, or arbitrary real gates. -/
theorem four_labels (size : 4 ≤ Fintype.card ι) (P : Readout K p b)
    {k : ℕ} (hk : k ≤ K) {x : Row ι} (h : level k x) (i : ι) :
    p k x i = b + (1 - Fintype.card ι * b) * (wt (x i) : ℝ) / 2^k := by
  have e := err_zero size P k hk x h i
  unfold err at e
  have nz : (2:ℝ)^k ≠ 0 := by positivity
  field_simp
  linarith

theorem calibrated (size : 4 ≤ Fintype.card ι) (P : Readout K p 0)
    {k : ℕ} (hk : k ≤ K) {x : Row ι} (h : level k x) (i : ι) :
    p k x i = (wt (x i) : ℝ) / 2^k := by
  simpa using four_labels size P hk h i

#print axioms err_zero
#print axioms four_labels
#print axioms calibrated
end
end Routes
