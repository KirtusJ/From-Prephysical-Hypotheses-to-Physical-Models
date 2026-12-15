import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace OpticalOrbit

theorem matchCone (W l C : ℝ) (h : 2*l*W=1-C^2-l^2) :
    (W+l)^2 - W^2 = 1-C^2 := by linarith

theorem turning (W l C : ℝ) (h : 2*l*W=1-C^2-l^2) :
    2*l*(W-C) = (1-C-l)*(1+C+l) := by linarith

theorem boost (C W w : ℝ) (hc : 0 < C) (hW : 0 < W)
    (h : W^2 = w^2+C^2) : (w/W)^2 < 1 := by
  rw [div_pow, div_lt_iff₀ (pow_pos hW 2)]
  nlinarith [mul_pos hc hc]

theorem orbit (T t v d : ℝ) (hT : 0<T) (hv : v<1)
    (a : d ≤ v*t) (b : d ≤ v*(T-t)) : d < T/2 := by
  nlinarith [mul_pos (sub_pos.mpr hv) hT]

theorem nonzero (v a : ℝ) (h : v ≠ 0) (ha : 0<a)
    (p : 0 < 1+v) (m : 0 < 1-v) :
    a/(1+v) - a/(1-v) ≠ 0 := by
  intro hz
  have h1 := (div_eq_div_iff p.ne' m.ne').mp (sub_eq_zero.mp hz)
  apply h
  apply (mul_left_cancel₀ ha.ne')
  linarith

#print axioms matchCone
#print axioms turning
#print axioms boost
#print axioms orbit
#print axioms nonzero
end OpticalOrbit
