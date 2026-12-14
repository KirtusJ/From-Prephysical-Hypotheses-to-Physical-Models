import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairWitness

-- Z = X + iY, with [X,Y] = i s.  Its ordered quadratic
-- expectation is the sum of variances minus s.
theorem reversed (v a b : ℝ) (conjugate : 0 ≤ v + a + b) (small : v - a - b < -2*b) :
    v - a + b < 0 ∧ 0 < a := by
  constructor <;> linarith

theorem one_pair {E : Type}
    (symp : E → E → ℝ)
    (v err : E → E → ℝ)
    (pos : ∀ x y, 0 ≤ v x y + symp x y - 1)
    (born : ∀ x y, err x y = v x y - symp x y + 1)
    (dense : ∀ ε : ℝ, 0 < ε → ∃ x y, err x y < ε) :
    ∃ x y, 0 < symp x y ∧ v x y - symp x y - 1 < 0 := by
  obtain ⟨x,y,h⟩ := dense 1 (by norm_num)
  rw [born] at h
  exact ⟨x,y,by linarith [pos x y],by linarith⟩

theorem rank_loss {v a : ℝ} (v0 : 0 ≤ v - a + 1) (d : ℝ)
    (full : v - a - 1 < 0) (cost : 2 ≤ d) :
    0 ≤ v+d-a-1 ∧ v-a+1 < d := by
  constructor <;> linarith

#print axioms reversed
#print axioms one_pair
#print axioms rank_loss
end PairWitness
