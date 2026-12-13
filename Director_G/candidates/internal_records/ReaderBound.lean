import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card

open Finset
namespace ReaderBound
variable {Q : Type} [DecidableEq Q]

/-- If at least b points of C are in a prefix T, and f sends T
injectively into T outside C or into D, there are at least b exits. -/
theorem countExits (C T D : Finset Q) (b : ℕ) (f : Q → Q)
    (inj : Function.Injective f) (mass : b ≤ (T ∩ C).card)
    (map : ∀ x ∈ T, f x ∈ T \ C ∪ D) : b ≤ D.card := by
  have sub : T.image f ⊆ T \ C ∪ D := by
    intro u hu
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hu
    exact map x hx
  have h := (card_le_card sub).trans (card_union_le _ _)
  rw [card_image_of_injective T inj] at h
  have z : (T \ C).card + (T ∩ C).card = T.card := card_sdiff_add_card_inter T C
  omega

/-- S is the silent intersection. C is a long cycle in it.
f is one Y followed by one X. Each first entry to C has b
different continuations of smaller rank within C. -/
theorem exitBound (S C D : Finset Q) (b : ℕ) (f : Q → Q) (r : Q → ℕ)
    (hCS : C ⊆ S) (hB : b ≤ C.card)
    (inj : Function.Injective f) (ran : ∀ x ∈ S, f x ∈ S ∪ D)
    (decr : ∀ x ∈ S, f x ∈ S → r (f x) < r x)
    (many : ∀ x ∈ S, f x ∈ C → b ≤ (C.filter fun z => r z < r x).card) :
    b ≤ D.card := by
  by_cases h : (S.filter fun x => f x ∈ C).Nonempty
  · obtain ⟨u,hu,hm⟩ := exists_min_image _ r h
    obtain ⟨hus,huc⟩ := mem_filter.mp hu
    let T := S.filter fun z => r z < r u
    apply countExits C T D b f inj
    · apply (many u hus huc).trans
      apply card_le_card
      intro z hz
      obtain ⟨hc,hr⟩ := mem_filter.mp hz
      exact mem_inter.mpr ⟨mem_filter.mpr ⟨hCS hc,hr⟩,hc⟩
    · intro z hz
      obtain ⟨hs,hr⟩ := mem_filter.mp hz
      rcases mem_union.mp (ran z hs) with hin|hout
      · apply mem_union.mpr
        left
        apply mem_sdiff.mpr
        exact ⟨mem_filter.mpr ⟨hin,lt_trans (decr z hs hin) hr⟩,
          fun hc => (not_le.mpr hr) (hm z (mem_filter.mpr ⟨hs,hc⟩))⟩
      · exact mem_union.mpr (.inr hout)
  · apply countExits C S D b f inj
    · simpa [inter_eq_right.mpr hCS] using hB
    · intro z hz
      rcases mem_union.mp (ran z hz) with hin|hout
      · exact mem_union.mpr (.inl (mem_sdiff.mpr ⟨hin,fun e =>
          h ⟨z,mem_filter.mpr ⟨hz,e⟩⟩⟩))
      · exact mem_union.mpr (.inr hout)

theorem total (S D E : Finset Q) (b : ℕ)
    (sd : Disjoint S D) (se : Disjoint S E) (de : Disjoint D E)
    (hs : b+1 ≤ S.card) (hd : b ≤ D.card) (he : b ≤ E.card) :
    3*b+1 ≤ (S ∪ D ∪ E).card := by
  rw [card_union_of_disjoint (disjoint_union_left.mpr ⟨se,de⟩),card_union_of_disjoint sd]
  omega

/-- Convert b distinct safe choices of the following X-run length into
the local bound needed for the first-entry proof. -/
theorem manyChoices (C : Finset Q) (b : ℕ) (r : Q → ℕ) (x : Q)
    (next : ℕ → Q) (inside : ∀ i < b, next i ∈ C)
    (small : ∀ i < b, r (next i) < r x)
    (diff : ∀ i < b, ∀ j < b, next i = next j → i = j) :
    b ≤ (C.filter fun z => r z < r x).card := by
  have inj : Set.InjOn next ↑(range b) :=
    fun i hi j hj => diff i (mem_range.mp hi) j (mem_range.mp hj)
  have sub : (range b).image next ⊆ C.filter fun z => r z < r x := by
    intro u hu
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hu
    exact mem_filter.mpr ⟨inside i (mem_range.mp hi), small i (mem_range.mp hi)⟩
  simpa [card_image_of_injOn inj] using card_le_card sub

#print axioms manyChoices
#print axioms exitBound
#print axioms total
end ReaderBound
