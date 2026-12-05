import Std

namespace AcquisitionChallenge

/-- x is the common retained mass in units of one count divided by b.
    The efficiency floor is the rational a/b with b positive. -/
def Common (a b p q x : Nat) : Prop :=
  p*a ≤ x ∧ q*a ≤ x ∧ x ≤ p*b ∧ x ≤ q*b

/-- The middle cell controls the exact overlap of all three intervals.
    The witness retains the smaller original mass in each cell. -/
theorem sharp (a b : Nat) (_hb : 0 < b) :
    (∃ x y z, Common a b 104 94 x ∧ Common a b 468 420 y ∧
      Common a b 900 958 z) ↔ 39*a ≤ 35*b := by
  constructor
  · rintro ⟨_, y, _, _, ⟨hl, _, _, hu⟩, _⟩
    omega
  · intro h
    refine ⟨94*b, 420*b, 900*b, ?_, ?_, ?_⟩ <;> unfold Common <;>
      constructor <;> repeat' first | constructor | omega

/-- Equal accepted records have equal erasure totals on the same launch scale. -/
theorem erasure (b x y z : Nat) :
    (104+468+900)*b - (x+y+z) = (94+420+958)*b - (x+y+z) := by
  rfl

/-- Sharing one efficiency across hypotheses in this differing cell forces
    zero efficiency for an equal retained record. -/
theorem shared (u : Nat) (equalRecord : 468*u = 420*u) : u = 0 := by
  omega

end AcquisitionChallenge
