import Mathlib

namespace Cursor

section Contact
variable {A : Type*} [Ring A]

/-- The nonnormalized gate N=1+q*z interchanges the coordinate
    z with the comparison q. The implementation divides N by sqrt 2. -/
theorem turn (q z : A) (hq : q*q = 1) (hz : z*z = 1) :
    (1+q*z)*z = q*(1+q*z) := by
  rw [add_mul, one_mul, mul_assoc, hz, mul_one, mul_add, mul_one,
      ← mul_assoc, hq, one_mul, add_comm]

theorem norm (q z : A) (hq : q*q = 1) (hz : z*z = 1) (h : z*q = -(q*z)) :
    (1+z*q)*(1+q*z) = 1+1 := by
  have hh : z*q*(q*z) = 1 := by
    rw [← mul_assoc, mul_assoc z q q, hq, mul_one, hz]
  rw [add_mul, one_mul, mul_add (z*q), mul_one, hh, h]
  abel

/-- On a link, old pair parity times the two same-rail
    parities equals new pair parity. -/
theorem relay (a b c d : A) (ha : a*a = -1) (hb : b*b = -1)
    (hab : Commute a b) (hbc : Commute b c) :
    (-(a*b)) * (-(a*c)) * (-(b*d)) = -(c*d) := by
  have e : a*b*(a*c) = -(b*c) := by
    rw [← mul_assoc, mul_assoc a b a, ← hab.eq, ← mul_assoc a a b,
        ha, neg_one_mul, neg_mul]
  have f : b*c*(b*d) = -(c*d) := by
    rw [← mul_assoc, mul_assoc b c b, ← hbc.eq, ← mul_assoc b b c,
        hb, neg_one_mul, neg_mul]
  rw [neg_mul_neg, e, neg_mul_neg, f]
end Contact

/-- Summing a per-position all-correct read. Conditional on completion
    the entire string agrees. Off the completed sector accidental
    successes still count. -/
theorem all_read {ι : Type*} [Fintype ι] (p r : ι → ℝ) (S : Finset ι)
    (hp : ∀ i, 0 ≤ p i) (hr : ∀ i, 0 ≤ r i) (hs : ∀ i ∈ S, r i = 1) :
    ∑ i ∈ S, p i ≤ ∑ i, p i * r i := by
  classical
  calc
    _ = ∑ i ∈ S, p i * r i := by
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [hs i hi, mul_one]
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ S)
      (fun i _ _ => mul_nonneg (hp i) (hr i))

/-- Explicit unclocked design after the spectral error estimate.
    N-1 = 200 k+1, and the averaging interval has length 6000 k. -/
theorem averaged (k loss : ℝ) (hk : 1 ≤ k)
    (h : loss ≤ k/(200*k+2) + 2*Real.sqrt ((200*k+1)*k)/(6000*k)) :
    loss < 1/100 := by
  have h0 : 0 < k := by linarith
  have h1 : k/(200*k+2) < 1/200 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  have h2 : Real.sqrt ((200*k+1)*k) < 15*k := by
    rw [Real.sqrt_lt (by positivity) (by positivity)]
    nlinarith
  have h3 : 2*Real.sqrt ((200*k+1)*k)/(6000*k) < 1/200 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  linarith

/-- Explicit completion design after the spectral error estimate.
    N-1 = 300 k+1, and the averaging interval has length 7200 k. -/
theorem delivery (k loss : ℝ) (hk : 1 ≤ k)
    (h : loss ≤ (k+1/2)/(300*k+2) + 2*Real.sqrt ((300*k+1)*k)/(7200*k)) :
    loss < 1/100 := by
  have h0 : 0 < k := by linarith
  have h1 : (k+1/2)/(300*k+2) < 1/200 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  have h2 : Real.sqrt ((300*k+1)*k) < 18*k := by
    rw [Real.sqrt_lt (by positivity) (by positivity)]
    nlinarith
  have h3 : 2*Real.sqrt ((300*k+1)*k)/(7200*k) < 1/200 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  linarith

#print axioms delivery
#print axioms turn
#print axioms norm
#print axioms relay
#print axioms all_read
#print axioms averaged
end Cursor
