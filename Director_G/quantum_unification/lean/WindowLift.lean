import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Short edges of a chordless path or cycle have lengths below T.
Spatial triangle inequalities give 'tri'. The common multiplier r
on all midpoint times can tend to 1 from below. -/
namespace WindowLift
variable {T a b d r : ℝ}

theorem original (small : a < T) (tri : T ≤ a/2+d) : a/2 < d := by
  linarith

theorem twoMidpoints (ha : a < T) (hb : b < T)
    (tri : T ≤ a/2+d+b/2) :
    (a-b)/2 < d ∧ (b-a)/2 < d := by constructor <;> linarith

theorem legs (ha : 0 < a) (lo : 0 ≤ r) (hi : r < 1) :
    0 ≤ r*a/2 ∧ r*a/2 < a/2 := by
  constructor
  · linarith [mul_nonneg lo ha.le]
  · linarith [mul_lt_mul_of_pos_right hi ha]

/-- Only the intended legs approach null separation at the limit. -/
theorem limitPass (ha : a < T) (hb : b < T)
    (tri : T ≤ a/2+d+b/2) :
    0 < d ∧ (a/2-b/2)^2 < d^2 := by
  obtain ⟨ab,ba⟩ := twoMidpoints ha hb tri
  exact ⟨by linarith, by
    have h := mul_pos (sub_pos.mpr ab) (sub_pos.mpr ba)
    nlinarith⟩

theorem causalOpen (ha : a < T) (hb : b < T)
    (tri : T ≤ a/2+d+b/2) (lo : 0 ≤ r) (hi : r ≤ 1) :
    (r*a/2-r*b/2)^2 < d^2 := by
  have strict := (limitPass ha hb tri).2
  have le : r^2 ≤ 1 := by nlinarith
  have q := mul_le_mul_of_nonneg_right le (sq_nonneg (a/2-b/2))
  nlinarith only [strict,q]

/-- An inner and outer signal can travel on both arguments of the
kernel. Include the displacement of both mean packets as well. -/
theorem CauchyMargin {x y x' y' : ℝ} (ht : 0 < T)
    (left : x + 2*T < a) (right : b < y - 2*T)
    (h : x' ≤ x+T) (k : y-T ≤ y') :
    x' + T < a ∧ b < y'-T ∧ x' < a ∧ b < y' := by
  constructor
  · linarith
  exact ⟨by linarith,by linarith,by linarith⟩

theorem order {D c s : Nat} (hc : c ≤ 2*D+1) (hs : s ≤ c) :
    c+s+1 ≤ 4*D+3 := by omega

#print axioms original
#print axioms twoMidpoints
#print axioms legs
#print axioms limitPass
#print axioms causalOpen
#print axioms CauchyMargin
#print axioms order
end WindowLift
