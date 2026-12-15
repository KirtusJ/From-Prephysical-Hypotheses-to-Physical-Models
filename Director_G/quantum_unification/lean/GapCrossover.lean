import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace GapCrossover

/- a is lambda squared and b is pi. q = sqrt(a+p^2)+p.
   Keep b abstract to expose the dependence on normalization. -/
noncomputable def functional (a b q : ℝ) := 180/(b*q)+(q-a/q)^2/(16*b^2)

theorem parameter (p a s q : ℝ) (h : s^2=a+p^2) (g : q=s+p) (hq : q≠0) :
    q - a/q = 2*p := by
  field_simp
  rw [g]
  nlinarith

theorem scaled (a b p q : ℝ) (e : q-a/q=2*p) :
    functional a b q = 180/(b*q) + p^2/(4*b^2) := by
  unfold functional
  rw [e]
  ring

theorem remainder (a b q r : ℝ) (h : r^4=1440*b*r+a^2)
    (hb : b≠0) (hr : r≠0) (hq : q≠0) :
    functional a b q - functional a b r =
    (q-r)^2*(1+2*r/q+a^2/(q^2*r^2))/(16*b^2) := by
  unfold functional
  field_simp
  ring_nf
  rw [show a^2 = r^4-1440*b*r by linarith]
  ring

theorem minimal (a b q r : ℝ) (h : r^4=1440*b*r+a^2)
    (hb : 0<b) (hr : 0<r) (hq : 0<q) (hne : q≠r) :
    functional a b r < functional a b q := by
  apply sub_pos.mp
  rw [remainder a b q r h hb.ne' hr.ne' hq.ne']
  have u := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
  have v := div_pos (show 0<2*r by linarith) hq
  have w := div_nonneg (sq_nonneg a) (mul_nonneg (sq_nonneg q) (sq_nonneg r))
  have y : 0<1+2*r/q+a^2/(q^2*r^2) := by linarith
  exact div_pos (mul_pos u y) (mul_pos (by norm_num) (sq_pos_of_ne_zero hb.ne'))

theorem unique (a b q r : ℝ) (h : r^4=1440*b*r+a^2) (j : q^4=1440*b*q+a^2)
    (hb : 0<b) (hr : 0<r) (hq : 0<q) : q=r := by
  by_contra y
  exact lt_asymm (minimal a b q r h hb hr hq y) (minimal a b r q j hb hq hr (Ne.symm y))

theorem massless (b p : ℝ) (h : p^3=180*b) (hb : b≠0) (hp : p≠0) :
    (2*p)^4=1440*b*(2*p)+(0:ℝ)^2 ∧ functional 0 b (2*p)=135/(b*p) := by
  constructor
  · nlinarith only [congrArg (fun x : ℝ => x*p) h]
  unfold functional
  field_simp
  rw [show b=p^3/180 by linarith]
  ring

theorem squareCost (p b d : ℝ) (hb : b≠0) :
    p^2/(4*b^2)-d*p = (p-2*b^2*d)^2/(4*b^2)-b^2*d^2 := by
  field_simp
  ring

#print axioms parameter
#print axioms scaled
#print axioms remainder
#print axioms minimal
#print axioms unique
#print axioms massless
#print axioms squareCost
end GapCrossover
