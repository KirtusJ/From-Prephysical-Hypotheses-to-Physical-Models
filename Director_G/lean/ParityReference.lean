import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
Sum the weights of pairs of binary reference words according to whether their
parities agree or disagree. In a product, agreements combine equal parities
and disagreements combine opposite ones. The two real inputs are the sum of
the diagonal entries and the sum of the off-diagonal entries of a Hermitian block.
-/
namespace ParityReference

def sums (d c : ℝ) : Nat → ℝ × ℝ
  | 0 => (1,0)
  | n+1 =>
    let p := sums d c n
    (p.1*d + p.2*c, p.1*c + p.2*d)

theorem total_and_contrast (d c : ℝ) (n : Nat) :
    (sums d c n).1 + (sums d c n).2 = (d+c)^n ∧
    (sums d c n).1 - (sums d c n).2 = (d-c)^n := by
  induction n with
  | zero => simp [sums]
  | succ n ih =>
    constructor
    · change ((sums d c n).1*d + (sums d c n).2*c) +
          ((sums d c n).1*c + (sums d c n).2*d) = _
      rw [pow_succ, ← ih.1]
      ring
    · change ((sums d c n).1*d + (sums d c n).2*c) -
          ((sums d c n).1*c + (sums d c n).2*d) = _
      rw [pow_succ, ← ih.2]
      ring

/-- a = D₀₀ D₁₁, b = |D₀₁|². The physical event assigns candidate words
    01 and 10 to opposite reference parities. -/
theorem swap_weight (a b d c : ℝ) (n : Nat) :
    2*(a*(sums d c n).1 + b*(sums d c n).2) =
    (a+b)*(d+c)^n + (a-b)*(d-c)^n := by
  obtain ⟨h1,h2⟩ := total_and_contrast d c n
  rw [← h1, ← h2]
  ring

theorem negative_iff (a b d c : ℝ) (n : Nat) :
    a*(sums d c n).1 + b*(sums d c n).2 < 0 ↔
    (a+b)*(d+c)^n < (b-a)*(d-c)^n := by
  have h := swap_weight a b d c n
  constructor <;> intro hlt <;> linarith

theorem mixed_reference_example :
    (1:ℝ)/16*(sums (3/4) (-1/4) 1).1 + (1:ℝ)/8*(sums (3/4) (-1/4) 1).2 = 1/64 ∧
    (1:ℝ)/16*(sums (3/4) (-1/4) 2).1 + (1:ℝ)/8*(sums (3/4) (-1/4) 2).2 = -(1/128) := by
  norm_num [sums]

#print axioms total_and_contrast
#print axioms swap_weight
#print axioms negative_iff
#print axioms mixed_reference_example
end ParityReference
