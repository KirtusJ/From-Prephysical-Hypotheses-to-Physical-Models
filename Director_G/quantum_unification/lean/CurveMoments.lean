import Mathlib.Algebra.Group.ForwardDiff
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring

namespace CurveMoments

def df (n : ℕ) (f : ℝ → ℝ) (x : ℝ) : ℝ :=
  (fwdDiff (1:ℝ))^[n] f x

theorem step (n : ℕ) (f : ℝ → ℝ) (x : ℝ) :
    df (n+1) f x = df n f (x+1) - df n f x := by
  simp only [df,Function.iterate_succ_apply',fwdDiff]

theorem times (n : ℕ) (f : ℝ → ℝ) (x : ℝ) :
    df (n+1) (fun y => y*f y) x =
      x*df (n+1) f x + (↑n+1)*df n f (x+1) := by
  induction n generalizing x with
  | zero =>
    simp only [step]
    simp [df]
    ring
  | succ n ih =>
    rw [step,ih,ih]
    push_cast
    rw [step (n+1),step n,step n]
    ring

theorem lower (d n : ℕ) (hd : d < n) (x : ℝ) :
    df n (fun y => y^d) x = 0 := by
  induction d generalizing n x with
  | zero =>
    induction n generalizing x with
    | zero => exact (Nat.lt_irrefl _ hd).elim
    | succ n ih =>
      cases n with
      | zero => simp [step,df,fwdDiff]
      | succ n => rw [step,ih (Nat.succ_pos _),ih (Nat.succ_pos _),sub_zero]
  | succ d ih =>
    cases n with
    | zero => exact (Nat.not_lt_zero d.succ hd).elim
    | succ n =>
      simp only [pow_succ']
      rw [times n (fun y => y^d), ih _ (Nat.lt_of_succ_lt hd),
        ih _ (Nat.lt_of_succ_lt_succ hd)]
      ring

theorem leading (d : ℕ) (x : ℝ) :
    df d (fun y => y^d) x = d.factorial := by
  induction d generalizing x with
  | zero => simp [df]
  | succ d ih =>
    simp only [pow_succ']
    rw [times d (fun y => y^d),lower d _ (Nat.lt_succ_self d), ih, Nat.factorial_succ]
    push_cast
    ring

def moment (m j : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (2*m+1), ((-1:ℤ)^(2*m-k) * (2*m).choose k) •
    ((-(m:ℝ) + k • (1:ℝ))^2)^j

theorem centered (m j : ℕ) : moment m j =
    df (2*m) (fun y => y^(2*j)) (-(m:ℝ)) := by
  unfold moment df
  rw [fwdDiff_iter_eq_sum_shift]
  simp only [pow_mul]

theorem same (m j : ℕ) (h : j < m) : moment m j = 0 := by
  rw [centered,lower _ _ (Nat.mul_lt_mul_of_pos_left h (by decide))]

theorem separate (m : ℕ) : moment m m = (2*m).factorial := by
  rw [centered, leading]

-- The first unequal antidiagonal in the derivative Gram matrix.
theorem anti (f : ℕ → ℝ) (L : ℕ)
    (hs : ∀ k < L, f (k+1) + f k = 0) :
    ∀ k ≤ L, f k = (-1:ℝ)^k * f 0 := by
  intro k hk
  induction k with
  | zero => simp
  | succ k ih =>
    rw [eq_neg_of_add_eq_zero_left (hs k hk),ih (Nat.le_of_succ_le hk),pow_succ]
    ring

#print axioms times
#print axioms lower
#print axioms leading
#print axioms centered
#print axioms same
#print axioms separate
#print axioms anti
end CurveMoments
