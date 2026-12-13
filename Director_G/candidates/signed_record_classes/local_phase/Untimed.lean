import Mathlib

namespace Untimed

/-- In the traceless sector write E = even part, D = odd part and
    S = dephased start minus I/8. The variable deficit is ||E-S/2||².
    The projection identity holds for the infinite-time ensemble. -/
theorem budget (d e2 odd2 evenStart leak deficit : ℝ)
    (projection : e2 + odd2 = evenStart + leak)
    (square : deficit = e2 - evenStart + 1/32) (nonneg : 0 ≤ deficit)
    (traceBound : d^2 ≤ 2*odd2) :
    d^2 + 2*deficit ≤ 1/16 + 2*leak ∧ d^2 ≤ 1/16 + 2*leak := by
  constructor <;> linarith

theorem hidden (d e2 odd2 evenStart deficit : ℝ)
    (projection : e2 + odd2 = evenStart)
    (square : deficit = e2 - evenStart + 1/32) (nonneg : 0 ≤ deficit)
    (traceBound : d^2 ≤ 2*odd2) : d ≤ 1/4 := by
  nlinarith

/-- Loss of exact hiding and imperfect averaging enter separately. -/
theorem robust (d e2 odd2 evenStart leak deficit L error : ℝ)
    (projection : e2 + odd2 ≤ evenStart + leak + error)
    (square : deficit = e2 - evenStart + 1/32) (nonneg : 0 ≤ deficit)
    (traceBound : d^2 ≤ 2*odd2) (observable : 2*leak ≤ L) :
    d^2 ≤ 1/16 + L + 2*error := by linarith

/-- The matched two-angle protocol has hidden contrast half the
    mean squared sine. Mean square cosine is its complement. -/
theorem paired (avgCos2 avgSin2 : ℝ)
    (norm : avgCos2 + avgSin2 = 1)
    (balanced : avgCos2 = avgSin2) :
    avgSin2/2 = 1/4 := by linarith

/-- In the disconnected protocol the single-plane cosine is visible. -/
theorem pointwise (cosine L : ℝ) (visible : |cosine| ≤ 2*L)
    (hidden : L = 0) : cosine = 0 := by
  apply abs_eq_zero.mp
  linarith [abs_nonneg cosine]

#print axioms budget
#print axioms hidden
#print axioms robust
#print axioms paired
#print axioms pointwise
end Untimed
