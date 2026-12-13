import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- G6 candidate ontology — givens and stipulations, partial v0.1.
   Scalar operational consequences. Matrices and quantum channels are checked
   separately in the accompanying proof and exact operator replay. -/
namespace SharedRead

theorem one_crossing (p q t epsilon distance : ℝ)
    (repeatPlus : 1 - epsilon ≤ p) (repeatMinus : q ≤ epsilon)
    (plusTest : p - t ≤ distance) (minusTest : t - q ≤ distance) :
    1/2 - epsilon ≤ distance := by
  linarith

/-- m i j is the probability of j at the fresh joint reread after outcome i.
    The pair premise uses the two output probes i and j, and the equal
    opposite-context outputs for those two input states. -/
theorem fixed_contexts (m : Fin 4 → Fin 4 → ℝ) (epsilon distance : ℝ)
    (mass : ∀ i, m i 0 + m i 1 + m i 2 + m i 3 = 1)
    (repeatFull : ∀ i, 1 - epsilon ≤ m i i)
    (pairTest : ∀ i j, i ≠ j →
      m i i + m j j - m i j - m j i ≤ 4 * distance) :
    1/2 - 2*epsilon/3 ≤ distance := by
  linarith only [mass 0, mass 1, mass 2, mass 3,
    repeatFull 0, repeatFull 1, repeatFull 2, repeatFull 3,
    pairTest 0 1 (by decide), pairTest 0 2 (by decide),
    pairTest 0 3 (by decide), pairTest 1 2 (by decide),
    pairTest 1 3 (by decide), pairTest 2 3 (by decide)]

/-- Two compatible binary reports supply the disk hypothesis. The distance
    test compares the retained sign on the two eigenpreparations. -/
theorem noisy_read (meter transverse k lowerMeter retained distance : ℝ)
    (meterMin : lowerMeter ≤ meter) (hm : 0 ≤ lowerMeter) (hk : 0 ≤ k)
    (disk : meter^2 + transverse^2 ≤ 1) (circle : lowerMeter^2 + k^2 = 1)
    (probe : retained - transverse ≤ 2 * distance) :
    (retained - k)/2 ≤ distance := by
  have lowerSq : lowerMeter^2 ≤ meter^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr meterMin) (add_nonneg (le_trans hm meterMin) hm)]
  have ht : transverse ≤ k := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr h) (by linarith : 0 < transverse + k)]
  linarith

end SharedRead
