import Mathlib

/- The clock construction's column-orthogonality step only.
   This file does not formalize the network, source independence, gate schedule,
   probability table, or Renou's theorem. Those have separate proofs/checks. -/
namespace ClockColumns

variable {C V : Type*} [Fintype C] [Fintype V] [DecidableEq C] [DecidableEq V]

def entry (e : Equiv.Perm C) (A : C → Matrix V V ℂ)
    (r s : C × V) : ℂ :=
  if r.1 = e s.1 then A s.1 r.2 s.2 else 0

theorem column_orthogonality (e : Equiv.Perm C) (A : C → Matrix V V ℂ)
    (hA : ∀ c j k, ∑ i, star (A c i j) * A c i k = if j = k then 1 else 0)
    (c d : C) (j k : V) :
    ∑ r : C × V, star (entry e A r (c,j)) * entry e A r (d,k) =
      if (c,j) = (d,k) then 1 else 0 := by
  classical
  by_cases h : c = d
  · subst d
    simpa [entry, Fintype.sum_prod_type, mul_ite, ite_mul] using hA c j k
  · have he : e c ≠ e d := fun hh => h (e.injective hh)
    have hp : (c,j) ≠ (d,k) := fun hh => h (congrArg Prod.fst hh)
    simp only [if_neg hp]
    apply Finset.sum_eq_zero
    intro r hr
    by_cases hc : r.1 = e c
    · have hd : r.1 ≠ e d := fun hh => he (hc.symm.trans hh)
      simp [entry, hc, hd, h]
    · simp [entry, hc]

end ClockColumns

#check ClockColumns.column_orthogonality
#print axioms ClockColumns.column_orthogonality
