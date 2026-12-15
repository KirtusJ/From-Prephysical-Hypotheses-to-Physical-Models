import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GapPanels

/- Bounds used for analytic quadrature over positive mass. The variables
X and Y stand for real and imaginary parts of the squared frequency. -/
theorem divisor (K T X Y : ℝ) (hk : 36 ≤ K) (ht : 0 ≤ T)
    (hx : 0 ≤ X) (hu : (K+X)^2+Y^2 ≤ (40+2*T)^2) :
    36/(40+2*T)^2 ≤ (K+X)/((K+X)^2+Y^2) := by
  have a : 0<K+X := by linarith
  have b := add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero a.ne') (sq_nonneg Y)
  have c : 0<(40+2*T)^2 := sq_pos_of_ne_zero (by linarith)
  rw [div_le_div_iff₀ c b]
  have d : 36≤K+X := by linarith
  exact le_trans (mul_le_mul_of_nonneg_left hu (by norm_num))
    (mul_le_mul_of_nonneg_right d c.le)

theorem squareDisk (z x u v t : ℝ)
    (ht : t^2=z^2+x^2) (hx : 0≤x) (hu : 9*(u^2+v^2)≤t^2)
    (hp : 0≤t) :
    2*t^2 ≤ 9*(z^2+(x+u)^2-v^2) ∧ z^2+(x+u)^2+v^2 ≤ 16*t^2/9 := by
  have h : x≤t := by nlinarith
  have l : -(t/3) ≤ u := by nlinarith [sq_nonneg v]
  have r : u ≤ t/3 := by nlinarith [sq_nonneg v]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left l hx, mul_le_mul_of_nonneg_right h hp, sq_nonneg u]
  · nlinarith [mul_le_mul_of_nonneg_left r hx, mul_le_mul_of_nonneg_right h hp]

theorem diskSum (m t : ℝ) (ht : t≠0) :
    ((1+t)^2) * (40+m^2) * (40+2*t^2)^2/(8*t^2) *
      (t/3)*(t/3)*72 = (1+t)^2*(40+m^2)*(40+2*t^2)^2 := by
  field_simp
  ring

theorem tail (t s : ℝ) (hs : 8≤s) (ht : s≤t) (hw : t^2≤2*s^2) :
    1+t/2+t^2/12 ≤ t^2 ∧ t*(40+t^2) ≤ 5*s^3 := by
  have h : t≤3*s/2 := by nlinarith
  have k : 40+t^2≤3*s^2 := by nlinarith
  constructor
  · nlinarith
  · have u := mul_le_mul h k (by nlinarith) (by linarith)
    nlinarith [mul_nonneg (show 0≤s by linarith) (sq_nonneg s)]

theorem moment (t : ℝ) :
    (t^3+3*t^2+6*t+6)-(3*t^2+6*t+6)=t^3 := by ring

theorem positiveExact (exact integral sample r : ℝ)
    (l : exact-r ≤ integral) (h : integral ≤ exact+r)
    (u : exact-r ≤ sample) (v : sample ≤ exact+r) :
    sample-2*r ≤ integral ∧ integral ≤ sample+2*r := by constructor <;> linarith

#print axioms divisor
#print axioms squareDisk
#print axioms diskSum
#print axioms tail
#print axioms moment
#print axioms positiveExact
end GapPanels
