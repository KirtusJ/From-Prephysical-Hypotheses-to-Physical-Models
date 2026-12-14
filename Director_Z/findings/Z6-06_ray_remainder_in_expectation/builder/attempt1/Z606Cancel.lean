import Mathlib
open Complex ComplexConjugate

/-- Z6-06 builder, cancellation identity: with f = i(1 - conj(la) lb) M and c = lb M/(la - lb),
    f * conj c = -i |M|^2 (purely imaginary), given la ≠ lb and |lb| = 1. -/
theorem z606_cancel (la lb M : ℂ) (hab : la ≠ lb) (hb : conj lb * lb = 1) :
    (I * (1 - conj la * lb) * M) * conj (lb * M / (la - lb)) = -I * (M * conj M) := by
  have h : conj la - conj lb ≠ 0 := by
    intro h0
    apply hab
    have h1 : conj (conj la - conj lb) = 0 := by rw [h0]; simp
    simp at h1
    exact sub_eq_zero.mp h1
  rw [map_div₀, map_mul, map_sub]
  rw [mul_div_assoc', div_eq_iff h]
  linear_combination (-I * M * conj M * conj la) * hb

theorem z606_cancel_re (la lb M : ℂ) (hab : la ≠ lb) (hb : conj lb * lb = 1) :
    ((I * (1 - conj la * lb) * M) * conj (lb * M / (la - lb))).re = 0 := by
  rw [z606_cancel la lb M hab hb]
  rw [mul_conj]
  simp

#print axioms z606_cancel
#print axioms z606_cancel_re
