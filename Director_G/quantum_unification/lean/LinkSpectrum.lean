import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace LinkSpectrum

/- Orthogonal product model and charged vectors. Pair fields are canonically
normalized and a shared plane rotates two occupied columns. -/

theorem minimum (a v p T u R : ℝ) (hw : a = 2*(v+10*u)*p) :
    u*T^2+v*R-a*T+10*(v+10*u)*p^2 =
    v*(R-T^2/10)+(v+10*u)/10*(T-10*p)^2 := by
  rw [hw]
  ring

theorem missing_direction (a v p u k : ℝ)
    (h : a = 2*(v+k*u)*p) :
    2*u*k*p-a = -2*v*p := by linarith

theorem neutral_rotation (r l C Y h : ℝ) (hs : h^2=r^2+l^2) :
    (r*C+l*Y)^2+(l*C-r*Y)^2=h^2*(C^2+Y^2) := by rw [hs]; ring

theorem splitting (r l C Y h : ℝ) (hs : h^2=r^2+l^2) :
    l*(r*C+l*Y)-r*(l*C-r*Y)=h^2*Y := by rw [hs]; ring

theorem strict_order (r l v : ℝ) (hr : 0<r) (hv : 0<v) :
    2*(l*v)^2 < 2*(r^2+l^2)*v^2 := by
  nlinarith [mul_pos (sq_pos_of_pos hr) (sq_pos_of_pos hv)]

theorem coupling (r l h e : ℝ) (hs : h^2=r^2+l^2) (he : h*e = r*l) :
    (r^2+l^2)*e^2 = r^2*l^2 := by rw [← hs, ← mul_pow, he]; ring

theorem symmetric_count : 2*100+110=2*45+3*55+54+1 := by norm_num

theorem index (f g r : ℤ) : (f-r)-(g-r)=f-g := by ring

#print axioms minimum
#print axioms missing_direction
#print axioms neutral_rotation
#print axioms splitting
#print axioms strict_order
#print axioms coupling
#print axioms symmetric_count
#print axioms index
end LinkSpectrum
