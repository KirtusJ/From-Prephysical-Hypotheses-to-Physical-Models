import Mathlib

namespace ReplayCost
def loss (x y : Bool) : ℕ := if x = y then 0 else 1

theorem twoTicks (a b ref guess : Bool) (clean : a = ref ∨ b = ref) :
    loss a ref + loss b ref ≤ loss a guess + loss b guess := by
  revert clean
  revert a b ref guess
  decide

-- A permutation of the common comparison cycle fixes the baseline and
-- rival outputs, and pairs every defect with a clean target tick.
theorem optimal {I : Type*} [Fintype I] (pair : Equiv.Perm I)
    (target ref rival : I → Bool)
    (hr : ∀ i, ref (pair i) = ref i) (hs : ∀ i, rival (pair i) = rival i)
    (hc : ∀ i, target i = ref i ∨ target (pair i) = ref (pair i)) :
    ∑ i, loss (target i) (ref i) ≤ ∑ i, loss (target i) (rival i) := by
  let cost (r : I → Bool) (i : I) := loss (target i) (r i)
  have h : ∀ i, cost ref i + cost ref (pair i) ≤ cost rival i + cost rival (pair i) := by
    intro i
    have c := hc i
    rw [hr] at c
    simp only [cost, hr, hs]
    exact twoTicks _ _ _ _ c
  have d := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Equiv.sum_comp pair (cost ref),
    Equiv.sum_comp pair (cost rival)] at d
  change ∑ i, cost ref i ≤ ∑ i, cost rival i
  omega

#print axioms optimal
end ReplayCost
