import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CrossGeometry

/- Conditional identities for an explicit field history. H, K are the two
   logarithmic rates. U and V are the normalized accelerations. -/
theorem eins (a r C k : ℝ) (ha : a ≠ 0) (hr : r ≠ 0) (eq : C*a = r^2+k) :
    let H := -r/a^2
    let K := r/a^2 - C/(2*a*r)
    let U := -C/(2*a^3) + k/a^4
    let V := C/a^3 - 3*k/a^4
    H^2+2*H*K = k/a^4 ∧ -(U+V+H*K) = k/a^4 ∧ -(2*U+H^2) = -k/a^4 := by
  dsimp
  obtain rfl : k = C*a-r^2 := by linarith
  constructor
  · field_simp
    ring
  constructor <;> field_simp <;> ring

theorem crossing (a r a₀ r₀ Q m C k : ℝ) (ha : 0 < a) (hr : 0 < r)
    (hb : 0 < a₀) (hs : 0 < r₀) (hm : 0 < m) (hc : 0 < C)
    (eq : C*a = r^2+k) (eq' : C*a₀ = r₀^2+k) (spec : Q = m*a₀^2) :
    (Q/(m*a^2) < 1 ↔ r₀ < r) ∧ (Q/(m*a^2) = 1 ↔ r₀ = r) := by
  have u : 0 < m*a^2 := mul_pos hm (pow_pos ha _)
  have p : 0 < m*(a+a₀)/C*(r+r₀) :=
    mul_pos (div_pos (mul_pos hm (add_pos ha hb)) hc) (add_pos hr hs)
  have d : m*a^2-Q = m*(a+a₀)/C*(r+r₀)*(r-r₀) := by
    have h : (r+r₀)*(r-r₀) = C*(a-a₀) := by linarith
    rw [mul_assoc, h, spec]
    field_simp
    ring
  rw [div_lt_iff₀ u, div_eq_iff u.ne', one_mul]
  constructor
  · rw [← sub_pos, d, mul_pos_iff_of_pos_left p, sub_pos]
  · rw [eq_comm, ← sub_eq_zero, d, mul_eq_zero, or_iff_right p.ne', sub_eq_zero, eq_comm]

/- Closed FLRW. x = (f²-1)/(m a²), t = tan eta, v = f'. At a
   stationary contact the expression in parentheses is m a² x''. -/
theorem tangency (f v t : ℝ) (stop : f*v = -t*(f^2-1)) :
    f^2 * (2*v^2 - 4*f^2*(f^2-1) + 8*t*f*v + (2+6*t^2)*(f^2-1)) =
    2*(f^2-1)*(f^2-2*f^4-t^2) := by
  have h := congrArg (fun z : ℝ => z^2) stop
  change (f*v)^2 = (-t*(f^2-1))^2 at h
  linarith only [h,congrArg (fun z : ℝ => 8*t*f^2*z) stop]

theorem upper (f t : ℝ) (hf : 1 < f^2) :
    2*(f^2-1)*(f^2-2*f^4-t^2) < 0 := by
  apply mul_neg_of_pos_of_neg (by linarith)
  nlinarith [sq_nonneg t,sq_nonneg (f^2-1)]

theorem lower (f t : ℝ) (hf : f^2 < 1) (ht : 1 < t^2) :
    0 < 2*(f^2-1)*(f^2-2*f^4-t^2) := by
  apply mul_pos_of_neg_of_neg (by linarith)
  nlinarith [sq_nonneg (4*f^2-1)]

#print axioms eins
#print axioms crossing
#print axioms tangency
#print axioms upper
#print axioms lower
end CrossGeometry
