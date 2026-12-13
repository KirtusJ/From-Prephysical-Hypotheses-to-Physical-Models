import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Geometric bound for three nonnegative trine projection magnitudes.
The only ordering information needed is the exact relation w = u + v.
-/
namespace TrineEchoGeometry

def mismatch (z u v w : ℝ) : ℝ := |z-u| + |z-v| + |z-w|

theorem coordinate_bounds {u v w z : ℝ} (hw : w = u+v) :
    z ≤ mismatch z u v w ∧ u ≤ mismatch z u v w ∧
    v ≤ mismatch z u v w ∧ w ≤ 2*mismatch z u v w := by
  let S := mismatch z u v w
  have hz : z ≤ S := by
    dsimp [S, mismatch]
    linarith [le_abs_self (z-u),le_abs_self (z-v),neg_le_abs (z-w)]
  have hu : u ≤ S := by
    dsimp [S, mismatch]
    linarith [abs_nonneg (z-u),le_abs_self (z-v),neg_le_abs (z-w)]
  have hv : v ≤ S := by
    dsimp [S, mismatch]
    linarith [le_abs_self (z-u),abs_nonneg (z-v),neg_le_abs (z-w)]
  exact ⟨hz,hu,hv,by change w ≤ 2*S; linarith⟩

/-- The homogeneous inequality, before imposing pure-state normalization. -/
theorem energy_le {u v w z : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (hz : 0 ≤ z)
    (hw : w = u+v) :
    z^2 + (2/3:ℝ) * (u^2 + v^2 + w^2) ≤ 5*(mismatch z u v w)^2 := by
  obtain ⟨hzS,huS,hvS,hwS⟩ := coordinate_bounds (z := z) hw
  have hw0 : 0 ≤ w := by linarith
  have b₁ := mul_self_le_mul_self hz hzS
  have b₂ := mul_self_le_mul_self hu huS
  have b₃ := mul_self_le_mul_self hv hvS
  have b₄ := mul_self_le_mul_self hw0 hwS
  nlinarith only [b₁,b₂,b₃,b₄]

theorem pure_bound {u v w z : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (hz : 0 ≤ z)
    (hw : w = u+v) (hn : z^2 + (2/3:ℝ)*(u^2+v^2+w^2) = 1) :
    1 ≤ 5*(mismatch z u v w)^2 := by
  rw [← hn]
  exact energy_le hu hv hz hw

/-- Normalized data at which equality holds. -/
theorem attained :
    ∃ z : ℝ, 0 < z ∧
      z^2 + (2/3:ℝ)*(z^2+z^2+(z+z)^2) = 1 ∧
      5*(mismatch z z z (z+z))^2 = 1 := by
  let z := Real.sqrt (1/5)
  have hz : 0 < z := Real.sqrt_pos.2 (by norm_num)
  have hsq : z^2 = 1/5 := Real.sq_sqrt (by norm_num)
  have hm : mismatch z z z (z+z) = z := by
    simp [mismatch, abs_of_nonneg hz.le]
  exact ⟨z,hz,by nlinarith only [hsq],by rw [hm]; nlinarith only [hsq]⟩

end TrineEchoGeometry
