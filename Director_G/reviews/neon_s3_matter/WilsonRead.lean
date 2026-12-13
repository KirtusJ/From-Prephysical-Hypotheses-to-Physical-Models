import Std

namespace WilsonRead
-- In the group basis each link parity is equiprobable. The loop character
-- exchanges the two preparations. Bits of m select which links are read.
def character (m g : Nat) : Int :=
  ([0,1,2,3] : List Nat).foldl
    (fun a j => if m.testBit j && g.testBit j then -a else a) 1

def cross (m : Nat) : Int :=
  ((List.range 16).map (fun g => character m g * character 15 g)).sum

theorem support : ∀ m : Fin 16, cross m.val = (if m.val = 15 then 16 else 0) := by
  decide

-- Unnormalized Wilson-positive mass for real detector vectors (a,b),(c,d)
-- in the balanced, plus-phase preparation. Overall denominator is four
-- when the vectors have unit norm, or four times their common squared norm.
theorem pointer_contrast (a b c d : Int) :
    (a+c)*(a+c)+(b+d)*(b+d) -
    ((a-c)*(a-c)+(b-d)*(b-d)) = 4*(a*c+b*d) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add]
  rw [Int.mul_comm c a, Int.mul_comm d b]
  omega

#print axioms support
#print axioms pointer_contrast
end WilsonRead
