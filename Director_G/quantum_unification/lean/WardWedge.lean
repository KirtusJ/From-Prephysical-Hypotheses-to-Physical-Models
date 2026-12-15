import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace WardWedge

/- The auxiliary variable a is an extra spatial coordinate of a constant
coefficient wave equation. u=x1−x0 and v=x1+x0 are null coordinates. -/

def symbol (t x y z : ℝ) := 1 - t ^ 2 + x ^ 2 + y ^ 2 + z ^ 2

theorem null_form (p q y z : ℝ) :
    symbol (q-p) (q+p) y z = 1 + 4*p*q + y^2 + z^2 := by
  unfold symbol
  ring

theorem opposing_slopes (B b p q : ℝ) (hb : 0 ≤ b) (hB : 0 ≤ B)
    (hpl : -b ≤ p) (hpr : p ≤ B) (hql : -b ≤ q) (hqr : q ≤ B) :
    -(B*b) ≤ p*q := by
  rcases le_total 0 p with hp|hp
  · nlinarith [mul_le_mul_of_nonneg_left hql hp, mul_le_mul_of_nonneg_right hpr hb]
  · nlinarith [mul_le_mul_of_nonpos_left hqr hp, mul_le_mul_of_nonneg_right hpl hB]

theorem positive_margin (A B b p q y z : ℝ)
    (hprod : -(B*b) ≤ p*q) (hroom : 8*A^2*B*b ≤ 1) :
    1/2 ≤ symbol (A*q-A*p) (A*q+A*p) y z := by
  rw [null_form]
  nlinarith [mul_le_mul_of_nonneg_left hprod (sq_nonneg A), sq_nonneg y, sq_nonneg z]

theorem scaled_margin (A B b p q y z w l : ℝ)
    (hA : 0 ≤ A) (hb : 0 ≤ b) (hB : 0 ≤ B)
    (hpl : -b ≤ p) (hpr : p ≤ B) (hql : -b ≤ q) (hqr : q ≤ B)
    (hroom : 8*A^2*B*b ≤ 1)
    (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (hl0 : 0 ≤ l) (hl1 : l ≤ 1) :
    1/2 ≤ symbol (l*A*w*q - l*A*w*p) (l*A*w*q + l*A*w*p) y z := by
  have ha' := mul_nonneg (mul_nonneg hl0 hA) hw0
  have hd : l*A*w ≤ A := by
    calc
      _ ≤ 1*A*1 := mul_le_mul (mul_le_mul_of_nonneg_right hl1 hA) hw1 hw0 (by linarith)
      _ = A := by ring
  have hsq : (l*A*w)^2 ≤ A^2 := by nlinarith
  have hc := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hsq hB) hb
  exact positive_margin _ B b _ _ _ _
    (opposing_slopes B b p q hb hB hpl hpr hql hqr) (by linarith)

theorem compact_transition (A B : ℝ) (ha : 0 < A) (hb : 0 < B) :
    ∃ b : ℝ, 0 < b ∧ 8*A^2*B*b ≤ 1 := by
  let x := 8*A^2*B
  have hp : 0 < x := mul_pos (mul_pos (by norm_num) (pow_pos ha _)) hb
  exact ⟨x⁻¹, inv_pos.mpr hp, (mul_inv_cancel₀ hp.ne').le⟩

theorem graph_lower (m v g h r : ℝ) (h0 : 0 ≤ r) (h1 : g ≥ v-m*r)
    (h2 : h ≥ g) : h ≥ v-(m+1)*r := by linarith

#print axioms opposing_slopes
#print axioms null_form
#print axioms positive_margin
#print axioms scaled_margin
#print axioms compact_transition
#print axioms graph_lower
end WardWedge
