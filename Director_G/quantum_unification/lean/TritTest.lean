import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Trit
set_option maxHeartbeats 600000
noncomputable section

def eq1 (i j : Fin 3) : ℤ := if i=j then 1 else 0
def positive (h : Bool) : ℤ := if h then 1 else 0

/-- x,y,z are messages for three calibration inputs, r for the fourth input.
    A and B are the ternary and binary readout. -/
theorem table (x y z r : Fin 3) (A : Fin 3 → Fin 3) (B : Fin 3 → Bool) :
    eq1 (A x) 0 + eq1 (A y) 1 + eq1 (A z) 2 +
    eq1 (A r) 0 + positive (B r) - positive (B x) ≤ 4 := by
  by_cases rx : r=x
  · subst r
    simp only [positive,eq1]
    split_ifs <;> omega
  by_cases ry : r=y
  · subst r
    simp only [positive,eq1]
    split_ifs <;> omega
  by_cases rz : r=z
  · subst r
    simp only [positive,eq1]
    split_ifs <;> omega
  have T : x=y ∨ x=z ∨ y=z := by omega
  rcases T with h|h|h <;> subst_vars <;> simp only [positive,eq1] <;> split_ifs <;> omega

/-- A single cell-error bound does not automatically cover all six terms.
    In this version the common scale is added six times. -/
theorem robust {x y z a b c δ : ℝ} (hx : 1-δ ≤ x) (hy : 1-δ ≤ y) (hz : 1-δ ≤ z)
    (ha : 1/2-δ ≤ a) (hb : 13/16-δ ≤ b) (hc : c ≤ 1/4+δ)
    (valid : x+y+z+a+b-c ≤ 4) : (1:ℝ)/96 ≤ δ := by
  linarith

/-- Real gate overlaps for y=(1+i,-1,-1)/2, z=(1,-1,-1+i)/2. -/
theorem witness :
    (1:ℤ)^2+1^2+(-1)^2+(-1)^2 = 4 ∧
    (1:ℤ)^2+(-1)^2+(-1)^2+1^2 = 4 ∧
    ((1:ℤ)*1 + (-1)*(-1) + (-1)*(-1))^2 + (1*1 - 1*(-1))^2 = 13 ∧
    (3:ℝ)+1/2+13/16-1/4 = 4+1/16 := by norm_num

#print axioms table
#print axioms robust
#print axioms witness
end
end Trit
