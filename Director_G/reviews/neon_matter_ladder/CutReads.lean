import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! Diagonal sources at 0 and 5 on an open 3 × 2 ladder. Number sites
left-to-right along the bottom row, then the top row. Orient horizontal
links to the right (0,1 bottom and 2,3 top) and rungs upward (4,5,6).
Use outgoing minus incoming flux, with D = occupation − background + external. -/
namespace LadderReads

abbrev Q := ZMod 3
abbrev Field := Fin 7 → Q

structure Sites (α : Type) where
  s0 : α
  s1 : α
  s2 : α
  s3 : α
  s4 : α
  s5 : α
  deriving DecidableEq

def divergence (e : Field) : Sites Q :=
  ⟨e 0 + e 4, e 1 + e 5 - e 0, e 6 - e 1,
   e 2 - e 4, e 3 - e 2 - e 5, -e 3 - e 6⟩

def occupation (n : Sites Bool) : ℕ :=
  n.s0.toNat + n.s1.toNat + n.s2.toNat + n.s3.toNat + n.s4.toNat + n.s5.toNat

def sea : Sites Bool := ⟨false, true, false, true, false, true⟩
def moved : Sites Bool := ⟨true, true, false, true, false, false⟩

def totalCharge (n : Sites Bool) (q : Q) : Sites Q :=
  ⟨(n.s0.toNat : Q) + q, (n.s1.toNat : Q) - 1, (n.s2.toNat : Q),
   (n.s3.toNat : Q) - 1, (n.s4.toNat : Q), (n.s5.toNat : Q) - 1 - q⟩

abbrev lawful (e : Field) (n : Sites Bool) (q : Q) : Prop :=
  divergence e = totalCharge n q

def zeroField : Field := fun _ => 0
def negativePath : Field := fun i => if i = 0 ∨ i = 1 ∨ i = 6 then -1 else 0

theorem exact_aliases :
    occupation sea = 3 ∧ occupation moved = 3 ∧ sea ≠ moved ∧
    lawful zeroField sea 0 ∧ lawful zeroField moved (-1) ∧
    lawful negativePath sea (-1) ∧ lawful negativePath moved 1 := by decide

/-- No reader on an observation space can separate different labels from
preparations with the same observation. The observation may itself encode
a full reduced state or a probability law. -/
theorem alias_precludes_decoder {P E L : Type*} (obs : P → E) (label : P → L)
    (a b : P) (shared : obs a = obs b) (different : label a ≠ label b) :
    ¬ ∃ f : E → L, ∀ p, f (obs p) = label p := by
  rintro ⟨f, hf⟩
  exact different ((hf a).symm.trans ((congrArg f shared).trans (hf b)))

/-- Any readout of the electric configuration alone assigns the same result to
identical fields. This forbids even a decoder promised either sign of source. -/
theorem no_signed_electric_decoder :
    ¬ ∃ read : Field → Q, ∀ (e : Field) (n : Sites Bool) (q : Q),
      occupation n = 3 → lawful e n q → (q = 1 ∨ q = -1) → read e = q := by
  rintro ⟨read, hr⟩
  obtain ⟨hs, hm, _, _, _, hneg, hpos⟩ := exact_aliases
  have h₁ := hr negativePath sea (-1) hs hneg (Or.inr rfl)
  have h₂ := hr negativePath moved 1 hm hpos (Or.inl rfl)
  exact (by decide : (-1 : Q) ≠ 1) (h₁.symm.trans h₂)

/-- A randomized binary answer also has success exactly one half under
equal priors whenever the entire input to the reader agrees. -/
theorem same_input_success {α : Type*} (guessFirst : α → ℝ) (a b : α) (h : a = b) :
    (guessFirst a + (1 - guessFirst b)) / 2 = 1 / 2 := by rw [h]; ring

def nearCut : Finset (Fin 7) := {0, 4}
def middleCut : Finset (Fin 7) := {1, 2, 5}
def farCut : Finset (Fin 7) := {3, 6}

theorem cut_partition :
    Disjoint nearCut middleCut ∧ Disjoint nearCut farCut ∧ Disjoint middleCut farCut ∧
    nearCut ∪ middleCut ∪ farCut = Finset.univ := by decide

/-- With the matter background fixed, any legal field gives the same source
label on each of three pairwise disjoint, explicitly specified fragments. -/
theorem three_disjoint_reads (e : Field) (q : Q) (h : lawful e sea q) :
    (∑ i ∈ nearCut, e i) = q ∧ (∑ i ∈ middleCut, e i) = q ∧
    (∑ i ∈ farCut, e i) = q := by
  have h0 := congrArg Sites.s0 h
  have h1 := congrArg Sites.s1 h
  have h3 := congrArg Sites.s3 h
  have h5 := congrArg Sites.s5 h
  simp [divergence, totalCharge, sea] at h0 h1 h3 h5
  have hm : e 1 + e 2 + e 5 = q := by
    calc
      _ = (e 0 + e 4) + (e 1 + e 5 - e 0) + (e 2 - e 4) := by ring
      _ = q := by rw [h0, h1, h3]; simp
  have hf : e 3 + e 6 = q := by
    calc
      _ = -(-e 3 - e 6) := by ring
      _ = q := by rw [h5]; simp
  simpa [nearCut, middleCut, farCut, add_assoc] using And.intro h0 (And.intro hm hf)

end LadderReads
