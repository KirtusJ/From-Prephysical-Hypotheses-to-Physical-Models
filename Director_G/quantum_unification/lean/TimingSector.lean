import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace TimingSector

/- Energy pinching, one-sided evolution and the block compression.
Identify a matrix entry by the four energy labels of its row and column. -/
open Finset

theorem same_label (x y u v : ℝ) (h : x+y=u+v) : x = u ↔ y = v := by
  constructor <;> intro e <;> linarith

theorem relative (x y u v t : ℝ) (h : x+y=u+v) :
    t*(x-u) = -t*(y-v) := by
  have e : t*(x+y) = t*(u+v) := congrArg (fun r => t*r) h
  linarith only [e]

theorem both (x y u v : ℝ) (z : ℂ) :
    (if x=u then (if x+y=u+v then z else 0) else 0) =
    (if x=u ∧ y=v then z else 0) := by
  by_cases h : x = u
  · simp [h]
  · simp [h]

theorem transfer (x y u v : ℝ) (z : ℂ) :
    (if x=u then (if x+y=u+v then z else 0) else 0) =
    (if y=v then (if x+y=u+v then z else 0) else 0) := by
  by_cases h : x+y=u+v
  · simp only [h, if_true, same_label x y u v h]
  · simp [h]

theorem matching (a : ℤ → ℝ) (i j x : ℤ) (s : Finset ℤ)
    (z : x+(i-j) ∈ s) :
    (∑ y ∈ s, if i+x=j+y then a x*a y else 0) = a x * a (x+(i-j)) := by
  rw [sum_eq_single_of_mem (x+(i-j)) z]
  · rw [if_pos (show i+x=j+(x+(i-j)) by omega)]
  · intro y _ he
    rw [if_neg (show i+x ≠ j+y by omega)]

theorem compression (a : ℤ → ℝ) (i j : ℤ) (s : Finset ℤ)
    (hs : ∀ y, y ∉ s → a y = 0) :
    (∑ x ∈ s, ∑ y ∈ s, if i+x=j+y then a x*a y else 0) =
    ∑ x ∈ s, a x*a (x+(i-j)) := by
  apply sum_congr rfl
  intro x _
  by_cases h : x+(i-j) ∈ s
  · exact matching a i j x s h
  · rw [hs _ h,mul_zero]
    apply sum_eq_zero
    intro y hy
    have he : i+x ≠ j+y := by
      intro h₁
      apply h
      rw [show x+(i-j) = y by omega]
      exact hy
    rw [if_neg he]

theorem commutation {ι : Type*} (w : ι → ℝ) (a : ι → ι → ℂ)
    (h : ∀ i j, w i ≠ w j → a i j = 0) (r : ℝ → ℂ) (i j : ι) :
    r (w i)*a i j = a i j*r (w j) := by
  by_cases e : w i = w j
  · rw [e,mul_comm]
  · rw [h i j e,zero_mul,mul_zero]

#print axioms same_label
#print axioms relative
#print axioms both
#print axioms transfer
#print axioms matching
#print axioms compression
#print axioms commutation
end TimingSector
