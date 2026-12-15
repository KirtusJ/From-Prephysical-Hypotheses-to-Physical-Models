import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite-dimensional parts of the imperfect-clock results.
For an exponential polynomial sum of coefficients times λ^p, its
l-th Euler derivative at 1 is the sum with weights p^l. -/
namespace VisitClock
open Finset Matrix
variable {n : ℕ}

theorem noFlat {p : Fin n → ℝ} (hp : Function.Injective p) (hn : ∀ i, p i ≠ 0)
    (v : Fin n → ℝ)
    (h : ∀ i : Fin n, ∑ j, v j * p j ^ (i.val+1) = 0) :
    v = 0 := by
  have hz : (fun j => v j * p j) = 0 := by
    refine eq_zero_of_forall_pow_sum_mul_pow_eq_zero hp fun i => ?_
    simpa only [pow_succ', mul_assoc] using h i
  funext i
  exact (mul_eq_zero.mp (show v i * p i = 0 from congrFun hz i)).resolve_right (hn i)

theorem hasSlope {p : Fin n → ℝ} (hp : Function.Injective p) (hn : ∀ i, p i ≠ 0)
    (v : Fin n → ℝ) (hne : ∑ j, v j ≠ 0) :
    ∃ i : Fin n, ∑ j, v j * p j ^ (i.val+1) ≠ 0 := by
  by_contra! h
  exact hne (by simp [noFlat hp hn v h])

noncomputable def moment (x : Fin n → ℝ) : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ) where
  toFun v i := ∑ j, v j * x j ^ i.val
  map_add' a b := by ext; simp [add_mul, sum_add_distrib]
  map_smul' c v := by ext; simp [mul_assoc, mul_sum]

theorem moments {x : Fin n → ℝ} (hx : Function.Injective x) (b : Fin n → ℝ) :
    ∃! v : Fin n → ℝ, ∀ i : Fin n, ∑ j, v j * x j ^ i.val = b i := by
  have h0 : ∀ v, moment x v = 0 → v = 0 := fun _ h =>
    eq_zero_of_forall_pow_sum_mul_pow_eq_zero hx (fun i => congrFun h i)
  have hi : Function.Injective (moment x) := by
    intro a c h
    exact sub_eq_zero.mp (h0 _ (by rw [map_sub, h, sub_self]))
  obtain ⟨v,hv⟩ := (LinearMap.injective_iff_surjective.mp hi) b
  exact ⟨v, fun i => congrFun hv i, fun u hu => hi ((funext hu).trans hv.symm)⟩

-- The three odd powers give the unique second-order-flat target.
theorem flat3 (a b c q : ℝ) (hv : a+b+c=q)
    (h₁ : 3*a+5*b+7*c=0) (h₂ : 3^2*a+5^2*b+7^2*c=0) :
    8*a=35*q ∧ 8*b= -42*q ∧ 8*c=15*q ∧ 3^3*a+5^3*b+7^3*c=105*q := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

-- A cell average in the relaxed box is realized on an actual
-- partition into at most three visits, discarding any zero widths.
theorem duty {x y : ℝ} (hx : -1 ≤ x) (hy : y ≤ 1) (h : x ≤ y) :
    let a := (1+x)/2
    let b := (y-x)/2
    let c := (1-y)/2
    0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ a+b+c=1 ∧ a-b-c=x ∧ a+b-c=y := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

#print axioms noFlat
#print axioms hasSlope
#print axioms moments
#print axioms flat3
#print axioms duty
end VisitClock
