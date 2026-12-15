import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace CylTimes

/- Finite Taylor test for distinct times in the outer factor, and
   distinct nonzero gaps in the inner factors. -/
open Finset
variable {ι 𝕜 : Type*} [Field 𝕜]

def coeff (s : Finset ι) (z a : ι → 𝕜) (k : ℕ) := ∑ i ∈ s, z i ^ k * a i

theorem difference (s : Finset ι) (z a : ι → 𝕜) (w : 𝕜) (k : ℕ) :
    coeff s z (fun i => (z i-w)*a i) k =
      coeff s z a (k+1) - w*coeff s z a k := by
  simp only [coeff,mul_sum,← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem powers (s : Finset ι) (z a : ι → 𝕜) (hz : Function.Injective z)
    (h : ∀ k, k<s.card → coeff s z a k = 0) :
    ∀ i ∈ s, a i = 0 := by
  classical
  induction s using Finset.induction_on generalizing a with
  | empty => simp
  | @insert i s hi ih =>
    have vanish : ∀ j ∈ s, (z j-z i)*a j = 0 := by
      apply ih (fun j => (z j-z i)*a j)
      intro k hk
      have r := difference (insert i s) z a (z i) k
      rw [h (k+1) (by rw [card_insert_of_not_mem hi]; omega),
          h k (by rw [card_insert_of_not_mem hi]; omega)] at r
      simpa [coeff,sum_insert,hi] using r
    have hv : ∀ j ∈ s, a j = 0 := by
      intro j hj
      apply (mul_eq_zero.mp (vanish j hj)).resolve_left
      exact sub_ne_zero.mpr (hz.ne (ne_of_mem_of_not_mem hj hi))
    have r := h 0 (by rw [card_insert_of_not_mem hi]; omega)
    rw [coeff,sum_insert hi,sum_eq_zero (fun j hj => by rw [hv j hj,mul_zero])] at r
    intro j hj
    rcases mem_insert.mp hj with ej|hj
    · subst j
      simpa using r
    · exact hv j hj

theorem gaps (s : Finset ι) (z a : ι → 𝕜) (hz : Function.Injective z)
    (hne : ∀ i ∈ s, z i ≠ 0)
    (h : ∀ k, k<s.card → coeff s z a (k+1) = 0) :
    ∀ i ∈ s, a i = 0 := by
  have hv : ∀ j ∈ s, z j * a j = 0 := by
    apply powers s z _ hz
    intro k hk
    simpa [coeff,pow_succ,mul_assoc] using h k hk
  exact fun i hi => (mul_eq_zero.mp (hv i hi)).resolve_left (hne i hi)

theorem order (s : Finset ι) (z a : ι → 𝕜) (hz : Function.Injective z)
    (h : ∃ i ∈ s, a i ≠ 0) :
    ∃ k < s.card, coeff s z a k ≠ 0 := by
  by_contra hf
  obtain ⟨i,hi,ha⟩ := h
  apply ha
  apply powers s z a hz _ i hi
  intro k hk
  exact by_contra (fun hn => hf ⟨k,hk,hn⟩)

theorem labels (x y : ℕ → ℝ) (initial : x 0 = y 0)
    (dif : ∀ i, x (i+1) - x i = y (i+1) - y i) :
    x = y := by
  funext n
  induction n with
  | zero => exact initial
  | succ n ih => linarith [dif n]

#print axioms difference
#print axioms powers
#print axioms gaps
#print axioms order
#print axioms labels
end CylTimes
