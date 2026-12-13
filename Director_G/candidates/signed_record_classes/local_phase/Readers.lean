import Mathlib

/-! Three independent orientations. Each leaf receives independent sign flips of
    probability 1/20 per coordinate. The conditional success law is a separate
    analytic reduction. Here we check the heterogeneous-reader inequality and
    the integer crossover for all reader counts, not just a finite sweep. -/
namespace Readers
open Finset

theorem oneOutcome {k : ℕ} (hk : 0 < k) (f : Fin k → ℝ) (hf : ∀ i, 0 ≤ f i) :
    (∏ i, f i) ≤ (∑ i, f i ^ k) / k := by
  have h := Real.geom_mean_le_arith_mean (univ : Finset (Fin k))
      (fun _ => 1) (fun i => f i ^ k)
      (by intros; norm_num) (by simpa using (show 0 < (k : ℝ) by positivity))
      (fun i _ => pow_nonneg (hf i) k)
  simp only [Real.rpow_one, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one, one_mul, prod_pow] at h
  rwa [Real.pow_rpow_inv_natCast (prod_nonneg (fun i _ => hf i)) hk.ne'] at h

theorem consensus {k : ℕ} (hk : 0 < k) (f : Fin k → ℝ) (hf : ∀ i, f i ∈ Set.Icc (0:ℝ) 1) :
    (∏ i, f i) + (∏ i, (1-f i)) ≤
    (∑ i, (f i ^ k + (1-f i) ^ k)) / k := by
  rw [sum_add_distrib, add_div]
  exact add_le_add (oneOutcome hk f (fun i => (hf i).1))
    (oneOutcome hk (fun i => 1-f i) (fun i => sub_nonneg.mpr (hf i).2))

-- Common denominator 4 * 4000^k.
def copy (k : ℕ) := 4*(3800^k+200^k)
def vote (k : ℕ) := 3971^k+29^k+3*(3629^k+371^k)

theorem before (k : ℕ) (h : 2 ≤ k) (j : k ≤ 25) : vote k < copy k := by
  interval_cases k <;> decide

theorem dominant (k : ℕ) (hk : 32 ≤ k) : copy k < 3971^k := by
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ k _ ih =>
    unfold copy at ih ⊢
    simp only [pow_succ]
    omega

theorem after (k : ℕ) (h : 26 ≤ k) : copy k < vote k := by
  by_cases hj : k ≤ 31
  · interval_cases k <;> decide
  have hh := dominant k (by omega)
  unfold vote
  exact hh.trans_le ((Nat.le_add_right _ _).trans (Nat.le_add_right _ _))

-- A two-moment upper certificate for the adverse exchangeable model.
theorem count_bound (j : ℕ) (hj : j ≤ 26) :
    (if j=0 ∨ j=26 then (6:ℤ) else 0) ≤ ((j:ℤ)-2)*((j:ℤ)-3) := by
  interval_cases j <;> decide

theorem moment_cap {ι : Type*} [Fintype ι] (p j : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (h : ∑ i, p i = 1)
    (m : ∑ i, p i*j i = 13/10)
    (v : ∑ i, p i*(j i*(j i-1)) = 13/8)
    (a : ι → ℝ) (b : ∀ i, 6*a i ≤ (j i-2)*(j i-3)) :
    ∑ i, p i*a i ≤ 97/240 := by
  have h' : ∀ i, 6*(p i*a i) ≤ p i*(j i*(j i-1))-4*(p i*j i)+6*p i := by
    intro i
    linarith only [mul_le_mul_of_nonneg_left (b i) (hp i)]
  have ht := sum_le_sum (s := univ) (fun i _ => h' i)
  rw [← mul_sum,sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,m,v,h] at ht
  linarith

#print axioms consensus
#print axioms before
#print axioms after
#print axioms count_bound
#print axioms moment_cap
end Readers
