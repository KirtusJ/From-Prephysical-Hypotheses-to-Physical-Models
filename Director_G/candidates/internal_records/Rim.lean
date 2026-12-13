import Std

namespace Rim

-- Each Boolean records whether transport reverses a local path coordinate.
def parity : List Bool → Bool
  | [] => false
  | h::t => xor h (parity t)

def sync (a : Bool) : List Bool → Bool → Prop
  | [], b => a = b
  | h::t, b => ∃ c, c = xor a h ∧ sync c t b

theorem sync_iff (l : List Bool) (a b : Bool) :
    sync a l b ↔ xor a (parity l) = b := by
  induction l generalizing a with
  | nil => simp [sync, parity]
  | cons h t ih =>
    have assoc (s : Bool) : xor (xor a h) s = xor a (xor h s) := by
      cases a <;> cases h <;> cases s <;> rfl
    simp [sync, parity, ih, assoc]

theorem globalSection (l : List Bool) :
    (∃ a, sync a l a) ↔ parity l = false := by
  simp only [sync_iff]
  cases parity l
  · constructor
    · intro; rfl
    · intro; exact ⟨false, rfl⟩
  · constructor
    · rintro ⟨a,h⟩
      cases a <;> contradiction
    · intro h; contradiction

theorem noLocalSeam (n r : Nat) (small : r < n/2)
    (a b : Int) (ha : -(r:Int) ≤ a ∧ a ≤ (r:Int))
    (hb : -(r:Int) ≤ b ∧ b ≤ (r:Int)) :
    a - b + 1 < n ∧ b - a + 1 < n := by omega

theorem rimRadius (n : Nat) (h : 5 ≤ n) :
    2 * (n/2) + 1 ≥ n ∧ 2 * (n/2) + 1 < 2*n := by omega

-- A three-column patch, surrounded by at least two zeros.
def edge (i : Nat) := decide (i ≠ 0 ∧ i ≠ 3)
def mid (i : Nat) := decide (i = 2 ∨ i = 4)

theorem patch : ∀ i : Fin 6,
    edge ((i.val+2)%6) = xor (edge i.val) (edge ((i.val+1)%6)) ∧
    mid ((i.val+2)%6) = xor (mid i.val)
       (xor (mid ((i.val+1)%6)) (edge ((i.val+1)%6))) ∧
    edge i.val = edge ((6-i.val)%6) ∧ mid i.val = mid ((6-i.val)%6) := by decide

#print axioms sync_iff
#print axioms globalSection
#print axioms noLocalSeam
#print axioms rimRadius
#print axioms patch
end Rim
