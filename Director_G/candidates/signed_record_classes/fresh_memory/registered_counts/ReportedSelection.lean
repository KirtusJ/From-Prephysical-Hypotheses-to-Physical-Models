import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Outcome-dependent erasure of a reported distribution

The probability before erasure is p i. A keep probability may depend on the
reported outcome i, and on the measurement setting in the shared-law results.
The resulting probability per original launch is p i * keep i. Zero efficiency
specifies zero retained mass; it yields no observed conditional distribution.
-/

namespace ReportedSelection

variable {ι S : Type*}

/-- Exact representation of a target subdistribution by stochastic erasure. -/
def Reproduces (p mass : ι → ℝ) : Prop :=
  ∃ keep : ι → ℝ, (∀ i, 0 ≤ keep i ∧ keep i ≤ 1) ∧
    ∀ i, p i * keep i = mass i

theorem submass_iff (p mass : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (hm : ∀ i, 0 ≤ mass i) :
    Reproduces p mass ↔ ∀ i, mass i ≤ p i := by
  constructor
  · rintro ⟨keep, valid, exactMass⟩ i
    rw [← exactMass i]
    simpa using mul_le_mul_of_nonneg_left (valid i).2 (hp i)
  · intro dominated
    refine ⟨fun i => mass i / p i, ?_, ?_⟩
    · intro i
      refine ⟨div_nonneg (hm i) (hp i), ?_⟩
      by_cases hz : p i = 0
      · simp [hz]
      · exact (div_le_one (lt_of_le_of_ne (hp i) (Ne.symm hz))).mpr (dominated i)
    · intro i
      by_cases hz : p i = 0
      · have zero : mass i = 0 := le_antisymm ((dominated i).trans_eq hz) (hm i)
        simp [hz, zero]
      · rw [mul_comm, div_mul_cancel₀ _ hz]

/-- For normalized q the target per launch is η times its conditional law. -/
theorem fixed_efficiency_iff (p q : ι → ℝ) (η : ℝ) (hη : 0 ≤ η)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) :
    Reproduces p (fun i => η * q i) ↔ ∀ i, η*q i ≤ p i :=
  submass_iff p _ hp (fun i => mul_nonneg hη (hq i))

/-- A normalized conditional law really retains total mass η. -/
theorem total_retained [Fintype ι] (p q keep : ι → ℝ) (η : ℝ)
    (hq : ∑ i, q i = 1) (exactMass : ∀ i, p i * keep i = η*q i) :
    ∑ i, p i * keep i = η := by
  simp only [exactMass, ← Finset.mul_sum, hq, mul_one]

/-- A common complete reported law p; erasures are chosen per setting. -/
def Shared [Fintype ι] (mass : S → ι → ℝ) : Prop :=
  ∃ p : ι → ℝ, (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧
    ∀ s, Reproduces p (mass s)

/-- Pointwise attained maxima always exist for finitely many nonempty settings. -/
theorem finite_envelope [Fintype S] [Nonempty S] (mass : S → ι → ℝ) :
    ∃ M : ι → ℝ, (∀ s i, mass s i ≤ M i) ∧ ∀ i, ∃ s, mass s i = M i := by
  classical
  have winners : ∀ i, ∃ s, ∀ t, mass t i ≤ mass s i := by
    intro i
    obtain ⟨s, _, winner⟩ := Finset.exists_max_image Finset.univ (fun t => mass t i)
      Finset.univ_nonempty
    exact ⟨s, fun t => winner t (Finset.mem_univ t)⟩
  choose chooseMax maxAt using winners
  exact ⟨fun i => mass (chooseMax i) i, fun s i => maxAt i s,
    fun i => ⟨chooseMax i, rfl⟩⟩

/-- Common p exists exactly when the sum of the per-outcome envelope is at
most one. This version also allows setting-dependent efficiency in mass. -/
theorem shared_iff_envelope [Fintype ι] [Nonempty ι] (mass : S → ι → ℝ) (M : ι → ℝ)
    (hm : ∀ s i, 0 ≤ mass s i) (upper : ∀ s i, mass s i ≤ M i)
    (attained : ∀ i, ∃ s, mass s i = M i) :
    Shared mass ↔ (∑ i, M i) ≤ 1 := by
  classical
  constructor
  · rintro ⟨p, hp, norm, keep⟩
    rw [← norm]
    apply Finset.sum_le_sum
    intro i _
    obtain ⟨s, hs⟩ := attained i
    rw [← hs]
    exact ((submass_iff p _ hp (hm s)).mp (keep s)) i
  · intro fits
    let anchor : ι := Classical.choice inferInstance
    let p : ι → ℝ := fun i => M i + if i = anchor then 1 - ∑ j, M j else 0
    have add_nonnegative (i : ι) :
        0 ≤ (if i = anchor then 1 - ∑ j, M j else 0) := by
      split
      · exact sub_nonneg.mpr fits
      · exact le_rfl
    have hp (i : ι) : 0 ≤ p i := by
      obtain ⟨s, hs⟩ := attained i
      exact add_nonneg ((hm s i).trans_eq hs) (add_nonnegative i)
    refine ⟨p, hp, ?_, ?_⟩
    · simp [p, Finset.sum_add_distrib]
    · intro s
      apply (submass_iff p _ hp (hm s)).mpr
      intro i
      exact (upper s i).trans (le_add_of_nonneg_right (add_nonnegative i))

/-- The coordinate true denotes the event, and false its complement. -/
def binary (q : ℝ) (b : Bool) : ℝ := if b then q else 1-q

/-- A single p(true) works for every binary setting iff η times one plus
the range of target event probabilities is at most one. low and high are
attaining settings; ties and η = 0 are allowed. -/
theorem shared_binary_iff (q : S → ℝ) (η : ℝ) (hη : 0 ≤ η)
    (valid : ∀ s, 0 ≤ q s ∧ q s ≤ 1) (low high : S)
    (hlo : ∀ s, q low ≤ q s) (hhi : ∀ s, q s ≤ q high) :
    Shared (fun s b => η * binary (q s) b) ↔ η * (1 + q high - q low) ≤ 1 := by
  let M : Bool → ℝ := fun b => if b then η*q high else η*(1-q low)
  have hm (s : S) (b : Bool) : 0 ≤ η * binary (q s) b := by
    apply mul_nonneg hη
    cases b
    · exact sub_nonneg.mpr (valid s).2
    · exact (valid s).1
  have upper (s : S) (b : Bool) : η * binary (q s) b ≤ M b := by
    cases b
    · exact mul_le_mul_of_nonneg_left (sub_le_sub_left (hlo s) 1) hη
    · exact mul_le_mul_of_nonneg_left (hhi s) hη
  have attained (b : Bool) : ∃ s, η * binary (q s) b = M b := by
    cases b
    · exact ⟨low, rfl⟩
    · exact ⟨high, rfl⟩
  rw [shared_iff_envelope _ M hm upper attained]
  have total : (∑ b, M b) = η * (1 + q high - q low) := by
    simp only [Fintype.sum_bool, M, Bool.false_eq_true, if_false, if_true]
    ring
  rw [total]

end ReportedSelection
