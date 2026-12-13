import Mathlib

namespace SourceClue

/-- The two eigenvalues of a weighted projector difference have the given
    trace and determinant. The full and reduced squared gaps then agree. -/
theorem gap (a b c r s : ℝ) (h : a+b=1) (tr : r+s=a-b)
    (det : r*s = -a*b*(1-c^2)) :
    (r-s)^2 = 1-4*a*b*c^2 := by
  calc
    _ = (r+s)^2-4*r*s := by ring
    _ = _ := by
      rw [tr, show 4*r*s = 4*(r*s) by ring, det]
      linear_combination (a+b+1)*h

/-- x and y are the weighted distances of the principal pure component
    and its residual mixture. The same x occurs on either side of an erasure. -/
theorem leakage (d l x y w : ℝ) (h : d ≤ x+y) (h' : x-y ≤ l)
    (loss : 2*y ≤ 1-w) (nonneg : 0 ≤ l) :
    max 0 (d+w-1) ≤ l := by
  exact max_le nonneg (by linarith)

/-- Two nonnegative off-block coefficients with separate spectral budgets.
    Their sum is the global contrast, their difference the largest proper one. -/
theorem allocation (d w : ℝ) (hd : 0 ≤ d) (cap : d ≤ 1/2)
    (hw : 1/2 ≤ w) (top : w ≤ 1) :
    ∃ x y : ℝ, 0 ≤ y ∧ y ≤ x ∧ 2*x ≤ w ∧ 2*y ≤ 1-w ∧
      x+y=d ∧ x-y=max 0 (d+w-1) := by
  refine ⟨d - min (d/2) ((1-w)/2), min (d/2) ((1-w)/2), ?_⟩
  rcases le_total (d/2) ((1-w)/2) with h | h
  · rw [min_eq_left h, max_eq_left (by linarith : d+w-1 ≤ 0)]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · rw [min_eq_right h, max_eq_right (by linarith : 0 ≤ d+w-1)]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem hidden (w purity : ℝ) (bound : max (0 : ℝ) (1/2+w-1) ≤ 0)
    (hp : purity ≤ w) : w ≤ 1/2 ∧ purity ≤ 1/2 := by
  have h := (le_max_right (0:ℝ) (1/2+w-1)).trans bound
  constructor <;> linarith

/-- Positive two-dimensional block with specified trace and coherence. -/
theorem block (w x a : ℝ) (hx : 2*x ≤ w) (pos : 0 ≤ x)
    (ha : a = (w+Real.sqrt (w^2-4*x^2))/2) :
    0 ≤ a ∧ a ≤ w ∧ a*(w-a) = x^2 := by
  have hw : 0 ≤ w := by linarith
  have hs : 0 ≤ w^2-4*x^2 := by
    nlinarith [pow_le_pow_left₀ (by positivity) hx 2]
  have h := Real.sq_sqrt hs
  have hn := Real.sqrt_nonneg (w^2-4*x^2)
  have ht : Real.sqrt (w^2-4*x^2) ≤ w := by nlinarith [sq_nonneg x]
  refine ⟨by linarith, by linarith, ?_⟩
  rw [ha]
  nlinarith

#print axioms gap
#print axioms leakage
#print axioms allocation
#print axioms hidden
#print axioms block
end SourceClue
