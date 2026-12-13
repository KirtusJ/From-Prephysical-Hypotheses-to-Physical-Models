import Mathlib

namespace OneDial

/- b is the number of up moves. Exactly one of p repeats of
   a fixed horizontal move is on row zero, for any starting address. -/
theorem uniqueRow {p : ℕ} [Fact p.Prime] (b y : ZMod p) (hb : b ≠ 0) :
    ∃! i, y + i*b = 0 := by
  refine ⟨-y / b, ?_, ?_⟩
  · change y + (-y / b) * b = 0
    rw [div_mul_cancel₀ _ hb, add_neg_cancel]
  · intro u hu
    apply (eq_div_iff hb).mpr
    exact (eq_neg_of_add_eq_zero_right hu)

theorem rowBalance (p k : ℤ) : (p-k)*k + k*(k-p) = 0 := by ring

theorem current {p : ℕ} [Fact p.Prime] (a k v : ZMod p)
    (ha : a ≠ 0) (hk : k ≠ 0) :
    (a-v)*k + v*(k-(p : ZMod p)) ≠ 0 := by
  rw [ZMod.natCast_self, sub_zero]
  have h : (a-v)*k + v*k = a*k := by ring
  rw [h]
  exact mul_ne_zero ha hk

/- In the two-weight congruence design, both magnitudes bounded by m
   imply p ≤ 2m. -/
theorem peak (p k m : ℕ) (h : k ≤ m) (h' : p-k ≤ m) : p ≤ 2*m := by omega

theorem tight (r : ℤ) : r + (r - (2*r+1)) = -1 := by ring

theorem noUnits (ones neg : ℕ) (odd : Odd (ones+neg)) : ones ≠ neg := by
  intro h
  subst ones
  obtain ⟨r, hr⟩ := odd
  omega

#print axioms uniqueRow
#print axioms rowBalance
#print axioms current
#print axioms peak
#print axioms tight
#print axioms noUnits

end OneDial
