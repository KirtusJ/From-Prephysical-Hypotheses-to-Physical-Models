import Mathlib.Data.Complex.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.NormNum

/-! A finite charge reference and the relative sign of two signal branches.
The signal charges are 0 and `m`. Reference labels may have multiplicity.
The read at a single binary outcome is its Born quadratic form. -/

namespace ChargeReadGap

open scoped BigOperators

def totalCharge {ι : Type*} (m : ℕ) (q : ι → ℕ) (x : Bool × ι) : ℕ :=
  (if x.1 then m else 0) + q x.2

def PreservesCharge {α : Type*} (charge : α → ℕ) (effect : α → α → ℂ) : Prop :=
  ∀ x y, charge x ≠ charge y → effect x y = 0

/-- Every cross-branch matrix element vanishes, in both orientations. -/
theorem cross_branch_zero {ι : Type*} {N m : ℕ} (gap : N < m)
    {q : ι → ℕ} (support : ∀ i, q i ≤ N) {effect : Bool × ι → Bool × ι → ℂ}
    (preserves : PreservesCharge (totalCharge m q) effect) (i j : ι) :
    effect (false, i) (true, j) = 0 ∧ effect (true, i) (false, j) = 0 := by
  have hi := support i
  have hj := support j
  constructor
  · apply preserves
    simpa [totalCharge] using (show q i ≠ m + q j by omega)
  · apply preserves
    simpa [totalCharge] using (show m + q i ≠ q j by omega)

/-- Unnormalized amplitudes of the two-branch GHZ state times the reference. -/
def ghzAmplitude {ι : Type*} (minus : Bool) (reference : ι → ℂ) (x : Bool × ι) : ℂ :=
  if minus && x.1 then -reference x.2 else reference x.2

/-- The real Born read carries the common squared GHZ normalization `1/2`.
For a normalized reference and a binary effect `0 ≤ E ≤ I` this is a probability. -/
noncomputable def ghzRead {ι : Type*} [Fintype ι] (minus : Bool) (reference : ι → ℂ)
    (effect : Bool × ι → Bool × ι → ℂ) : ℝ :=
  (∑ x, ∑ y, star (ghzAmplitude minus reference x) * effect x y *
    ghzAmplitude minus reference y).re / 2

/-- Charge separation makes the two Born reads equal for every complex reference
wavefunction. The identity also holds for unnormalized vectors and arbitrary
charge-preserving matrices, so a Hermiticity or positivity premise is unnecessary. -/
theorem ghz_read_eq {ι : Type*} [Fintype ι] {N m : ℕ} (gap : N < m)
    {q : ι → ℕ} (support : ∀ i, q i ≤ N) (reference : ι → ℂ)
    {effect : Bool × ι → Bool × ι → ℂ} (preserves : PreservesCharge (totalCharge m q) effect) :
    ghzRead false reference effect = ghzRead true reference effect := by
  have term (x y : Bool × ι) :
      star (ghzAmplitude false reference x) * effect x y * ghzAmplitude false reference y =
      star (ghzAmplitude true reference x) * effect x y * ghzAmplitude true reference y := by
    obtain ⟨bx, i⟩ := x
    obtain ⟨by', j⟩ := y
    obtain ⟨h₀, h₁⟩ := cross_branch_zero gap support preserves i j
    cases bx <;> cases by' <;> simp [ghzAmplitude, h₀, h₁]
  simp_rw [ghzRead, term]

/-! A contrasting relational encoding. The basis consists of `|0,m⟩` and
`|m,0⟩`. The reference charge changes with the branch and the total stays `m`.
The following is the full projector on their normalized plus superposition,
restricted to their two-dimensional span (extend by zero on its complement). -/

def linkedCharge (m : ℕ) (b : Bool) : ℕ :=
  (if b then m else 0) + (if b then 0 else m)

noncomputable def linkedEffect (_ _ : Bool) : ℂ := 1 / 2

theorem linked_preserves (m : ℕ) : PreservesCharge (linkedCharge m) linkedEffect := by
  intro x y h
  cases x <;> cases y <;> simp [linkedCharge] at h

theorem linked_projector (x y : Bool) :
    star (linkedEffect y x) = linkedEffect x y ∧
    (∑ z : Bool, linkedEffect x z * linkedEffect z y) = linkedEffect x y := by
  simp [linkedEffect, Fintype.sum_bool]

noncomputable def linkedRead (minus : Bool) : ℝ :=
  let a := fun b : Bool => if minus && b then (-1 : ℂ) else 1
  (∑ b : Bool, ∑ c : Bool, star (a b) * linkedEffect b c * a c).re / 2

theorem linked_reads : linkedRead false = 1 ∧ linkedRead true = 0 := by
  norm_num [linkedRead, linkedEffect, Fintype.sum_bool, Complex.div_re, Complex.normSq_apply]

/-! The strict gap is also necessary for the universal *product-reference* claim.
At the boundary `N = m`, take a reference with labels of charge 0 and m in
equal superposition. The same sector projector is zero outside the linked span. -/

def twoCharges (m : ℕ) (level : Bool) := if level then m else 0

noncomputable def sectorProjector (x y : Bool × Bool) : ℂ :=
  if x.1 != x.2 && y.1 != y.2 then linkedEffect x.1 y.1 else 0

theorem sector_preserves (m : ℕ) :
    PreservesCharge (totalCharge m (twoCharges m)) sectorProjector := by
  rintro ⟨a, i⟩ ⟨b, j⟩ h
  cases a <;> cases i <;> cases b <;> cases j <;>
    simp_all [totalCharge, twoCharges, sectorProjector]

theorem sector_projector (x y : Bool × Bool) :
    star (sectorProjector y x) = sectorProjector x y ∧
    (∑ z, sectorProjector x z * sectorProjector z y) = sectorProjector x y := by
  obtain ⟨a, i⟩ := x
  obtain ⟨b, j⟩ := y
  cases a <;> cases i <;> cases b <;> cases j <;>
    norm_num [sectorProjector, linkedEffect, Fintype.sum_prod_type, Fintype.sum_bool]

/-- The additional division by two is the normalization of the reference `(1,1)`. -/
theorem equal_reference_at_boundary :
    ghzRead false (fun _ : Bool => 1) sectorProjector / 2 = 1 / 2 ∧
    ghzRead true (fun _ : Bool => 1) sectorProjector / 2 = 0 := by
  norm_num [ghzRead, ghzAmplitude, sectorProjector, linkedEffect, Fintype.sum_prod_type,
    Fintype.sum_bool, Complex.div_re, Complex.normSq_apply]

#print axioms ghz_read_eq
#print axioms linked_reads
#print axioms equal_reference_at_boundary

end ChargeReadGap
