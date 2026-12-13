import Mathlib

namespace RecordArity

/-- A nonzero commutator with a two-site word needs one site of overlap.
    A nonzero commutator with a full word retains one site of the generator. -/
theorem separation (n k touched overlap cancelled low high : ℕ)
    (large : 2*k < n) (budget : touched ≤ k)
    (cross : 0 < overlap) (inLow : low + overlap ≤ touched + 2)
    (survivor : cancelled < k) (inHigh : n ≤ high + cancelled) :
    low < high := by omega

/-- Explicit balanced blocks. Site B's block contains a further plane. -/
theorem split (n : ℕ) (h : 3 ≤ n) :
    1 ≤ n/2 ∧ 2 ≤ n-n/2 ∧ max (n/2) (n-n/2) = (n+1)/2 := by omega

/-- With normalized matrix norm, y is the even residual norm squared,
    x the contrast norm squared. Equality forces the residual to vanish. -/
theorem saturation (x y d : ℝ) (budget : x + y = 1/4)
    (norm : 0 ≤ y) (traceIneq : 4*d^2 ≤ x) (sat : d = 1/4) :
    y = 0 := by nlinarith

/-- Gamma is the norm of the source commutator divided by the
    generator operator norm. Here 4 e bounds Gamma by orthogonality. -/
theorem ratePenalty (x e d g : ℝ) (budget : x+e^2=1/4)
    (traceIneq : 4*d^2 ≤ x) (nonneg : 0 ≤ g) (comm : g ≤ 4*e) :
    d^2 + g^2/64 ≤ 1/16 := by
  nlinarith [pow_le_pow_left₀ nonneg comm 2]

/-- On real words, the number of skew factors has the parity of p.
    Conjugating by J at every plane reverses X,Z and preserves J. -/
theorem signs (weight j : ℕ) (count : j ≤ weight)
    (skewEven : weight % 2 = 0 ∧ j % 2 = 1 ∨
                weight % 2 = 1 ∧ j % 2 = 0) :
    (weight-j) % 2 = 1 := by omega

/-- Orthogonal projection of the odd initial term and a full-support
    odd contrast. Both one-plane means vanish under exact hiding. -/
theorem oddObstruction (d oddMass delta zA zB : ℝ)
    (proj : oddMass = zA+zB) (ha : zA = 0) (hb : zB = 0)
    (incl : delta ≤ oddMass) (bound : 4*d^2 ≤ delta) : d = 0 := by
  nlinarith

theorem robustThree (d L oddMass proper : ℝ)
    (projection : oddMass ≤ 4*L) (twoPairs : proper ≤ 16*L^2)
    (bound : 4*d^2 ≤ oddMass+proper) :
    d^2 ≤ L+4*L^2 := by linarith

#print axioms separation
#print axioms split
#print axioms saturation
#print axioms ratePenalty
#print axioms signs
#print axioms oddObstruction
#print axioms robustThree
end RecordArity
