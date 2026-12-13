import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
open scoped BigOperators
namespace SpinPairNorm

variable {n : ℕ} (a b : Fin n → ℝ)
def amp (i j : Fin n) := a i*b j+a j*b i
theorem symmetry (i j : Fin n) : amp a b i j = amp a b j i := by unfold amp; ring
theorem full_grid :
    (∑ i, ∑ j, (amp a b i j)^2) =
    2*(∑ i, (a i)^2)*(∑ i, (b i)^2)+2*(∑ i, a i*b i)^2 := by
  have piece (i j : Fin n) : (amp a b i j)^2 =
      (a i)^2*(b j)^2+(a j)^2*(b i)^2+(2*(a i*b i))*(a j*b j) := by
    unfold amp; ring
  simp only [piece,Finset.sum_add_distrib,←Finset.mul_sum,←Finset.sum_mul]
  ring
theorem pair_norm :
    (∑ i, ∑ j, if i<j then (amp a b i j)^2 else 0) =
    (∑ i, (a i)^2)*(∑ i, (b i)^2)+(∑ i, a i*b i)^2-
      2*∑ i, (a i)^2*(b i)^2 := by
  have split (i j : Fin n) : (amp a b i j)^2 =
      (if i<j then (amp a b i j)^2 else 0) +
      (if j<i then (amp a b j i)^2 else 0) +
      (if i=j then 4*(a i)^2*(b i)^2 else 0) := by
    rcases lt_trichotomy i j with h|h|h
    · simp [h,not_lt.mpr h.le,ne_of_lt h]
    · subst j; simp [amp]; ring
    · simp [h,not_lt.mpr h.le,ne_of_gt h,symmetry a b i j]
  have eqSum :
      (∑ i, ∑ j, if j<i then (amp a b j i)^2 else 0) =
      (∑ i, ∑ j, if i<j then (amp a b i j)^2 else 0) := Finset.sum_comm
  have diag (i : Fin n) :
      (∑ j, if i=j then 4*(a i)^2*(b i)^2 else 0)=4*((a i)^2*(b i)^2) := by
    simp [mul_assoc]
  have hs := Finset.sum_congr (Eq.refl (Finset.univ : Finset (Fin n)))
    (fun i _ => Finset.sum_congr (Eq.refl (Finset.univ : Finset (Fin n))) (fun j _ => split i j))
  rw [full_grid a b] at hs
  simp only [Finset.sum_add_distrib,eqSum,diag,←Finset.mul_sum] at hs
  linarith
#print axioms pair_norm
end SpinPairNorm
