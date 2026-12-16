import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace CommonScale

/- Polarization estimates, trace normalization and finite moment robustness. -/
theorem roots (r a b d v : ℝ) (ha : 0<a) (hd : 0<d)
    (e : 36*d≤a^2) (h : b≥a) (l : -36≤v) (u : v≤0)
    (p : r≥0) (q : r^2=b^2+d*v/4) : 4*b/5<r ∧ r≤b := by
  have hb : 0<b := by linarith
  have t : 36*d≤b^2 := by nlinarith
  constructor
  · by_contra! he
    have e1 : r^2≤(4*b/5)^2 := by nlinarith
    nlinarith
  · nlinarith

theorem lower (u v w z b d : ℝ) (hb : b≥0)
    (h : u>4*b/5) (i : v>4*b/5) (j : w>4*b/5) (k : z≤b)
    (g : d≤b) : (u+v+w+z)/2-z>d/2 := by linarith

theorem average (r s t u : ℝ) :
    (r+s+t+u)^2 ≤ 4*(r^2+s^2+t^2+u^2) := by
  nlinarith [sq_nonneg (r-s),sq_nonneg (r-t),sq_nonneg (r-u),
    sq_nonneg (s-t),sq_nonneg (s-u),sq_nonneg (t-u)]

theorem correction (C e u v : ℝ)
    (hu : -e≤u ∧ u≤e) (hv : -e≤v ∧ v≤e) :
    -2*e≤(C+u+v)-C ∧ (C+u+v)-C≤2*e := by
  constructor <;> linarith [hu.1,hu.2,hv.1,hv.2]

theorem contraction (L x : ℝ) (h : L<1/2) (p : 0≤x) (q : x≤2*L*x) : x=0 := by
  nlinarith

theorem trace_norm (v u : ℝ) :
    (8*v+10*(2*v)+32*v+6*u+54*u)/60 = v+u := by ring

#print axioms roots
#print axioms lower
#print axioms average
#print axioms correction
#print axioms contraction
#print axioms trace_norm
end CommonScale
