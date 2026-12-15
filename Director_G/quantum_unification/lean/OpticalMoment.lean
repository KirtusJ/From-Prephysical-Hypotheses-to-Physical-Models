import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace OpticalMoment

theorem weightedPair (i j m : ℝ) :
    (i^2+j^2)*m^2 - 2*i*j*m^2 = ((i-j)*m)^2 := by ring

theorem termBound (i j m : ℝ) : 2*i*j*m^2 ≤ (i^2+j^2)*m^2 := by
  apply sub_nonneg.mp
  rw [weightedPair]
  exact sq_nonneg _

theorem tailPower (m a b : ℝ) (hm : 0<m) (hb : 0≤b)
    (h1 : a*m≤1) (h2 : b≤1) : a*b/m ≤ 1/m^2 := by
  have h := mul_le_mul h1 h2 hb zero_le_one
  rw [div_le_div_iff₀ hm (pow_pos hm 2)]
  nlinarith [mul_le_mul_of_nonneg_right h hm.le]

theorem fluctuation (n v c T S : ℝ) (hv : 0 ≤ v) (hc : 0 ≤ c)
    (hT : T = n + v + c) (h1 : v ≤ S*n) (h2 : c ≤ (1+S)*n) :
    n ≤ T ∧ T ≤ 2*(1+S)*n := by constructor <;> linarith

#print axioms weightedPair
#print axioms termBound
#print axioms tailPower
#print axioms fluctuation
end OpticalMoment
