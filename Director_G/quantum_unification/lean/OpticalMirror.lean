import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace OpticalMirror

theorem doppler (l r v : ℝ) (matchSpeed : l * (1 + v) = r * (1 - v))
    (hp : 1 + v ≠ 0) : l = r * ((1 - v) / (1 + v)) := by
  field_simp
  linarith

theorem adapted (l r a b v c : ℝ) (h : l * (1+v) = r * (1-v))
    (ha : a * (1+v) = c) (hb : b * (1-v) = c)
    (hc : c ≠ 0) (h1 : a ≠ 0) (h2 : b ≠ 0) : l/a = r/b := by
  apply (mul_left_cancel₀ hc)
  calc
    c * (l/a) = l * (1+v) := by rw [← ha]; field_simp; ring
    _ = r * (1-v) := h
    _ = c * (r/b) := by rw [← hb]; field_simp; ring

theorem curvature (u v a s t k c : ℝ)
    (hu : (1+v)*u - (1-v)*s = k)
    (ht : (1+v)*a - (1-v)*t = k) (hc : c ≠ 0) :
    (u-a)*(1+v)/c = (s-t)*(1-v)/c := by
  field_simp
  linarith

theorem rigid (v L : ℝ) (a : 0 < 1-v) (b : 0 < 1+v) :
    L/(1-v)+L/(1+v) = 2*L/((1-v)*(1+v)) := by
  field_simp
  ring

#print axioms doppler
#print axioms adapted
#print axioms curvature
#print axioms rigid
end OpticalMirror
