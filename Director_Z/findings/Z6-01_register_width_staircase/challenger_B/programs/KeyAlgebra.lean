/-
Three-line description: the only pure-algebra step of the proof of Theorem B ("All keys vanish iff every
S_same and S_cross does"): over the integers, S + C = 0 and S - C = 0 hold together iff S = 0 and C = 0.
Core Lean 4 only (omega); corresponds to the two vertex keys a = +1, a = -1 at one (x, {d,-d}).
-/
theorem keys_vanish_iff (S C : Int) : (S + C = 0 ∧ S - C = 0) ↔ (S = 0 ∧ C = 0) := by
  constructor
  · intro h; omega
  · intro h; omega
#print axioms keys_vanish_iff
