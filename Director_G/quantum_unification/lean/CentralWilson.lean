import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace CentralWilson

/- Vector multiplicities. Two commuting Spin lifts have minus
   counts divisible by four and have even common support. -/
theorem even_blocks (a b c d : ℕ) (h : a+b+c+d=10)
    (k : (b+d)%4=0) (l : (c+d)%4=0) (m : d%2=0) :
    a%2=0 ∧ b%2=0 ∧ c%2=0 ∧ d%2=0 ∧
    a/2+b/2+c/2+d/2=5 := by omega

theorem oriented (b c d : ℕ)
    (k : (b+d)%4=0) (l : (c+d)%4=0) (m : d%2=0) :
    b/2%2=c/2%2 ∧ c/2%2=d/2%2 := by omega

theorem no_anticommutation (a b : ℕ) (e : a+b=10) (h : a=b) (p : a%2=0) :
    False := by omega

theorem fixed_algebra (m n : ℕ) (h : m+n=5) (g : m=3 ∨ n=3) :
    m*m+n*n=13 := by
  rcases g with rfl | rfl
  · have : n=2 := by omega
    subst n
    decide
  · have : m=2 := by omega
    subst m
    decide

theorem sign_selection (m : ℕ) (h : m=2 ∨ m=3) :
    (if m%2=0 then m else 5-m)=2 := by
  rcases h with rfl|rfl <;> decide

theorem dimension (n : ℕ) :
    2*n + 2*(5-n)=10 ↔ n≤5 := by omega

#print axioms even_blocks
#print axioms oriented
#print axioms no_anticommutation
#print axioms fixed_algebra
#print axioms sign_selection
#print axioms dimension
end CentralWilson
