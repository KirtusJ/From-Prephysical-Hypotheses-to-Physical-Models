import Mathlib

/- Only the noncommutative polynomial identity used in the network bound.
   No norm estimate, source assumption or physical conclusion is formalized. -/
namespace NetworkTriple

theorem triple_reversal {R : Type*} [Ring R] (a b c : R) :
    a*b*c + c*b*a = (a*b+b*a)*c - b*(a*c+c*a) + (b*c+c*b)*a := by
  noncomm_ring

end NetworkTriple

#check NetworkTriple.triple_reversal
#print axioms NetworkTriple.triple_reversal
