import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sets

/-!
Finite compatibility is relative to a choice of coordinates and to a meaning
of joint possibility. The second part constructs a countermodel when that
meaning may be implemented by finite lists of tests with no uniform cost.
-/
namespace Primitive
open Finset
variable {I V : Type}

abbrev Clause (I V : Type) := Finset (I × V)
abbrev Source (I V : Type) := (I → V) → Prop

def Sound (c : Clause I V) : Prop :=
  ∀ i v w, (i,v) ∈ c → (i,w) ∈ c → v = w

def Fits (z : I → V) (c : Clause I V) : Prop :=
  ∀ i v, (i,v) ∈ c → z i = v

def Available (S : Source I V) (c : Clause I V) : Prop :=
  ∀ i v, (i,v) ∈ c → ∃ z, S z ∧ z i = v

def Realized (S : Source I V) (c : Clause I V) : Prop :=
  ∃ z, S z ∧ Fits z c

def Denial (S : Source I V) : Prop :=
  ∃ c, Sound c ∧ Available S c ∧ ¬ Realized S c

theorem free_product [Nonempty V] : ¬ Denial (fun _ : I → V => True) := by
  classical
  intro h
  obtain ⟨c,ok,_,bad⟩ := h
  let z : I → V := fun i =>
    if e : ∃ v, (i,v) ∈ c then Classical.choose e else Classical.arbitrary V
  apply bad
  refine ⟨z,trivial,?_⟩
  intro i v hv
  have e : ∃ w, (i,w) ∈ c := ⟨v,hv⟩
  dsimp [z]
  rw [dif_pos e]
  exact ok i _ _ (Classical.choose_spec e) hv

theorem subrealized {S : Source I V} {a b : Clause I V}
    (h : Realized S a) (sub : b ⊆ a) : Realized S b := by
  obtain ⟨z,hz,ha⟩ := h
  exact ⟨z,hz,fun i v hv => ha i v (sub hv)⟩

theorem subavailable {S : Source I V} {a b : Clause I V}
    (h : Available S a) (sub : b ⊆ a) : Available S b :=
  fun i v hv => h i v (sub hv)

theorem subsound {a b : Clause I V}
    (h : Sound a) (sub : b ⊆ a) : Sound b :=
  fun i v w hv hw => h i v w (sub hv) (sub hw)

theorem minimal_denial {S : Source I V} (h : Denial S) :
    ∃ c, Sound c ∧ Available S c ∧ ¬ Realized S c ∧
      ∀ a, a ⊂ c → Realized S a := by
  classical
  let P : ℕ → Prop := fun n => ∃ c, Sound c ∧ Available S c ∧ ¬ Realized S c ∧ c.card = n
  obtain ⟨d,hd,ha,hb⟩ := h
  have hp : ∃ n, P n := ⟨d.card,d,hd,ha,hb,rfl⟩
  obtain ⟨c,hc,hv,ne,eq⟩ := Nat.find_spec hp
  refine ⟨c,hc,hv,ne,?_⟩
  intro a hs
  by_contra hn
  have small := Finset.card_lt_card hs
  rw [eq] at small
  exact Nat.find_min hp small ⟨a,subsound hc hs.1,subavailable hv hs.1,hn,rfl⟩

theorem two_pieces [DecidableEq I] [DecidableEq V] {S : Source I V}
    (live : ∃ z, S z) (h : Denial S) :
    ∃ a b : Clause I V, Realized S a ∧ Realized S b ∧
      (∀ i u v, (i,u) ∈ a → (i,v) ∈ b → False) ∧ ¬ Realized S (a ∪ b) := by
  obtain ⟨c,hc,hv,hn,hmin⟩ := minimal_denial h
  have hnemp : c.Nonempty := by
    by_contra hh
    obtain ⟨z,hz⟩ := live
    apply hn
    exact ⟨z,hz,fun i v hv' => False.elim (hh ⟨(i,v),hv'⟩)⟩
  obtain ⟨⟨i,v⟩,hi⟩ := hnemp
  obtain ⟨z,hz,e⟩ := hv i v hi
  refine ⟨{(i,v)},c.erase (i,v),?_,hmin _ (erase_ssubset hi),?_,?_⟩
  · refine ⟨z,hz,?_⟩
    intro j w hw
    have he := mem_singleton.mp hw
    cases he
    exact e
  · intro j u w hu hw
    have he := mem_singleton.mp hu
    cases he
    obtain ⟨ne,hmem⟩ := mem_erase.mp hw
    exact ne (Prod.ext rfl (hc _ _ _ hmem hi))
  · intro hu
    apply hn (subrealized hu ?_)
    intro t ht
    by_cases he : t = (i,v)
    · exact mem_union_left _ (mem_singleton.mpr he)
    · exact mem_union_right _ (mem_erase.mpr ⟨he,ht⟩)

theorem obstruction [DecidableEq I] [DecidableEq V] {S : Source I V}
    {a b : Clause I V} (ha : Available S a) (hb : Available S b)
    (consistent : Sound (a ∪ b))
    (no : ¬ ∃ z, S z ∧ Fits z a ∧ Fits z b) : Denial S := by
  refine ⟨a ∪ b,consistent,?_,?_⟩
  · intro i v hv
    exact (mem_union.mp hv).elim (ha i v) (hb i v)
  · rintro ⟨z,hz,h⟩
    exact no ⟨z,hz,(fun i v hx => h i v (mem_union_left b hx)),
      (fun i v hx => h i v (mem_union_right a hx))⟩

/- Let K list the finite groups of reports that may hold together.
   No count bound on the number of bits used by all reports together.
   No source restriction on any finite selection of bits. -/
section Prefix
variable (K : Finset ℕ → Prop)
def Hereditary : Prop := ∀ ⦃A B⦄, A ⊆ B → K B → K A
open Classical in
noncomputable def scan (b : ℕ → Bool) : ℕ → Finset ℕ
  | 0 => ∅
  | n+1 =>
    let F := scan b n
    if b n = true ∧ K (insert n F) then insert n F else F

def Reads (b : ℕ → Bool) (i : ℕ) : Prop := i ∈ scan K b (i+1)

theorem valid (h : K ∅) (b : ℕ → Bool) (n : ℕ) : K (scan K b n) := by
  induction n with
  | zero => exact h
  | succ n ih =>
    rw [scan]

    split
    · rename_i h'
      exact h'.2
    · exact ih

theorem grows (b : ℕ → Bool) (n : ℕ) : scan K b n ⊆ scan K b (n+1) := by
  rw [scan]

  split
  · exact subset_insert _ _
  · exact Subset.refl _

theorem persists (b : ℕ → Bool) {m n : ℕ} (h : m ≤ n) :
    scan K b m ⊆ scan K b n := by
  induction h with
  | refl => exact Subset.refl _
  | step _ ih => exact Subset.trans ih (grows K b _)

theorem prefix_agreement {b c : ℕ → Bool} (n : ℕ) (h : ∀ i < n, b i = c i) :
    scan K b n = scan K c n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [scan]
    conv_rhs => rw [scan]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h n (Nat.lt_succ_self n)]

theorem finite_report {b c : ℕ → Bool} (n : ℕ) (h : ∀ i ≤ n, b i = c i) :
    Reads K b n ↔ Reads K c n := by
  unfold Reads
  rw [prefix_agreement K (n+1) (fun i hi => h i (Nat.le_of_lt_succ hi))]

def bits (F : Finset ℕ) (n : ℕ) : Bool := decide (n ∈ F)

theorem inside (F : Finset ℕ) (n : ℕ) : scan K (bits F) n ⊆ F := by
  induction n with
  | zero => exact empty_subset _
  | succ n ih =>
    rw [scan]

    split
    · rename_i h
      exact insert_subset (of_decide_eq_true h.1) ih
    · exact ih

theorem realizes (down : Hereditary K) {F : Finset ℕ} (hf : K F)
    {i : ℕ} (hi : i ∈ F) : Reads K (bits F) i := by
  unfold Reads
  rw [scan]

  have h : bits F i = true ∧ K (insert i (scan K (bits F) i)) :=
    ⟨decide_eq_true hi,down (insert_subset hi (inside K F i)) hf⟩
  rw [if_pos h]
  exact mem_insert_self _ _

theorem countable_presentation (h : K ∅) (down : Hereditary K) (F : Finset ℕ) :
    K F ↔ ∃ b : ℕ → Bool, ∀ i ∈ F, Reads K b i := by
  constructor
  · intro hf
    exact ⟨bits F,fun _ hi => realizes K down hf hi⟩
  · rintro ⟨b,hb⟩
    let N := F.sup id + 1
    apply down _ (valid K h b N)
    intro i hi
    have le : i + 1 ≤ N := Nat.succ_le_succ (Finset.le_sup (f := id) hi)
    exact persists K b le (hb i hi)

end Prefix

section Lists

def mask (n : ℕ) (d : Fin (n+1) → Bool) : Clause ℕ Bool :=
  Finset.univ.image fun j => (j.val, d j)

theorem fits_mask (n : ℕ) (d : Fin (n+1) → Bool) (b : ℕ → Bool) :
    Fits b (mask n d) ↔ ∀ i : Fin (n+1), b i.val = d i := by
  constructor
  · intro h i
    exact h _ _ (mem_image.mpr ⟨i,mem_univ _,rfl⟩)
  · intro h i v hv
    obtain ⟨t,_,he⟩ := mem_image.mp hv
    cases he
    exact h t

open Classical in
noncomputable def listFor (K : Finset ℕ → Prop) (n : ℕ) :
    Finset (Clause ℕ Bool) :=
  (Finset.univ.filter fun d : Fin (n+1) → Bool =>
    ∃ b, Fits b (mask n d) ∧ Reads K b n).image (mask n)

theorem list_correct (K : Finset ℕ → Prop) (b : ℕ → Bool) (n : ℕ) :
    (∃ c ∈ listFor K n, Fits b c) ↔ Reads K b n := by
  classical
  constructor
  · rintro ⟨c,h,hc⟩
    obtain ⟨d,hd,rfl⟩ := mem_image.mp h
    obtain ⟨u,hu,hr⟩ := (mem_filter.mp hd).2
    apply (finite_report K (b:=u) (c:=b) n _).mp hr
    intro i hi
    let t : Fin (n+1) := ⟨i,Nat.lt_succ_of_le hi⟩
    exact ((fits_mask n d u).mp hu t).trans (((fits_mask n d b).mp hc t).symm)
  · intro hr
    let d : Fin (n+1) → Bool := fun i => b i.val
    have hx := (fits_mask n d b).mpr (fun _ => rfl)
    exact ⟨_,mem_image.mpr ⟨d,mem_filter.mpr ⟨mem_univ _,b,hx,hr⟩,rfl⟩,hx⟩

theorem free_lists (K : Finset ℕ → Prop) (live : K ∅) (down : Hereditary K) :
    ¬ Denial (fun _ : ℕ → Bool => True) ∧
    ∃ L : ℕ → Finset (Clause ℕ Bool), ∀ F : Finset ℕ,
      K F ↔ ∃ b : ℕ → Bool, ∀ i ∈ F, ∃ c ∈ L i, Fits b c := by
  refine ⟨free_product,listFor K,?_⟩
  intro F
  simp_rw [list_correct]
  exact countable_presentation K live down F

end Lists

#print axioms free_product
#print axioms subrealized
#print axioms subavailable
#print axioms subsound
#print axioms minimal_denial
#print axioms two_pieces
#print axioms obstruction
#print axioms valid
#print axioms grows
#print axioms persists
#print axioms prefix_agreement
#print axioms finite_report
#print axioms inside
#print axioms realizes
#print axioms countable_presentation
#print axioms fits_mask
#print axioms list_correct
#print axioms free_lists

end Primitive
