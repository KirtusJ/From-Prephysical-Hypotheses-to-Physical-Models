import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- An approximate finite Fourier matrix needs at least as many atoms
   as rows when the true matrix has a sufficient quadratic gap.
   The analytic estimate of that gap is separate. -/
namespace PhaseGrid
open Finset
open scoped ComplexConjugate
variable {n m : ℕ}

noncomputable def test (G : Fin n → Fin n → ℂ) (u : Fin n → ℂ) :=
  ∑ i, ∑ j, conj (u i) * G i j * u j

noncomputable def feature (f : Fin m → Fin n → ℂ) : (Fin n → ℂ) →ₗ[ℂ] (Fin m → ℂ) where
  toFun u k := ∑ j, f k j * u j
  map_add' u v := by funext k; simp [mul_add,sum_add_distrib]
  map_smul' c u := by
    funext k
    simp [mul_sum,mul_left_comm]

noncomputable def sample (f : Fin m → Fin n → ℂ) (w : Fin m → ℂ) (i j : Fin n) :=
  ∑ k, (w k * conj (f k i)) * f k j

theorem vanishing (f : Fin m → Fin n → ℂ) (w : Fin m → ℂ)
    (u : Fin n → ℂ) (hu : feature f u = 0) :
    test (sample f w) u = 0 := by
  unfold test sample
  refine sum_eq_zero fun i _ => ?_
  simp only [mul_sum,sum_mul]
  rw [sum_comm]
  refine sum_eq_zero fun k _ => ?_
  have z : (∑ j, f k j * u j) = 0 := congrFun hu k
  calc
    _ = (conj (u i)*(w k*conj (f k i))) * (∑ j, f k j * u j) := by
        rw [mul_sum]
        exact sum_congr rfl fun j _ => by ring
    _ = 0 := by rw [z,mul_zero]

theorem perturb {G T : Fin n → Fin n → ℂ} (u : Fin n → ℂ)
    {e : ℝ} (he : 0 ≤ e) (err : ∀ i j, ‖G i j - T i j‖ ≤ e) :
    ‖test G u - test T u‖ ≤ n * e * ∑ i, ‖u i‖^2 := by
  unfold test
  simp only [← sum_sub_distrib,← sub_mul,← mul_sub]
  calc
    _ ≤ ∑ i, ∑ j, ‖conj (u i) * (G i j - T i j) * u j‖ :=
        (norm_sum_le _ _).trans (sum_le_sum fun i _ => norm_sum_le _ _)
    _ ≤ ∑ i, ∑ j, ((e/2)*‖u i‖^2+(e/2)*‖u j‖^2) := by
        refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
        rw [norm_mul,norm_mul,Complex.norm_conj]
        apply le_trans (mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left (err i j) (norm_nonneg _)) (norm_nonneg _))
        linarith [mul_nonneg he (sq_nonneg (‖u i‖-‖u j‖))]
    _ = _ := by
        simp only [sum_add_distrib, sum_const, card_univ, Fintype.card_fin,
          nsmul_eq_mul,← mul_sum]
        ring

theorem count {G : Fin n → Fin n → ℂ} (f : Fin m → Fin n → ℂ) (w : Fin m → ℂ)
    {e b : ℝ} (he : 0 ≤ e) (small : n*e < b)
    (err : ∀ i j, ‖G i j - sample f w i j‖ ≤ e)
    (gap : ∀ u, b * ∑ i, ‖u i‖^2 ≤ ‖test G u‖) :
    n ≤ m := by
  have inj : Function.Injective (feature f) := by
    apply LinearMap.ker_eq_bot.mp
    refine LinearMap.ker_eq_bot'.mpr fun u hu => ?_
    have p := perturb u he err
    rw [vanishing f w u hu,sub_zero] at p
    by_contra h
    obtain ⟨i,hi⟩ := Function.ne_iff.mp h
    have hi' : u i ≠ 0 := hi
    have pos : 0 < ∑ j, ‖u j‖^2 := sum_pos' (fun _ _ => sq_nonneg _)
      ⟨i,mem_univ _,pow_pos (norm_pos_iff.mpr hi') 2⟩
    exact (not_lt_of_ge (le_trans (gap u) p)) (mul_lt_mul_of_pos_right small pos)
  simpa only [Module.finrank_pi,Fintype.card_fin] using
    (LinearMap.finrank_le_finrank_of_injective inj)

#print axioms vanishing
#print axioms perturb
#print axioms count
end PhaseGrid
