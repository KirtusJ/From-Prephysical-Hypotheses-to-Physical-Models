import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/- Equal-time covariance barriers. X may include a derivative label.
A connected contribution containing means is an open path. -/
namespace NoiseReach
variable {X : Type} {m : ℕ} {C : X → X → ℝ} {R : ℕ → X → Prop}
noncomputable section

def path (C : X → X → ℝ) (x : ℕ → X) : ℕ → ℝ
 | 0 => 1
 | n+1 => path C x n * C (x n) (x (n+1))

variable (x : ℕ → X)
theorem outward (cut : ∀ i < m, ∀ a b, R i a → C a b ≠ 0 → R (i+1) b)
    (start : R 0 (x 0)) {n : ℕ} (h : n ≤ m) (p : path C x n ≠ 0) :
    R n (x n) := by
  induction n with
  | zero => exact start
  | succ n ih =>
    rw [path] at p
    exact cut n h _ _ (ih (Nat.le_of_succ_le h) (left_ne_zero_of_mul p))
      (right_ne_zero_of_mul p)

theorem inward (cut : ∀ i < m, ∀ a b, R i a → C a b ≠ 0 → R (i+1) b)
    (sym : ∀ a b, C a b = C b a) {n : ℕ} (p : path C x n ≠ 0)
    (i : ℕ) (h : i+n ≤ m) (last : R i (x n)) : R (i+n) (x 0) := by
  induction n generalizing i with
  | zero => exact last
  | succ n ih =>
    rw [path] at p
    have y := right_ne_zero_of_mul p
    rw [sym] at y
    have eq : i+1+n = i+n.succ := by omega
    rw [← eq]
    exact ih (left_ne_zero_of_mul p) (i+1) (by omega)
      (cut i (by omega) _ _ last y)

theorem blind (cut : ∀ i < m, ∀ a b, R i a → C a b ≠ 0 → R (i+1) b)
    (sym : ∀ a b, C a b = C b a) (nested : ∀ k ≤ m, ∀ z, R k z → R m z)
    (f g : X → ℝ) (inner : ∀ z, f z ≠ 0 → R 0 z) (outer : ∀ z, R m z → g z = 0)
    {n : ℕ} (h : n ≤ m) :
    (f (x 0)+g (x 0)) * path C x n * (f (x n)+g (x n)) =
    (f (x 0)-g (x 0)) * path C x n * (f (x n)-g (x n)) := by
  by_cases p : path C x n = 0
  · simp [p]
  have H : f (x 0)*g (x n) = 0 := by
    by_cases hf : f (x 0)=0
    · simp [hf]
    exact mul_eq_zero.mpr (.inr (outer _ (nested n h _ (outward x cut (inner _ hf) h p))))
  have K : g (x 0)*f (x n) = 0 := by
    by_cases hf : f (x n)=0
    · simp [hf]
    have rr := inward x cut sym p 0 (by omega) (inner _ hf)
    rw [zero_add] at rr
    exact mul_eq_zero.mpr (.inl (outer _ (nested n h _ rr)))
  calc
    _ = (f (x 0)-g (x 0))*path C x n*(f (x n)-g (x n)) +
        (f (x 0)*g (x n) + g (x 0)*f (x n)) * (2*path C x n) := by ring
    _ = _ := by rw [H,K]; ring

#print axioms outward
#print axioms inward
#print axioms blind
end
end NoiseReach
