import Std

/- The path list is newest move first. Each cons extends a history by one tick.
   The tag starts clean and a left move toggles it. -/
namespace RecordedLine

inductive Move where
  | right
  | left

def displacement : List Move → Int
  | [] => 0
  | .right :: p => displacement p + 1
  | .left :: p => displacement p - 1

def leftCount : List Move → Int
  | [] => 0
  | .right :: p => leftCount p
  | .left :: p => leftCount p + 1

def reusedBit : List Move → Int
  | [] => 0
  | .right :: p => reusedBit p
  | .left :: p => 1 - reusedBit p

theorem displacement_count (p : List Move) :
    displacement p = (p.length : Int) - 2 * leftCount p := by
  induction p with
  | nil => rfl
  | cons m p ih =>
    cases m <;> simp [displacement, leftCount, ih] <;> omega

theorem bit_parity (p : List Move) : reusedBit p = leftCount p % 2 := by
  induction p with
  | nil => rfl
  | cons m p ih =>
    cases m <;> simp [reusedBit, leftCount, ih] <;> omega

def endpointBit (origin site : Int) (ticks : Nat) : Int :=
  ((origin + (ticks : Int) - site) / 2) % 2

theorem bit_at_endpoint (origin site : Int) (ticks : Nat) (p : List Move)
    (ht : p.length = ticks) (hx : origin + displacement p = site) :
    reusedBit p = endpointBit origin site ticks := by
  have hd := displacement_count p
  rw [bit_parity]
  unfold endpointBit
  subst ticks
  have hl : (origin + (p.length : Int) - site) / 2 = leftCount p := by omega
  rw [hl]

/- A bucket may already be restricted to a final rail. The tag never
   subdivides it. Thus even with arbitrary path gains, its amplitude sum
   is intact in precisely the predicted sector whenever the bucket is nonempty. -/
theorem record_partition (origin site : Int) (ticks : Nat) (paths : List (List Move))
    (endpoint : ∀ p ∈ paths, p.length = ticks ∧ origin + displacement p = site)
    (b : Int) :
    paths.filter (fun p => decide (reusedBit p = b)) =
      if endpointBit origin site ticks = b then paths else [] := by
  split
  next h =>
    apply List.filter_eq_self.mpr
    intro p hp
    obtain ⟨ht, hx⟩ := endpoint p hp
    simp [bit_at_endpoint origin site ticks p ht hx, h]
  next h =>
    apply List.filter_eq_nil_iff.mpr
    intro p hp
    obtain ⟨ht, hx⟩ := endpoint p hp
    simp [bit_at_endpoint origin site ticks p ht hx, h]

/- Apply any endpoint weight functional and sum the two sector weights.
   Only its empty-list weight and the two identities for zero are needed. -/
theorem sector_weight {A : Type} (zero : A) (add : A → A → A)
    (zero_add : ∀ a, add zero a = a) (add_zero : ∀ a, add a zero = a)
    (weight : List (List Move) → A) (empty : weight [] = zero)
    (origin site : Int) (ticks : Nat) (paths : List (List Move))
    (endpoint : ∀ p ∈ paths, p.length = ticks ∧ origin + displacement p = site) :
    add (weight (paths.filter (fun p => decide (reusedBit p = 0))))
        (weight (paths.filter (fun p => decide (reusedBit p = 1)))) = weight paths := by
  rw [record_partition origin site ticks paths endpoint 0,
      record_partition origin site ticks paths endpoint 1]
  have bits : endpointBit origin site ticks = 0 ∨ endpointBit origin site ticks = 1 := by
    unfold endpointBit
    omega
  rcases bits with h | h <;> simp [h, empty, zero_add, add_zero]

/- Without the common origin, two histories can reach the same site and
   rail at tick two with opposite tags. The newest (terminal) move is left. -/
example :
    0 + displacement [.left, .right] = 2 + displacement [.left, .left] ∧
    reusedBit [.left, .right] ≠ reusedBit [.left, .left] := by decide
#print axioms sector_weight

end RecordedLine
