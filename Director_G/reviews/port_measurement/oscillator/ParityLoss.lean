import Mathlib
open Finset

namespace ParityLoss

/-- Given the binomial thinning law, each surviving quantum contributes a minus sign. -/
def outParity (n : ℕ) (g : ℝ) :=
  ∑ k ∈ range (n+1), (-(1-g))^k * g^(n-k) * (n.choose k : ℝ)

theorem plain (n : ℕ) (g : ℝ) : outParity n g = (2*g-1)^n := by
  rw [outParity, ← add_pow]
  ring_nf

theorem tagged (n : ℕ) (g : ℝ) :
    (-1 : ℝ)^n * outParity n g = (1-2*g)^n := by
  rw [plain, ← mul_pow]
  ring_nf

theorem two_modes (x y : ℕ) (g : ℝ) :
    (-1 : ℝ)^(x+y) * (outParity x g * outParity y g) = (1-2*g)^(x+y) := by
  rw [plain, plain, ← pow_add, ← mul_pow]
  ring_nf

theorem one_quantum : outParity 1 0 = -1 ∧ (-1 : ℝ) * outParity 1 0 = 1 := by
  norm_num [plain]

#print axioms plain
#print axioms tagged
#print axioms two_modes
#print axioms one_quantum
end ParityLoss
