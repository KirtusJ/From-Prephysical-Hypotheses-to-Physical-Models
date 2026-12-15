import NoiseJet
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- Exact inverse for two arbitrary multiaffine coefficient tables
from the indicated connected coefficients. Sets have no a priori
size limit. This is the finite algebra after the angular limit. -/
namespace NoiseDecode
open MvPolynomial Finset NoiseJet
noncomputable section
variable {ι : Type} [DecidableEq ι]
abbrev Table (ι : Type) := Finset ι → ℝ

def idx (S : Finset ι) := ∑ i ∈ S, Finsupp.single i (1:ℕ)
def pack (p : Table ι) (S : Finset ι) : R ι :=
  ∑ t ∈ S.powerset, monomial (idx t) 1 * C (p t)

theorem act (S : Finset ι) (i : ι) :
    idx S i = if i ∈ S then 1 else 0 := by
  simp [idx,Finsupp.finset_sum_apply,Finsupp.single_apply]

theorem inj : Function.Injective (idx (ι:=ι)) := by
  intro s t h
  ext i
  have hh := DFunLike.congr_fun h i
  simp only [act] at hh
  by_cases hi : i ∈ s <;> by_cases hj : i ∈ t <;> simp_all

theorem read (p : Table ι) {S t : Finset ι} (h : t ⊆ S) :
    coeff (idx t) (pack p S) = p t := by
  unfold pack
  rw [coeff_sum, sum_eq_single_of_mem t (mem_powerset.mpr h)]
  · simp [mul_comm _ (C _),coeff_C_mul,coeff_monomial]
  · intro z _ hne
    simp [mul_comm _ (C _),coeff_C_mul,coeff_monomial,inj.ne hne]

theorem flat_one (p : Table ι) (h : ∀ t, t.card ≤ 1 → p t = 0)
    (S : Finset ι) (i : ι) : flat (idx {i}) (pack p S) := by
  intro u hu
  unfold pack
  rw [coeff_sum]
  apply sum_eq_zero
  intro t _
  by_cases he : idx t = u
  · have sub : t ⊆ ({i} : Finset ι) := by
      intro j hj
      have hh := hu j
      rw [← he,act,act,if_pos hj] at hh
      by_contra no
      simp [no] at hh
    have small := h t (by simpa using card_le_card sub)
    simp [small]
  · simp [mul_comm _ (C _),coeff_C_mul,coeff_monomial,he]

omit [DecidableEq ι] in
theorem last {p P : Table ι} {S : Finset ι} (h : ∀ t, t ⊂ S → P t = p t) :
    pack P S - pack p S = monomial (idx S) 1 * C (P S-p S) := by
  unfold pack
  rw [← sum_sub_distrib, sum_eq_single_of_mem S (mem_powerset.mpr (Subset.rfl))]
  · rw [map_sub,mul_sub]
  · intro b hmem ne
    rw [h b (ssubset_of_subset_of_ne (mem_powerset.mp hmem) ne),sub_self]

/-- Polynomials U,V may be chosen separately for each finite set.
In application their degree can always exceed the coefficient tested. -/
def data (n : ℝ) (U V : Finset ι → Polynomial (R ι)) (p q : Table ι)
    (s : Finset ι) :=
  gen n (U s) (V s) (pack p s) (pack q s)

theorem recover (n : ℝ) (hn : n ≠ 0) (U V : Finset ι → Polynomial (R ι))
    (p q P Q : Table ι)
    (hp : ∀ t, t.card ≤ 1 → p t = 0) (hP : ∀ t, t.card ≤ 1 → P t = 0)
    (hq : q ∅ = 0) (diag : ∀ t, t.card ≤ 1 → Q t = q t)
    (zero : ∀ t, (∀ i ∈ t, q {i} = 0) → Q t = q t)
    (test : ∀ s, 2 ≤ s.card →
      coeff (idx s) (data n U V P Q s) = coeff (idx s) (data n U V p q s))
    (dup : ∀ s, 2 ≤ s.card → ∀ i ∈ s,
      coeff (idx s+idx {i}) (data n U V P Q s) =
      coeff (idx s+idx {i}) (data n U V p q s))
    (s : Finset ι) : P s = p s ∧ Q s = q s := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases sm : s.card ≤ 1
    · exact ⟨(hP s sm).trans (hp s sm).symm,diag s sm⟩
    have big : 2 ≤ s.card := by omega
    have ex : ∃ i ∈ s, q {i} ≠ 0 ∨ Q s-q s = 0 := by
      by_cases f : ∀ i ∈ s, q {i} = 0
      · obtain ⟨i, hi⟩ := card_pos.mp (by omega : 0 < s.card)
        exact ⟨i,hi,.inr (sub_eq_zero.mpr (zero s f))⟩
      · push_neg at f
        obtain ⟨i, hi, hnz⟩ := f
        exact ⟨i,hi,.inl hnz⟩
    obtain ⟨i,hi,good⟩ := ex
    have ne : coeff (idx {i}) (pack q s) ≠ 0 ∨ Q s-q s = 0 := by
      rw [read q (singleton_subset_iff.mpr hi)]
      exact good
    have z : coeff 0 (pack q s) = 0 := by
      have t := read q (empty_subset s)
      simpa [hq,idx] using t
    obtain ⟨a,b⟩ := NoiseJet.unique (U:=U s) (V:=V s) hn
      (flat_one p hp s i) (flat_one P hP s i)
      (last (fun t h => (ih t h).1)) (last (fun t h => (ih t h).2))
      z ne (test s big) (dup s big i hi)
    constructor
    · rw [← read P (show s ⊆ s from Subset.rfl),a,read p Subset.rfl]
    · rw [← read Q (show s ⊆ s from Subset.rfl),b,read q Subset.rfl]

#print axioms act
#print axioms inj
#print axioms read
#print axioms flat_one
#print axioms last
#print axioms recover
end
end NoiseDecode
