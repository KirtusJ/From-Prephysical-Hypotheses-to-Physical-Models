import Std
namespace OffClock
-- All triples of low two bits. A primitive denominator presentation has
-- at least one odd entry. Bit-vector arithmetic reduces modulo four.
theorem primitive_obstruction : ∀ a b d : BitVec 2,
    (a % 2 ≠ 0 ∨ b % 2 ≠ 0 ∨ d % 2 ≠ 0) →
    2*(a*a-a*b+b*b) ≠ d*d := by decide
#print axioms primitive_obstruction
end OffClock
