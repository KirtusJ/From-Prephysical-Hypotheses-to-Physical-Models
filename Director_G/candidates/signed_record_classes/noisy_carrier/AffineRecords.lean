import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring

/-!
# Complementation of affine zero records

For a fixed finite coordinate set, an affine field-valued form evaluates on
the whole input space. Its one-bit record is true precisely at its zeros.
Over a field of cardinality four, no affine form can implement the complement
of a nonconstant affine zero record. The field size is used only to produce
a scalar different from both zero and one. A restriction to a proper subset
of inputs need not have this property.
-/

namespace AffineRecords

variable {K ι : Type*} [Field K] [Fintype ι]

/-- Scalar offset plus the coordinate dot product. -/
def form (b : K) (a x : ι → K) : K := b + ∑ i, a i * x i

/-- An affine interpolation of two indices in the complete coordinate space. -/
def interpolate (t : K) (x y : ι → K) : ι → K :=
  fun i => (1 - t) * x i + t * y i

theorem form_interpolate (b t : K) (a x y : ι → K) :
    form b a (interpolate t x y) = (1 - t) * form b a x + t * form b a y := by
  have h (i : ι) : a i * interpolate t x y i =
      (1 - t) * (a i * x i) + t * (a i * y i) := by
    unfold interpolate
    ring
  simp only [form, h, Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

/-- Two proper zero loci cannot cover the full coordinate space. The only
properness assumption is one nonzero value of each form. -/
theorem exists_common_nonzero (t : K) (ht0 : t ≠ 0) (ht1 : t ≠ 1)
    (b c : K) (a d : ι → K) (ha : ∃ x, form b a x ≠ 0)
    (hd : ∃ y, form c d y ≠ 0) :
    ∃ z, form b a z ≠ 0 ∧ form c d z ≠ 0 := by
  obtain ⟨x, hx⟩ := ha
  obtain ⟨y, hy⟩ := hd
  by_cases hdx : form c d x = 0
  · by_cases hay : form b a y = 0
    · refine ⟨interpolate t x y, ?_, ?_⟩
      · rw [form_interpolate, hay, mul_zero, add_zero]
        exact mul_ne_zero (sub_ne_zero.mpr (Ne.symm ht1)) hx
      · rw [form_interpolate, hdx, mul_zero, zero_add]
        exact mul_ne_zero ht0 hy
    · exact ⟨y, hay, hy⟩
  · exact ⟨x, hx, hdx⟩

/-- Four distinct field elements ensure that one is different from 0 and 1. -/
theorem third_scalar [Fintype K] (hfour : Fintype.card K = 4) :
    ∃ t : K, t ≠ 0 ∧ t ≠ 1 := by
  classical
  by_contra h
  have sub : (Finset.univ : Finset K) ⊆ {0, 1} := by
    intro t _
    by_cases h0 : t = 0
    · simp [h0]
    · by_cases h1 : t = 1
      · simp [h1]
      · exact (h ⟨t, h0, h1⟩).elim
  have hle := Finset.card_le_card sub
  simp [hfour, zero_ne_one] at hle

/-- Only the first zero record is required to take both truth values. The
second form may even be constant. No balance or independence is assumed. -/
theorem gf4_no_complement [Fintype K] (hfour : Fintype.card K = 4)
    (b c : K) (a d : ι → K)
    (hzero : ∃ x, form b a x = 0) (hnonzero : ∃ x, form b a x ≠ 0) :
    ¬ (∀ x, form c d x = 0 ↔ form b a x ≠ 0) := by
  intro complement
  obtain ⟨u, hu⟩ := hzero
  have hd : form c d u ≠ 0 := fun h => (complement u).mp h hu
  obtain ⟨t, ht0, ht1⟩ := third_scalar hfour
  obtain ⟨v, hv, hdv⟩ :=
    exists_common_nonzero t ht0 ht1 b c a d hnonzero ⟨u, hd⟩
  exact hdv ((complement v).mpr hv)

/-- A nonzero coefficient makes every field value attainable by changing
one input coordinate. This includes fields of any characteristic. -/
theorem form_surjective (b : K) (a : ι → K) (ha : a ≠ 0) :
    Function.Surjective (form b a) := by
  classical
  have ex : ∃ i, a i ≠ 0 := by
    by_contra absent
    apply ha
    funext i
    by_contra hi
    exact absent ⟨i, hi⟩
  obtain ⟨i, hi⟩ := ex
  intro y
  refine ⟨fun j => if j = i then (y - b) / a i else 0, ?_⟩
  simp only [form, mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, if_true]
  rw [mul_comm, div_mul_cancel₀ _ hi]
  ring

/-- Both covectors must vanish before two affine zero predicates can be
bitwise complements. For constant forms, the offsets decide the converse. -/
theorem gf4_complement_iff [Fintype K] (hfour : Fintype.card K = 4)
    (b c : K) (a d : ι → K) :
    (∀ x, form c d x = 0 ↔ form b a x ≠ 0) ↔
      a = 0 ∧ d = 0 ∧ (c = 0 ↔ b ≠ 0) := by
  constructor
  · intro complement
    have coefficient_zero (k m : K) (v w : ι → K)
        (opposite : ∀ x, form m w x = 0 ↔ form k v x ≠ 0) : v = 0 := by
      by_contra h
      obtain ⟨u, hu⟩ := form_surjective k v h 0
      obtain ⟨z, hz⟩ := form_surjective k v h 1
      have nonzero : form k v z ≠ 0 := hz ▸ one_ne_zero
      exact gf4_no_complement hfour k m v w ⟨u, hu⟩ ⟨z, nonzero⟩ opposite
    have reversed : ∀ x, form b a x = 0 ↔ form c d x ≠ 0 := by
      intro x
      constructor
      · exact fun hz h => (complement x).mp h hz
      · intro h
        by_contra hn
        exact h ((complement x).mpr hn)
    have ha := coefficient_zero b c a d complement
    have hd := coefficient_zero c b d a reversed
    refine ⟨ha, hd, ?_⟩
    simpa [ha, hd, form] using complement 0
  · rintro ⟨rfl, rfl, h⟩ x
    simpa [form] using h

end AffineRecords
