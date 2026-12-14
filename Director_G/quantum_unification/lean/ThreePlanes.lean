import GaussMove
namespace ThreePlanes

/- Spectral separation. lo is the lowest eigenvalue, edge the third
   highest. The net supplies a vector of weight outside the bottom
   eigenline at most err. The last three dimensions carry at least
   mass w. No geometric existence premise is silently discharged. -/
theorem spectral_guard {lo edge err w : ℝ}
    (order : lo ≤ edge) (net : 0 ≤ (1-err)*lo+err*edge)
    (weight : err ≤ w) : 0 ≤ (1-w)*lo+w*edge := by
  nlinarith [mul_nonneg (sub_nonneg.mpr weight) (sub_nonneg.mpr order)]

theorem focus_trace {z t r : ℝ} (hr : 0 < r) (tiny : t ≤ r)
    (norm : 0 ≤ t) (h : z = t + r*(1-t)) : z ≤ 2*r := by
  nlinarith

theorem focus_floor {c z r u : ℝ} (hc : 0 ≤ c) (hz : 0 < z)
    (trace : z ≤ 2*r) (singular : c*r ≤ u) : c/2 ≤ u/z := by
  rw [le_div_iff₀ hz]
  nlinarith

theorem focus_flag {r z s n : ℝ} (hr : 0 < r) (hs : 0 < s) :
    (s/2)*(n/s)*(z/(2*r)) = (z*n)/(4*r) := by
  rw [div_mul_div_comm, div_mul_div_comm, div_eq_div_iff (by positivity) (by positivity)]
  ring

theorem bright {α t u B q : ℝ} (ba : 0 ≤ B) (bt : B ≤ 2*α*t)
    (aa : 0 ≤ α) (tu : 3*t/4 ≤ u) (loss : q ≤ 3/8) :
    0 ≤ α*u-B*q := by
  nlinarith [mul_le_mul_of_nonneg_left tu aa,
    mul_le_mul_of_nonneg_left loss ba]

theorem bright_average {α t B D R : ℝ} (hd : D < 1) :
    (D-R)*B + (1-D)*((α*t-B*(D-R))/(1-D)) = α*t := by
  rw [mul_div_cancel₀ _ (sub_ne_zero.mpr hd.ne')]
  ring

theorem bright_total {D R B : ℝ} (h : B+R=1) : B-(D-R)=1-D := by linarith

#print axioms spectral_guard
#print axioms focus_trace
#print axioms focus_floor
#print axioms focus_flag
#print axioms bright
#print axioms bright_average
#print axioms bright_total
end ThreePlanes
