import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace RingsParity

/- Exponential series after s = 8z. W and Q are the derivatives at
zero of W and W^(-l), respectively. Only the two triangular identities
are needed. No convergence or transcendence assumption occurs. -/

open Finset

def Integral (x : ℚ) := ∃ v : ℤ, x = v
def IsOdd (x : ℚ) := ∃ v : ℤ, x = 2*(v:ℚ)+1
def HasFactor (d : ℕ) (x : ℚ) := ∃ v : ℤ, x = d*(v:ℚ)

theorem odd_int {x : ℚ} (hx : IsOdd x) : Integral x := by
  obtain ⟨v, rfl⟩ := hx
  exact ⟨2*v+1, by push_cast; ring⟩

theorem odd_product {x y : ℚ} (hx : IsOdd x) (hy : IsOdd y) : IsOdd (x*y) := by
  obtain ⟨a, rfl⟩ := hx
  obtain ⟨b, rfl⟩ := hy
  exact ⟨2*a*b+a+b, by push_cast; ring⟩

theorem bessel (m n : ℕ) :
    IsOdd ((2*(n:ℚ)+1)*(4*(m:ℚ)^2-(2*(n:ℚ)+1)^2)) := by
  apply odd_product
  · exact ⟨n, by push_cast; rfl⟩
  · exact ⟨2*(m:ℤ)^2-2*(n:ℤ)^2-2*(n:ℤ)-1, by push_cast; ring⟩

theorem integral_sum (s : Finset ℕ) (f : ℕ → ℚ)
    (h : ∀ i ∈ s, Integral (f i)) : Integral (∑ i ∈ s, f i) := by
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert a s ha ih =>
    obtain ⟨z,hz⟩ := h a (mem_insert_self a s)
    obtain ⟨v,hv⟩ := ih (fun i hi => h i (mem_insert_of_mem hi))
    exact ⟨z+v, by rw [sum_insert ha, hz, hv, Int.cast_add]⟩

theorem twice_sum (s : Finset ℕ) (f : ℕ → ℚ)
    (h : ∀ i ∈ s, HasFactor 2 (f i)) : HasFactor 2 (∑ i ∈ s, f i) := by
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert a s ha ih =>
    obtain ⟨z,hz⟩ := h a (mem_insert_self a s)
    obtain ⟨v,hv⟩ := ih (fun i hi => h i (mem_insert_of_mem hi))
    exact ⟨z+v, by rw [sum_insert ha, hz, hv, Int.cast_add, mul_add]⟩

theorem parity (A W : ℕ → ℚ) (Q : ℕ → ℕ → ℚ)
    (ha : ∀ j, IsOdd (A j)) (hq : ∀ l, Q l 0 = 1)
    (hd : ∀ l n, Q l (n+1) = -(l:ℚ) *
      ∑ i ∈ range (n+1), (n.choose i : ℚ) * W (i+1) * Q (l+1) (n-i))
    (hw : ∀ n, W n = A n +
      ∑ i ∈ Ico 1 n, (n.choose i : ℚ) * A i * Q (2*i) (n-i))
    (n : ℕ) :
    IsOdd (W n) ∧ ∀ l, Integral (Q l n) ∧ (0 < n → HasFactor l (Q l n)) := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have om : IsOdd (W n) := by
      rw [hw]
      obtain ⟨a,he⟩ := ha n
      have hsum : HasFactor 2 (∑ i ∈ Ico 1 n, (n.choose i : ℚ) * A i * Q (2*i) (n-i)) := by
        apply twice_sum
        intro i hi
        obtain ⟨h1,h2⟩ := mem_Ico.mp hi
        obtain ⟨b,hb⟩ := odd_int (ha i)
        obtain ⟨v,hv⟩ := ((ih (n-i) (by omega)).2 (2*i)).2 (by omega)
        refine ⟨(n.choose i:ℤ)*b*i*v, ?_⟩
        rw [hb, hv]
        push_cast
        ring
      obtain ⟨z,hz⟩ := hsum
      refine ⟨a+z, ?_⟩
      rw [he, hz]
      push_cast
      ring
    refine ⟨om, ?_⟩
    intro l
    cases n with
    | zero => exact ⟨⟨1, by simp [hq]⟩, by omega⟩
    | succ k =>
      have hs : Integral (∑ i ∈ range (k+1), (k.choose i : ℚ) * W (i+1) * Q (l+1) (k-i)) := by
        apply integral_sum
        intro i hi
        have hle := mem_range.mp hi
        have wi : IsOdd (W (i+1)) := by
          by_cases e : i+1 = k+1
          · rw [e]; exact om
          · exact (ih (i+1) (by omega)).1
        obtain ⟨b,hb⟩ := odd_int wi
        obtain ⟨v,hv⟩ := ((ih (k-i) (by omega)).2 (l+1)).1
        refine ⟨(k.choose i:ℤ)*b*v, ?_⟩
        rw [hb,hv]
        push_cast
        ring
      obtain ⟨z,hz⟩ := hs
      rw [hd, hz]
      exact ⟨⟨-(l:ℤ)*z, by push_cast; ring⟩, fun _ => ⟨-z, by push_cast; ring⟩⟩

theorem nonzero {x : ℚ} (h : IsOdd x) : x ≠ 0 := by
  obtain ⟨v,hv⟩ := h
  intro he
  have eq : (((2*v+1:ℤ):ℚ)) = 0 := by push_cast; linarith
  have hh : 2*v+1 = 0 := by exact_mod_cast eq
  omega

#print axioms odd_int
#print axioms odd_product
#print axioms bessel
#print axioms integral_sum
#print axioms twice_sum
#print axioms parity
#print axioms nonzero
end RingsParity
