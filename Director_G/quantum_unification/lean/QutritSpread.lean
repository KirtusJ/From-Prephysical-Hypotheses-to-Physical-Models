import GaussMove

namespace QutritSpread

theorem determinant (t b : ℝ) :
    (2*t-b)*((1-2/33)*b+2/33*(1-t)) - 4/33*t*(1-t)
    = 31/33*b*(2*((32*t-1)/31)-b) := by ring

theorem straddling (t b : ℝ) :
    (2*t-b-(1-2/33)*b)*(2/33*(1-t)) - 4/33*t*(1-t)
    = -4*(32/33:ℝ)*b*(1-t)/33 := by ring

theorem bounds {t z b : ℝ} (active : 0 ≤ 32*t-1)
    (lo : 29/31 ≤ z) (hi : z ≤ 1)
    (rel : z*b=(32*t-1)/31) :
    0 ≤ b ∧ (32*t-1)/31 ≤ b ∧ b ≤ (32*t-1)/29 ∧
    0 ≤ (2*t-b)*((1-2/33)*b+2/33*(1-t))-4/33*t*(1-t) := by
  have hb : 0 ≤ b := by
    by_contra! hh
    nlinarith
  have h1 : (32*t-1)/31 ≤ b := by nlinarith
  have h2 : b ≤ (32*t-1)/29 := by nlinarith
  refine ⟨hb,h1,h2,?_⟩
  rw [determinant]
  exact mul_nonneg (by positivity) (by linarith)

/-- Upper tangent verified directly for the whole interval, without
    any appeal to differentiability at the clipping point. -/
theorem tangent {t b : ℝ} (ht : 0 ≤ t)
    (lo : max ((32*t-1)/31) 0 ≤ b)
    (hi : b ≤ max ((32*t-1)/29) 0) :
    ((34*t-1-32*b)/33)^2+4/33*t*(1-t) < ((1+t)/8)^2 := by
  rcases le_total (32*t-1) 0 with h|h
  · rw [max_eq_right (by linarith : (32*t-1)/29 ≤ 0)] at hi
    have h0 : b=0 := by linarith [le_max_right ((32*t-1)/31) 0]
    rw [h0, show ((34*t-1-32*0)/33)^2+4/33*t*(1-t)=((32*t+1)/33)^2 by ring]
    nlinarith
  · rw [max_eq_left (by linarith : 0 ≤ (32*t-1)/29)] at hi
    have h0 := le_trans (le_max_left ((32*t-1)/31) 0) lo
    let d := (34*t-1-32*b)/33
    let v := t/20+1/300
    have low : -v ≤ d := by dsimp [v,d]; linarith
    have high : d ≤ v := by dsimp [v,d]; linarith
    have red : d^2 ≤ v^2 := by nlinarith
    change d^2 + 4/33*t*(1-t) < ((1+t)/8)^2
    apply lt_of_le_of_lt (add_le_add_right red _)
    dsimp [v]
    nlinarith [sq_nonneg (t-11919/35465)]

theorem mixing {s b a : ℝ} (hs : 0 < s) :
    s/2*(b+2*(a-b)/s)+(1-s/2)*b = a := by
  rw [mul_add, show s/2*(2*(a-b)/s) = a-b by
    rw [div_mul_div_comm, div_eq_iff (by positivity)]
    ring]
  ring

theorem total_spread {ι : Type} (s : Finset ι) (w t f : ι → ℝ)
    (wt : ∑ i ∈ s, w i = 3) (born : ∑ i ∈ s, w i*t i=1)
    (bound : ∀ i ∈ s, f i ≤ w i*(1+t i)/4) :
    ∑ i ∈ s, f i ≤ 1 := by
  apply le_trans (Finset.sum_le_sum bound)
  simp only [mul_add,mul_one,div_eq_mul_inv,← Finset.sum_mul,Finset.sum_add_distrib,wt,born]
  norm_num

#print axioms determinant
#print axioms straddling
#print axioms bounds
#print axioms tangent
#print axioms mixing
#print axioms total_spread
end QutritSpread
