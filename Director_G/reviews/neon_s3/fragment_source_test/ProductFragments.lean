import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
open scoped BigOperators
namespace ProductFragments
variable {ι : Type*} [DecidableEq ι]
def missing (s : Finset ι) (x : ι → ℝ) := ∑ i ∈ s, ∏ j ∈ s.erase i, x j
theorem missing_cons (s : Finset ι) (x : ι → ℝ) (k : ι) (hk : k ∉ s) :
    missing (insert k s) x = (∏ j ∈ s, x j) + x k * missing s x := by
  unfold missing
  rw [Finset.sum_insert hk, Finset.erase_insert hk, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro i hi
  have hki : i ≠ k := by intro h; subst i; contradiction
  rw [Finset.erase_insert_of_ne hki.symm, Finset.prod_insert (by simp [hk])]
theorem product_bound (s : Finset ι) (x : ι → ℝ)
    (h0 : ∀ j ∈ s, 0 ≤ x j) (h1 : ∀ j ∈ s, x j ≤ 1) :
    missing s x ≤ 1 + ((s.card : ℝ)-1) * ∏ j ∈ s, x j := by
  induction s using Finset.induction_on with
  | empty => simp [missing]
  | @insert k s hk ih =>
    have h0s : ∀ j ∈ s, 0≤x j := fun j hj => h0 j (Finset.mem_insert_of_mem hj)
    have h1s : ∀ j ∈ s, x j≤1 := fun j hj => h1 j (Finset.mem_insert_of_mem hj)
    have hx := h0 k (Finset.mem_insert_self k s)
    have hy := h1 k (Finset.mem_insert_self k s)
    have hp := Finset.prod_le_one h0s h1s
    have hi := mul_le_mul_of_nonneg_left (ih h0s h1s) hx
    rw [missing_cons s x k hk, Finset.prod_insert hk,Finset.card_insert_of_not_mem hk,Nat.cast_add,Nat.cast_one]
    nlinarith [mul_nonneg (sub_nonneg.mpr hy) (sub_nonneg.mpr hp)]
-- Six ordered off-diagonal pairs of qutrits. Fsum is the sum of m bloc recovery
-- entanglement fidelities. Three diagonal pairs contribute m/3 in total.
theorem qutrit_sum_bound (m : ℕ) (hm : 1≤m) (eps Fsum : ℝ)
    (A P : Fin 6 → ℝ)
    (f : Fsum ≤ (3*m+(∑ z, A z))/9)
    (pair : ∀ z, A z ≤ 1+((m:ℝ)-1)*P z) (coh : ∀ z, P z≤eps) :
    Fsum ≤ 1+((m:ℝ)-1)*(1/3+2*eps/3) := by
  have hm' : (1:ℝ)≤m := by exact_mod_cast hm
  have each (z : Fin 6) : A z ≤ 1+((m:ℝ)-1)*eps :=
    (pair z).trans (add_le_add_left (mul_le_mul_of_nonneg_left (coh z) (sub_nonneg.mpr hm')) _)
  have hs := Finset.sum_le_sum (s := (Finset.univ : Finset (Fin 6))) (fun z _ => each z)
  simp at hs
  linarith
theorem two_clean (Fsum : ℝ) (h : Fsum ≤ 1+((2:ℝ)-1)*(1/3+2*0/3)) :
    Fsum ≤ 4/3 := by norm_num at h ⊢; linarith
theorem four_clean (Fsum : ℝ) (h : Fsum ≤ 1+((4:ℝ)-1)*(1/3+2*0/3)) :
    Fsum ≤ 2 ∧ Fsum/4 ≤ 1/2 := by norm_num at h ⊢; constructor <;> linarith
#print axioms product_bound
#print axioms qutrit_sum_bound
end ProductFragments
