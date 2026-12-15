import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue

namespace RingsRates

/- Proper rate, elapsed material phase, and identification at fixed pressure. -/
open Real

noncomputable def gap (x : ℝ) := x * cosh x - sinh x

theorem diff (x : ℝ) : HasDerivAt gap (x*sinh x) x := by
  unfold gap
  convert ((hasDerivAt_id' x).mul (hasDerivAt_cosh x)).sub (hasDerivAt_sinh x) using 1
  ring

theorem slope {v : ℝ} (hv : 0 ≤ v) : sinh v ≤ v * cosh v := by
  have m : MonotoneOn gap (Set.Ici (0:ℝ)) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici _)
    · exact fun x _ => (diff x).continuousAt.continuousWithinAt
    · exact fun x _ => (diff x).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [(diff x).deriv]
      have pos : (0:ℝ) ≤ x := interior_subset hx
      exact mul_nonneg pos (sinh_nonneg_iff.mpr pos)
  have h := m (Set.left_mem_Ici) (Set.mem_Ici.mpr hv) hv
  simpa [gap, sub_nonneg] using h

theorem material {b k v y : ℝ} (hb : 0 < b) (hk : b < k)
    (hv : 0 < v) (h : k*y*cosh v = b*sinh v) : y < v := by
  have hc := cosh_pos v
  have t := mul_le_mul_of_nonneg_left (slope hv.le) hb.le
  have j := mul_lt_mul_of_pos_right hk (mul_pos hv hc)
  apply lt_of_mul_lt_mul_left _ (mul_pos (lt_trans hb hk) hc).le
  linarith

theorem reversal {b k v u x y z : ℝ} (hb : 0 < b) (hk : b < k)
    (hv : 0 < v) (h : k*y*cosh v = b*sinh v) (hu : 0 ≤ u)
    (hx : 0 ≤ x) (hz : 0 < z) (e : y-x=z) : exp (-z)<1 ∧ 1<exp (u+v-z) := by
  have hy := material hb hk hv h
  exact ⟨exp_lt_one_iff.mpr (by linarith), one_lt_exp_iff.mpr (by linarith)⟩

theorem increasing {a x y : ℝ} (hxy : x < y) (hp : 0 ≤ a+y) (hb : a+y < 1) :
    (a+x)*exp (-x) < (a+y)*exp (-y) := by
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (x-y)) hp
  have g : a+x < (a+y)*exp (x-y) := by
    nlinarith [mul_pos (sub_pos.mpr hxy) (sub_pos.mpr hb)]
  calc
    _ < (a+y)*exp (x-y)*exp (-x) := mul_lt_mul_of_pos_right g (exp_pos _)
    _ = _ := by rw [mul_assoc, ← exp_add]; ring_nf

#print axioms diff
#print axioms slope
#print axioms material
#print axioms reversal
#print axioms increasing
end RingsRates
