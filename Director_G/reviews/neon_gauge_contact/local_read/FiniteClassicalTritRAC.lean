import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.NormNum

/-!
Two-symbol classical random access codes. A deterministic encoder sends one
message before the receiver learns which of the two symbols to report. The
two deterministic answers to those possible queries define a pair per message.
With uniform independent inputs and a uniform independent query, the success
probability is the number of correct input/query cases divided by twice the
number of input pairs.
-/
namespace FiniteClassicalTritRAC

open scoped BigOperators

variable {X Y M : Type*}

def hits [DecidableEq X] [DecidableEq Y]
    (encode : X × Y → M) (decode : M → X × Y) (p : X × Y) : Nat :=
  (if (decode (encode p)).1 = p.1 then 1 else 0) +
  (if (decode (encode p)).2 = p.2 then 1 else 0)

def correctCases [DecidableEq X] [DecidableEq Y] [Fintype X] [Fintype Y]
    (encode : X × Y → M) (decode : M → X × Y) : Nat :=
  ∑ p, hits encode decode p

/-- At most one hit per input pair, with one further hit possible only on
the image of the pair of decoder answers. Duplicate decoder pairs are allowed. -/
theorem correctCases_le [DecidableEq X] [DecidableEq Y]
    [Fintype X] [Fintype Y] [Fintype M]
    (encode : X × Y → M) (decode : M → X × Y) :
    correctCases encode decode ≤ Fintype.card X * Fintype.card Y + Fintype.card M := by
  classical
  let pairs := Finset.univ.image decode
  have per_pair (p : X × Y) :
      hits encode decode p ≤ 1 + (if p ∈ pairs then 1 else 0) := by
    by_cases h₁ : (decode (encode p)).1 = p.1
    · by_cases h₂ : (decode (encode p)).2 = p.2
      · have hp : p ∈ pairs := Finset.mem_image.mpr
          ⟨encode p, Finset.mem_univ _, Prod.ext h₁ h₂⟩
        simp [hits, h₁, h₂, hp]
      · simp [hits, h₁, h₂]
    · by_cases h₂ : (decode (encode p)).2 = p.2 <;> simp [hits, h₁, h₂]
  have card_pairs : pairs.card ≤ Fintype.card M := Finset.card_image_le
  calc
    correctCases encode decode ≤ ∑ p : X × Y, (1 + (if p ∈ pairs then 1 else 0)) :=
      Finset.sum_le_sum fun p _ => per_pair p
    _ = Fintype.card X * Fintype.card Y + pairs.card := by
      simp [Finset.sum_add_distrib, Finset.filter_mem_eq_inter, Fintype.card_prod]
    _ ≤ _ := Nat.add_le_add_left card_pairs _

abbrev Trit := Fin 3

theorem three_message_ceiling (encode : Trit × Trit → Trit) (decode : Trit → Trit × Trit) :
    correctCases encode decode ≤ 12 := by
  simpa using correctCases_le encode decode

/-- Send the first trit and guess zero if the receiver asks for the second. -/
theorem three_message_attainment :
    correctCases (fun p : Trit × Trit => p.1) (fun m : Trit => (m, 0)) = 12 := by decide

theorem classical_uniform_success (encode : Trit × Trit → Trit) (decode : Trit → Trit × Trit) :
    (correctCases encode decode : ℚ) / 18 ≤ 2/3 := by
  have hn := three_message_ceiling encode decode
  have hr : (correctCases encode decode : ℚ) ≤ 12 := by exact_mod_cast hn
  exact (div_le_div_of_nonneg_right hr (by norm_num : (0:ℚ) ≤ 18)).trans (by norm_num)

/-- Any finite rational mixture of deterministic strategies preserves the ceiling.
The mixing weights are shared independently of the input pair and the query. -/
theorem mixed_classical_uniform_success {I : Type*} [Fintype I] (w : I → ℚ)
    (hw : ∀ k, 0 ≤ w k) (hnorm : ∑ k, w k = 1)
    (encode : I → Trit × Trit → Trit) (decode : I → Trit → Trit × Trit) :
    (∑ k, w k * ((correctCases (encode k) (decode k) : ℚ) / 18)) ≤ 2/3 := by
  calc
    _ ≤ ∑ k, w k * ((2:ℚ)/3) := Finset.sum_le_sum fun k _ =>
      mul_le_mul_of_nonneg_left (classical_uniform_success (encode k) (decode k)) (hw k)
    _ = _ := by rw [← Finset.sum_mul, hnorm, one_mul]

theorem reported_score_gap :
    (19 / 27 : ℚ) > 2/3 ∧ (19 / 27 : ℚ) - 2/3 = 1/27 := by norm_num

end FiniteClassicalTritRAC
