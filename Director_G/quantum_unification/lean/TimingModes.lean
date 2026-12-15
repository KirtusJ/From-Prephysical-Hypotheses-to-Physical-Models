import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.GeomSum

namespace TimingModes

/- The skew sign row is the sum of two prefixes less the full sum.
The eigenvector and cancellation arguments work over any field
of characteristic zero, in particular over the complex numbers. -/
open Finset
variable {K : Type*} [Field K] [CharZero K]

def row (n j : ℕ) (z : K) :=
  (∑ k ∈ range n, if k < j then z^k else if j < k then -(z^k) else 0)

omit [CharZero K] in
theorem prefix_sum (n j : ℕ) (h : j ≤ n) (z : K) :
    (∑ k ∈ range n, if k < j then z^k else 0) = ∑ k ∈ range j, z^k := by
  rw [← sum_filter]
  have e : (range n).filter (fun k => k < j) = range j := by
    ext k
    simp only [mem_filter, mem_range]
    exact and_iff_right_of_imp (fun t => lt_of_lt_of_le t h)
  rw [e]

omit [CharZero K] in
theorem row_prefix (n j : ℕ) (h : j < n) (z : K) :
    row n j z = (∑ k ∈ range j, z^k) + (∑ k ∈ range (j+1), z^k)
      - (∑ k ∈ range n, z^k) := by
  rw [← prefix_sum n j h.le, ← prefix_sum n (j+1) h, ← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro k _
  rcases lt_trichotomy k j with h₁ | rfl | h₁
  · simp [h₁, Nat.lt_succ_of_lt h₁]
  · simp
  · simp [not_lt.mpr h₁.le, not_lt.mpr (show j+1 ≤ k from h₁), h₁]

theorem root_ne_one (n : ℕ) (z : K) (hz : z^n = -1) : z ≠ 1 := by
  rintro rfl
  rw [one_pow] at hz
  have h2 : (2:K) = 0 := by rw [show (2:K) = 1 + 1 by norm_num, eq_neg_iff_add_eq_zero.mp hz]
  norm_num at h2

omit [CharZero K] in
theorem eigen_product (n j : ℕ) (h : j < n) (z : K) (hz : z^n = -1) :
    row n j z * (z-1) = (1+z) * z^j := by
  rw [row_prefix n j h, sub_mul, add_mul, geom_sum_mul, geom_sum_mul, geom_sum_mul,
    hz, pow_succ]
  ring

theorem eigen (n j : ℕ) (h : j < n) (z : K) (hz : z^n = -1) :
    row n j z = ((1+z)/(z-1)) * z^j := by
  rw [div_mul_eq_mul_div, eq_div_iff (sub_ne_zero.mpr (root_ne_one n z hz))]
  exact eigen_product n j h z hz

omit [CharZero K] in
theorem distinct_cancel (n : ℕ) (z w : K) (hz : z^n = -1) (hw : w^n = -1)
    (hd : z ≠ w) (hw0 : w ≠ 0) :
    (∑ j ∈ range n, (z/w)^j) = 0 := by
  have h₁ : z/w ≠ 1 := fun e => hd ((div_eq_one_iff_eq hw0).mp e)
  have h₂ := geom_sum_mul (z/w) n
  rw [div_pow, hz, hw, div_self (neg_ne_zero.mpr one_ne_zero), sub_self] at h₂
  exact (mul_eq_zero.mp h₂).resolve_right (sub_ne_zero.mpr h₁)

#print axioms prefix_sum
#print axioms row_prefix
#print axioms root_ne_one
#print axioms eigen_product
#print axioms eigen
#print axioms distinct_cancel
end TimingModes
