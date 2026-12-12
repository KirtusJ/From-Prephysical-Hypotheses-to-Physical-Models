import Std
namespace Network
abbrev Mat := List (List Int)
def dot (a b : List Int) := (a.zipWith (·*·) b).sum
def entry (a b : Mat) (i j : Nat) := dot a[i]! (b.map fun row => row[j]!)
def threeC : Mat := [[-1,2,2],[2,-1,2],[2,2,-1]]
def gauge : List Int := [1,1,-1]
def signChanged := (List.range 3).map fun i => (List.range 3).map fun j =>
  gauge[i]! * threeC[i]![j]! * gauge[j]!
theorem unitary_scaled : ∀ i j : Fin 3,
    entry threeC threeC i j = (if i = j then 9 else 0) := by decide
theorem same_probabilities : ∀ i j : Fin 3,
    threeC[i.val]![j.val]!^2 = signChanged[i.val]![j.val]!^2 := by decide
-- Numerators in units of 1/18 at the fixed coherent reference phase.
theorem fixed_input : (dot threeC[0]! [0,1,1])^2 = 16 ∧
    (dot signChanged[0]! [0,1,1])^2 = 0 := by decide
#print axioms unitary_scaled
#print axioms fixed_input
end Network
