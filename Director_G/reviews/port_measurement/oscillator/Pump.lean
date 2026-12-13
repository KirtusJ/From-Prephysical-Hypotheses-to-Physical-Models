import Mathlib

/-!
A loss of one pump quantum adds two signal quanta.
Given the interval principal-submatrix bounds from pump_bound.py, the
convex-mixture and population-leakage consequences are exact.
-/
namespace ResonantPump
open Finset

theorem resonant (n m : ℕ) :
    (n+2)+2*m = n+2*(m+1) ∧ (n+2)%2 = n%2 := by omega

theorem finiteSupport (n m u v : ℕ) (hn : n ≤ 67) (hm : m ≤ 4)
    (h : u + 2*v = n + 2*m) : u ≤ 75 ∧ v ≤ 37 ∧ u%2 = n%2 := by omega

/-- An arbitrary ensemble of pure states on this input ladder.
    Mark components occupying all five levels with the indicator g. -/
theorem ensemble {ι : Type} (s : Finset ι) (p f g : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hm : ∑ i ∈ s, p i = 1)
    (rows : ∀ i ∈ s, f i ≤ 1.981 + 0.02243 * g i) :
    ∑ i ∈ s, p i * f i ≤ 1.981 + 0.02243 * ∑ i ∈ s, p i * g i := by
  calc
    _ ≤ ∑ i ∈ s, p i * (1.981 + 0.02243 * g i) :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (rows i hi) (hp i hi)
    _ = _ := by
      simp only [mul_add, sum_add_distrib, ← sum_mul, hm, one_mul]
      rw [mul_sum]
      congr 1
      exact sum_congr rfl fun i _ => by ring

theorem necessary (S w : ℝ) (h : S ≤ 1.981 + 0.02243*w) (lo : 2.00321 < S) :
    0.99 < w := by linarith

/-- Conservative tail check. Input trace distance is at most twice
    sqrt(outside mass) in the unhalved convention. -/
theorem supportError (S T p : ℝ) (h : T ≤ 1.981)
    (error : |S-T| ≤ 8*Real.sqrt p) (small : p ≤ 0.000004) : S ≤ 1.997 := by
  have k : Real.sqrt p ≤ 0.002 := by
    rw [Real.sqrt_le_iff]
    constructor <;> linarith
  linarith [le_abs_self (S-T)]

/-- At fixed populations, dephasing at the level of the entire pump
    is a mixture between the supplied pure and fully dephased states. -/
theorem erased (s d p : ℝ) (hs : s ≤ 2.00324) (hd : d ≤ 1.439)
    (lo : 0.006 ≤ p) (hi : p ≤ 1) : (1-p)*s + p*d < 2 := by
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ 1-p by linarith),
    mul_le_mul_of_nonneg_left hd (show 0 ≤ p by linarith)]

#print axioms resonant
#print axioms finiteSupport
#print axioms ensemble
#print axioms necessary
#print axioms supportError
#print axioms erased
end ResonantPump
