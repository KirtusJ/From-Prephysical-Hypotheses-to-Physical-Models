import Std
namespace FourthClock
abbrev G := Int × Int
def phase (n : Nat) : G := [(1,0),(0,-1),(-1,0),(0,1)][n%4]!
def chars : List (List Int) := [[1,1,2],[1,1,-1],[1,-1,0]]
def sixB (m i j : Nat) : G := Id.run do
  let mut a : Int := 0
  let mut b : Int := 0
  for h in [0,1,2] do
    let w := ([1,2,3] : List Int)[h]! * chars[h]![i]! * chars[h]![j]!
    let z := phase (m*([0,3,2] : List Nat)[h]!)
    a := a+w*z.1
    b := b+w*z.2
  return (a,b)
theorem evenMatrix : ∀ m i j : Fin 4, i.val < 3 → j.val < 3 →
    (sixB m i j).1 % 2 = 0 ∧ (sixB m i j).2 % 2 = 0 := by decide
theorem odd_den (k : Nat) : 9^k % 2 = 1 := by
  induction k with
  | zero => decide
  | succ k h => rw [Nat.pow_succ, Nat.mul_mod, h]
#print axioms evenMatrix
#print axioms odd_den
end FourthClock
