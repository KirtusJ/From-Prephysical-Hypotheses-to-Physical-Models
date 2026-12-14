import GaussMove
import Mathlib.Analysis.MeanInequalities

namespace PrefixCost
open Finset
variable {ι : Type*} (s : Finset ι)

theorem interpolation (x y : ι → ℝ) (hx : ∀ i ∈ s, 0 ≤ x i)
    (hy : ∀ i ∈ s, 0 ≤ y i) {r : ℝ} (h : 0 < r) (k : r < 1) :
    ∑ i ∈ s, (x i)^r * (y i)^(1-r) ≤ (∑ i ∈ s, x i)^r * (∑ i ∈ s, y i)^(1-r) := by
  have hk : 0 < 1-r := by linarith
  have con : Real.HolderConjugate r⁻¹ (1-r)⁻¹ := by
    rw [Real.holderConjugate_iff, inv_inv, inv_inv]
    exact ⟨by rw [← one_div]; exact (one_lt_div h).mpr k, by ring⟩
  have a := Real.inner_le_Lp_mul_Lq_of_nonneg s
    (f:= fun i => (x i)^r) (g:= fun i => (y i)^(1-r)) con
    (fun i hi => Real.rpow_nonneg (hx i hi) _)
    (fun i hi => Real.rpow_nonneg (hy i hi) _)
  have u : ∑ i ∈ s, ((x i)^r)^r⁻¹ = ∑ i ∈ s, x i := by
    apply sum_congr rfl
    intro i hi
    rw [← Real.rpow_mul (hx i hi), mul_inv_cancel₀ h.ne', Real.rpow_one]
  have v : ∑ i ∈ s, ((y i)^(1-r))^(1-r)⁻¹ = ∑ i ∈ s, y i := by
    apply sum_congr rfl
    intro i hi
    rw [← Real.rpow_mul (hy i hi), mul_inv_cancel₀ hk.ne', Real.rpow_one]
  simpa only [u, v, one_div, inv_inv] using a

theorem kraft (c : ι → ℝ) (pos : ∀ i ∈ s, 0 < c i) (mass : ∑ i ∈ s, c i ≤ 1)
    {b : ℝ} (lo : 0 ≤ b) (up : b ≤ 1) : ∑ i ∈ s, c i^b ≤ (s.card:ℝ)^(1-b) := by
  rcases lo.eq_or_lt with e|e
  · subst b
    simp
  rcases up.eq_or_lt with h|h
  · subst b
    simpa using mass
  have z := interpolation s c (fun i => 1) (fun i hi => (pos i hi).le)
    (fun _ _ => zero_le_one) e h
  simp only [Real.one_rpow, mul_one, sum_const, nsmul_eq_mul] at z
  have req := Real.rpow_le_rpow (sum_nonneg (fun i hi => (pos i hi).le)) mass lo
  rw [Real.one_rpow] at req
  refine z.trans ?_
  simpa using mul_le_mul_of_nonneg_right req
    (Real.rpow_nonneg (Nat.cast_nonneg (α:=ℝ) s.card) (1-b))

/-- c is the Kraft mass 2^(-length) and a is the probability of a word
under a source distribution at one seed. b=(m-1)t, g=(m-1)/m. -/
theorem frontier (a c : ι → ℝ) (ha : ∀ i ∈ s, 0 ≤ a i)
    (hc : ∀ i ∈ s, 0 < c i) (mass : ∑ i ∈ s, c i ≤ 1)
    {b g t : ℝ} (lo : 0 ≤ b) (up : b ≤ 1) (hg : 0 < g) (lg : g < 1)
    (bal : t*g=b*(1-g)) :
    ∑ i ∈ s, (a i)^g ≤
      (∑ i ∈ s, a i * c i^(-t))^g * ((s.card:ℝ)^(1-b))^(1-g) := by
  let x : ι → ℝ := fun i => a i * c i^(-t)
  let y : ι → ℝ := fun i => c i^b
  have hx : ∀ i ∈ s, 0 ≤ x i := fun i hi =>
    mul_nonneg (ha i hi) (Real.rpow_nonneg (hc i hi).le _)
  have hy : ∀ i ∈ s, 0 ≤ y i := fun i hi => Real.rpow_nonneg (hc i hi).le _
  have eq : ∑ i ∈ s, (a i)^g = ∑ i ∈ s, (x i)^g * (y i)^(1-g) := by
    apply sum_congr rfl
    intro i hi
    dsimp [x,y]
    rw [Real.mul_rpow (ha i hi) (Real.rpow_nonneg (hc i hi).le _),
        ← Real.rpow_mul (hc i hi).le, ← Real.rpow_mul (hc i hi).le,
        mul_assoc, ← Real.rpow_add (hc i hi), show -t*g+b*(1-g)=0 by linarith,
        Real.rpow_zero, mul_one]
  rw [eq]
  refine (interpolation s x y hx hy hg lg).trans ?_
  exact mul_le_mul_of_nonneg_left
    (Real.rpow_le_rpow (sum_nonneg hy) (kraft s c hc mass lo up) (by linarith : 0 ≤ 1-g))
    (Real.rpow_nonneg (sum_nonneg hx) g)

#print axioms interpolation
#print axioms kraft
#print axioms frontier
end PrefixCost
