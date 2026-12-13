import Mathlib

/-! Counting ternary setting words, allowing adaptive choices of the node type.
    d is one more than the number of failures allowed. -/
namespace TrialTree

def tail : ℕ → ℕ → ℕ
  | _, 0 => 0
  | 0, _+1 => 1
  | n+1, d+1 => 2*tail n (d+1) + tail n d

def cap : ℕ → ℕ → ℕ → ℕ
  | 0, _, d => tail 0 d
  | n+1, 0, d => tail (n+1) d
  | n+1, m+1, d => 3*cap n m d

lemma noExtra (n d : ℕ) : cap n 0 d = tail n d := by
  cases n <;> rfl

lemma noBudget (n m : ℕ) : cap n m 0 = 0 := by
  induction n generalizing m with
  | zero => rfl
  | succ n ih =>
    cases m with
    | zero => rfl
    | succ m => simp [cap, ih]

theorem factor (n m d : ℕ) : cap (n+m) m d = 3^m * tail n d := by
  induction m with
  | zero => simp [noExtra]
  | succ m ih =>
    rw [← Nat.add_assoc, cap, ih, pow_succ]
    ring

theorem ordinary (n m d : ℕ) :
    2*cap n m (d+1) + cap n m d ≤ cap (n+1) m (d+1) := by
  induction n generalizing m with
  | zero =>
    cases m with
    | zero => rw [noExtra, noExtra, noExtra]; exact le_rfl
    | succ m => cases d <;> simp [cap,tail]
  | succ n ih =>
    cases m with
    | zero => rw [noExtra, noExtra, noExtra]; exact le_rfl
    | succ m =>
      simp only [cap]
      have := ih m

      omega

/-- At an ordinary node grant two passes even if fewer were possible.
    Each continuation can choose its own pattern of exceptions.
    A forbidden excess of exceptions kills that path. -/
inductive Count : ℕ → ℕ → ℕ → ℕ → Prop where
  | dead (n m d) : Count n m d 0
  | leaf (m d) : Count 0 m (d+1) 1
  | plain {n m d x y z} : Count n m (d+1) x → Count n m (d+1) y →
      Count n m d z → Count (n+1) m (d+1) (x+y+z)
  | extra {n m d x y z} : Count n m d x → Count n m d y →
      Count n m d z → Count (n+1) (m+1) d (x+y+z)

theorem bound {n m d k : ℕ} (h : Count n m d k) : k ≤ cap n m d := by
  induction h with
  | dead => exact Nat.zero_le _
  | leaf => exact le_rfl
  | @plain n m d x y z _ _ _ hx hy hz =>
    have := ordinary n m d
    omega
  | extra _ _ _ hx hy hz =>
    rw [cap]
    omega

#print axioms factor
#print axioms bound
end TrialTree
