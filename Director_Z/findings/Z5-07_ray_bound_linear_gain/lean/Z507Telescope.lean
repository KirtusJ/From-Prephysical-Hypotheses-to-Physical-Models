import Mathlib
/-! Z5-07, Step 2: the telescoping identity, in any additive commutative group.
With a s = Π_s* Y_s Π_s and b s = Π_{s-1}* Y_s Π_{s-1}:
  Σ_{s=1}^{n+1} (a s - b s) = a (n+1) - b 1 + Σ_{s=1}^{n} (a s - b (s+1)). -/
open Finset
theorem z507_telescope {G : Type*} [AddCommGroup G] (a b : ℕ → G) (n : ℕ) :
    ∑ s ∈ Icc 1 (n+1), (a s - b s) = a (n+1) - b 1 + ∑ s ∈ Icc 1 n, (a s - b (s+1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_Icc_succ_top (by omega), ih, Finset.sum_Icc_succ_top (by omega)]
    abel
#print axioms z507_telescope
