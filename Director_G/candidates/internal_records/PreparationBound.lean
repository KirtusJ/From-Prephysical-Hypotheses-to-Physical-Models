import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Logic.Function.Iterate

open Finset
namespace PreparationBound
variable {Q : Type} [DecidableEq Q]

-- A minimum over both choices of first letter.
omit [DecidableEq Q] in
theorem escape (M : Finset Q) (nonempty : M.Nonempty)
    (b : ℕ) (f : Bool → Q → Q) (r : Bool → Q → ℕ)
    (down : ∀ a s, s ∈ M → ∀ i, 0 < i → i ≤ b → (f a)^[i] s ∈ M →
      r (!a) ((f a)^[i] s) < r a s) :
    ∃ a s, s ∈ M ∧ ∀ i, 0 < i → i ≤ b → (f a)^[i] s ∉ M := by
  obtain ⟨x,xm,hx⟩ := exists_min_image M (r true) nonempty
  obtain ⟨y,ym,hy⟩ := exists_min_image M (r false) nonempty
  rcases le_total (r true x) (r false y) with h | h
  · refine ⟨true,x,xm,?_⟩
    intro i hi ib mem
    exact (not_lt.mpr (le_trans h (hy _ mem))) (down true x xm i hi ib mem)
  · refine ⟨false,y,ym,?_⟩
    intro i hi ib mem
    exact (not_lt.mpr (le_trans h (hx _ mem))) (down false y ym i hi ib mem)

theorem extra (M S : Finset Q) (b : ℕ) (p : Q → Q)
    (inj : Function.Injective p) (sub : M ⊆ S)
    (s : Q) (sm : s ∈ M)
    (go : ∀ i, 0 < i → i ≤ b → p^[i] s ∈ S \ M) :
    M.card + b ≤ S.card := by
  let g := fun i : ℕ => p^[i+1] s
  have on : Set.InjOn g ↑(range b) := by
    have ne : ∀ i j : ℕ, i < j → j < b → g i ≠ g j := by
      intro i j ij jb eq
      change p^[i+1] s = p^[j+1] s at eq
      rw [show j+1 = i+1+(j-i) by omega, Function.iterate_add_apply p (i+1) (j-i)] at eq
      have z := (inj.iterate (i+1)) eq
      exact (mem_sdiff.mp (go (j-i) (by omega) (by omega))).2 (z ▸ sm)
    intro i hi j hj eq
    rcases lt_trichotomy i j with h|h|h
    · exact (ne i j h (mem_range.mp hj) eq).elim
    · exact h
    · exact (ne j i h (mem_range.mp hi) eq.symm).elim
  have sub' : (range b).image g ⊆ S \ M := by
    intro t ht
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ht
    exact go (i+1) (by omega) (mem_range.mp hi)
  have le := card_le_card sub'
  rw [card_image_of_injOn on,card_range] at le
  have h := card_sdiff_add_card_eq_card sub
  have := card_le_card sub
  omega

-- A fixed injective block loses at most one admissible start per repeat.
def survive (K : Finset Q) (f : Q → Q) : ℕ → Finset Q
  | 0 => K
  | n+1 => (survive K f n).filter (fun s => f^[n+1] s ∈ K)

theorem lastIn (K : Finset Q) (f : Q → Q) (n : ℕ) (s : Q)
    (h : s ∈ survive K f n) : f^[n] s ∈ K := by
  cases n with
  | zero => exact h
  | succ n => exact (mem_filter.mp h).2

theorem mass (K : Finset Q) (f : Q → Q) (inj : Function.Injective f)
    (hole : ∀ s ∈ K, f s ∉ K → ∀ t ∈ K, f t ∉ K → s = t)
    (n : ℕ) : K.card ≤ (survive K f n).card + n := by
  induction n with
  | zero => simp [survive]
  | succ n ih =>
    have small : (survive K f n \ survive K f (n+1)).card ≤ 1 := by
      apply card_le_one.mpr
      intro s hs t ht
      obtain ⟨sn,ns⟩ := mem_sdiff.mp hs
      obtain ⟨tn,nt⟩ := mem_sdiff.mp ht
      apply inj.iterate n
      apply hole _ (lastIn K f n s sn) _ _ (lastIn K f n t tn)
      · intro h
        apply nt
        rw [survive]
        exact mem_filter.mpr ⟨tn,by rwa [Function.iterate_succ_apply']⟩
      · intro h
        apply ns
        rw [survive]
        exact mem_filter.mpr ⟨sn,by rwa [Function.iterate_succ_apply']⟩
    have sub : survive K f (n+1) ⊆ survive K f n := filter_subset _ _
    have h := card_sdiff_add_card_eq_card sub
    omega

theorem waiting (K : Finset Q) (nonempty : K.Nonempty)
    (f : Q → Q) (inj : Function.Injective f)
    (hole : ∀ s ∈ K, f s ∉ K → ∀ t ∈ K, f t ∉ K → s = t) :
    (survive K f (K.card-1)).Nonempty := by
  have := mass K f inj hole (K.card-1)
  have pos := card_pos.mpr nonempty
  exact card_pos.mp (by omega)

#print axioms escape
#print axioms extra
#print axioms waiting
end PreparationBound
