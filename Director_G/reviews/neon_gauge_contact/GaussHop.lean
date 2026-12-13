import Mathlib.Tactic.Ring

namespace GaussHop

-- At the two ends of a right hop, matter moves from the tail to the head
-- as the common oriented link increases by one. Reduction modulo m
-- preserves these identities, and reversing the hop gives the left move.
theorem conserved_endpoints (prev e next nt nh : ℤ) :
    (e+1) - prev + (nt-1) = e-prev+nt ∧
    next - (e+1) + (nh+1) = next-e+nh := by
  constructor <;> ring

-- An integer change of representative changes e² by this amount.
theorem lift_square (e m : ℤ) : (e+m)^2 - e^2 = 2*m*e+m^2 := by ring

end GaussHop
