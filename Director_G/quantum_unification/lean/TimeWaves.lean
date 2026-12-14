import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Abel

/- On a space of smooth fields: L is half the wave operator,
T multiplies by t, D differentiates in time. The hypotheses state
the commutation relations. All sums are finite. -/
namespace TimeWaves
open Function Finset

variable {E : Type*} [AddCommGroup E]
variable (L D T : E →+ E)
variable (ld : ∀ v, L (D v) = D (L v)) (lt : ∀ v, L (T v) = T (L v) + D v)

include ld lt in
theorem pass (n : ℕ) (v : E) :
    L^[n+1] (T v) = T (L^[n+1] v) + (n+1) • D (L^[n] v) := by
  induction n with
  | zero => simp [lt]
  | succ n ih =>
    rw [iterate_succ_apply', ih, map_add, lt, map_nsmul, ld]
    rw [← iterate_succ_apply' L n v, iterate_succ_apply' L (n+1) v, succ_nsmul _ (n+1)]
    rw [add_assoc, add_comm (D _)]

omit ld lt in
theorem van (M : E →+ E) {v : E} (hv : M v = 0) (n : ℕ) :
    M^[n+1] v = 0 := by
  induction n with
  | zero => exact hv
  | succ n ih => rw [iterate_succ_apply', ih, map_zero]

include ld lt in
theorem lower (i : ℕ) {v : E} (hv : L v = 0) :
    ∀ n : ℕ, i < n → L^[n] (T^[i] v) = 0 := by
  induction i with
  | zero =>
    rintro (_ | n) h
    · exact False.elim (lt_irrefl _ h)
    exact van L hv n
  | succ i ih =>
    rintro (_ | n) h
    · exact False.elim (Nat.not_lt_zero _ h)
    rw [iterate_succ_apply' T i, pass L D T ld lt,
      ih (n+1) (by omega), ih n (by omega), map_zero, map_zero, smul_zero, add_zero]

include ld lt in
theorem diagonal (n : ℕ) {v : E} (hv : L v = 0) :
    L^[n] (T^[n] v) = n.factorial • D^[n] v := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [iterate_succ_apply' T n, pass L D T ld lt, lower L D T ld lt n hv (n+1) (by omega),
        map_zero,zero_add,ih,map_nsmul,smul_smul,Nat.factorial_succ,iterate_succ_apply' D n]

omit ld lt in
theorem distribute (M : E →+ E) (n r : ℕ) (w : ℕ → E) :
    M^[n] (∑ i ∈ range r, w i) = ∑ i ∈ range r, M^[n] (w i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [iterate_succ_apply', ih, map_sum]
    exact sum_congr rfl (fun i _ => (iterate_succ_apply' M n (w i)).symm)

include ld lt in
theorem top (w : ℕ → E) (n : ℕ) (free : ∀ i, L (w i) = 0)
    (hz : ∑ i ∈ range (n+1), T^[i] (w i) = 0) :
    n.factorial • D^[n] (w n) = 0 := by
  have h := congrArg (L^[n]) hz
  rw [distribute, sum_range_succ, diagonal L D T ld lt n (free n),
      sum_eq_zero (fun i hi => lower L D T ld lt i (free i) n (mem_range.mp hi)),zero_add] at h
  rw [h]
  cases n with
  | zero => rfl
  | succ k => exact van L (map_zero L) k

include ld lt in
theorem independent (w : ℕ → E) (free : ∀ i, L (w i) = 0)
    (shell : ∀ i, i.factorial • D^[i] (w i) = 0 → w i = 0)
    (m : ℕ) (hz : ∑ i ∈ range m, T^[i] (w i) = 0) :
    ∀ i < m, w i = 0 := by
  induction m with
  | zero => exact fun i h => False.elim (Nat.not_lt_zero i h)
  | succ n ih =>
    have hw := shell n (top L D T ld lt w n free hz)
    rw [sum_range_succ, hw] at hz
    have htz : T^[n] 0 = 0 := by
      cases n with
      | zero => rfl
      | succ k => exact van T (map_zero T) k
    rw [htz,add_zero] at hz
    intro i h
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h) with hi | rfl
    · exact ih hz i hi
    exact hw

#print axioms pass
#print axioms van
#print axioms lower
#print axioms diagonal
#print axioms distribute
#print axioms top
#print axioms independent
end TimeWaves
