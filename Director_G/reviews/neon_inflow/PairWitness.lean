import Std
namespace PairWitness
-- Count how many paths of a four-stage accept branch carry each power of W.
def counts : List Nat := (([0,8] : List Nat).flatMap fun a =>
    [0,4].flatMap fun b => [0,2].flatMap fun c => [0,1].map fun d => a+b+c+d)
theorem powers_once : counts = List.range 16 := by decide
-- Inputs are rational masses expressed in common units. Acceptance on the
-- complement is at most 1/20, and on the pair it is at most one.
theorem population_bound (total inside accepted : Int)
    (bound : 20*accepted ≤ total+19*inside)
    (read : 20*accepted ≥ 19*total) : 19*inside ≥ 18*total := by omega
#print axioms powers_once
#print axioms population_bound
end PairWitness
