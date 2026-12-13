import Mathlib

namespace PhaseCapacity
open Finset

/-- The population of a target subspace is bounded by the mass of the
largest L sectors. Here q g is the mean acceptance of sector g. -/
theorem top_mass {G : Type*} [Fintype G] (p q : G → ℝ) (top : Finset G)
    (t : ℝ) (ht : 0 ≤ t)
    (large : ∀ g ∈ top, t ≤ p g) (small : ∀ g ∉ top, p g ≤ t)
    (zero : ∀ g, 0 ≤ q g) (one : ∀ g, q g ≤ 1)
    (capacity : ∑ g, q g ≤ (top.card : ℝ)) :
    ∑ g, p g * q g ≤ ∑ g ∈ top, p g := by
  classical
  have step : ∀ g, (p g - t) * q g ≤ if g ∈ top then p g - t else 0 := by
    intro g
    split
    · next h => exact mul_le_of_le_one_right (sub_nonneg.mpr (large g h)) (one g)
    · next h => exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (small g h)) (zero g)
  have hs := sum_le_sum (s := univ) (fun g _ => step g)
  rw [← sum_filter, show univ.filter (fun x => x ∈ top) = top by ext; simp] at hs
  simp only [sub_mul, sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul] at hs
  nlinarith [mul_le_mul_of_nonneg_left capacity ht]

/-- Independent fully mixed spectators multiply both ranks equally. -/
theorem rank_budget (L n : ℕ) (d : ℝ) (hd : 0 < d) (q : Fin n → ℝ)
    (h : ∑ g, d * q g ≤ d * L) : ∑ g, q g ≤ (L : ℝ) := by
  rw [← mul_sum] at h
  exact le_of_mul_le_mul_left h hd

/-- A reversible assignment of grades to outputs has at most one
winning input for each final value of the auxiliary register. -/
theorem reversible {G R : Type*} [Fintype G] [Fintype R] [DecidableEq G]
    (U : Equiv.Perm (G × R)) (blank : R) (target : G) :
    (univ.filter (fun g => (U (g,blank)).1 = target)).card ≤ Fintype.card R := by
  apply card_le_card_of_injOn (fun g => (U (g,blank)).2) (t := univ)
  · intro x _
    exact mem_univ _
  · intro x hx y hy he
    have e : U (x,blank) = U (y,blank) :=
      Prod.ext (((mem_filter.mp hx).2).trans (mem_filter.mp hy).2.symm) he
    exact congrArg Prod.fst (U.injective e)

#print axioms top_mass
#print axioms rank_budget
#print axioms reversible
end PhaseCapacity
