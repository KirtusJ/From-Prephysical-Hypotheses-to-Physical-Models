import Mathlib.Algebra.BigOperators.Ring
import Mathlib.Algebra.GeomSum
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fin.VecNotation
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Statement 1 (Z5, FORM F10): the sign-sum bound. `pairSum f` is Σ_{i<j} f i j over `Fin n`. -/

open Finset

namespace SdLean

/-- Σ_{i<j} f i j. -/
def pairSum {R : Type*} [AddCommMonoid R] {n : ℕ} (f : Fin n → Fin n → R) : R :=
  ∑ p ∈ univ.filter (fun p : Fin n × Fin n => p.1 < p.2), f p.1 p.2

/-- Splitting a symmetric double sum into its diagonal and twice its upper triangle. -/
theorem sum_sum_eq_diag_add_two_pairSum {R : Type*} [CommRing R] {n : ℕ}
    (f : Fin n → Fin n → R) (hf : ∀ i j, f i j = f j i) :
    ∑ i, ∑ j, f i j = ∑ i, f i i + 2 * pairSum f := by
  have hU : pairSum f = ∑ i, ∑ j, if i < j then f i j else 0 := by
    rw [pairSum, sum_filter, Fintype.sum_prod_type]
  have hL : pairSum f = ∑ i, ∑ j, if j < i then f i j else 0 := by
    rw [hU, sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [hf j i]
  have hD : ∑ i, f i i = ∑ i, ∑ j, if i = j then f i j else 0 := by simp
  rw [two_mul]
  nth_rewrite 1 [hU]
  rw [hL, hD, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  rcases lt_trichotomy i j with h | h | h
  · simp [h, h.ne, h.not_lt]
  · simp [h]
  · simp [h, h.ne', h.not_lt]

/-- The control question of the brief: s = (1, −1, 1) gives −1. -/
theorem control : pairSum (fun i j : Fin 3 => (![1, -1, 1] : Fin 3 → ℤ) i * (![1, -1, 1] : Fin 3 → ℤ) j) = -1 := by
  decide

/-- 2·Σ_{i<j} sᵢsⱼ = (Σᵢ sᵢ)² − n for signs. -/
theorem two_mul_pairSum_sign {n : ℕ} (s : Fin n → ℤ) (hs : ∀ i, s i = 1 ∨ s i = -1) :
    2 * pairSum (fun i j => s i * s j) = (∑ i, s i) ^ 2 - n := by
  have h := sum_sum_eq_diag_add_two_pairSum (fun i j => s i * s j) (fun i j => mul_comm _ _)
  have hd : ∑ i, s i * s i = (n : ℤ) := by
    have : ∀ i, s i * s i = 1 := fun i => by rcases hs i with h | h <;> simp [h]
    simp [this]
  have hq : ∑ i, ∑ j, s i * s j = (∑ i, s i) ^ 2 := by rw [sq, sum_mul_sum]
  simp only [hd, hq] at h
  linarith

/-- For odd n the sum of n signs is odd, so its square is at least 1. -/
theorem one_le_sq_sum_sign {n : ℕ} (hn : Odd n) (s : Fin n → ℤ)
    (hs : ∀ i, s i = 1 ∨ s i = -1) : 1 ≤ (∑ i, s i) ^ 2 := by
  have hodd : ¬ Even (∑ i, s i) := by
    have e : ∑ i, s i = ∑ i, (s i - 1) + n := by simp [sum_sub_distrib]
    have h2 : Even (∑ i, (s i - 1)) := by
      refine even_iff_two_dvd.2 (dvd_sum fun i _ => ?_)
      rcases hs i with h | h <;> rw [h] <;> decide
    rw [e, Int.even_add]
    intro h
    exact (Int.not_even_iff_odd.2 ((Int.odd_coe_nat n).2 hn)) (h.1 h2)
  have hne : ∑ i, s i ≠ 0 := fun h => hodd (by rw [h]; exact even_zero)
  have : 0 < (∑ i, s i) ^ 2 := by positivity
  linarith

/-- Odd n: Σ_{i<j} sᵢsⱼ ≥ −(n−1)/2. -/
theorem pairSum_sign_ge_odd {n : ℕ} (hn : Odd n) (s : Fin n → ℤ)
    (hs : ∀ i, s i = 1 ∨ s i = -1) :
    -((n : ℝ) - 1) / 2 ≤ ((pairSum (fun i j => s i * s j) : ℤ) : ℝ) := by
  have h1 := two_mul_pairSum_sign s hs
  have h2 := one_le_sq_sum_sign hn s hs
  have h3 : (1 : ℤ) - n ≤ 2 * pairSum (fun i j => s i * s j) := by linarith
  have h4 : (1 : ℝ) - n ≤ 2 * ((pairSum (fun i j => s i * s j) : ℤ) : ℝ) := by exact_mod_cast h3
  linarith

/-- Every n (used for even n): Σ_{i<j} sᵢsⱼ ≥ −n/2. -/
theorem pairSum_sign_ge {n : ℕ} (s : Fin n → ℤ) (hs : ∀ i, s i = 1 ∨ s i = -1) :
    -(n : ℝ) / 2 ≤ ((pairSum (fun i j => s i * s j) : ℤ) : ℝ) := by
  have h1 := two_mul_pairSum_sign s hs
  have h2 := sq_nonneg (∑ i, s i)
  have h3 : -(n : ℤ) ≤ 2 * pairSum (fun i j => s i * s j) := by linarith
  have h4 : -(n : ℝ) ≤ 2 * ((pairSum (fun i j => s i * s j) : ℤ) : ℝ) := by exact_mod_cast h3
  linarith

/-- The alternating signs 1, −1, 1, … -/
def alt (n : ℕ) (i : Fin n) : ℤ := (-1) ^ (i : ℕ)

theorem alt_sign (n : ℕ) (i : Fin n) : alt n i = 1 ∨ alt n i = -1 := neg_one_pow_eq_or ℤ _

theorem sum_alt (n : ℕ) : ∑ i, alt n i = if Even n then 0 else 1 := by
  rw [← neg_one_geom_sum, ← Fin.sum_univ_eq_sum_range]; rfl

/-- The odd bound is attained, for every odd n. -/
theorem attained_odd {n : ℕ} (hn : Odd n) :
    ((pairSum (fun i j => alt n i * alt n j) : ℤ) : ℝ) = -((n : ℝ) - 1) / 2 := by
  have h1 := two_mul_pairSum_sign (alt n) (alt_sign n)
  rw [sum_alt, if_neg (Nat.not_even_iff_odd.2 hn)] at h1
  have h4 : 2 * ((pairSum (fun i j => alt n i * alt n j) : ℤ) : ℝ) = 1 ^ 2 - n := by
    exact_mod_cast h1
  linarith

/-- The even bound is attained, for every even n. -/
theorem attained_even {n : ℕ} (hn : Even n) :
    ((pairSum (fun i j => alt n i * alt n j) : ℤ) : ℝ) = -(n : ℝ) / 2 := by
  have h1 := two_mul_pairSum_sign (alt n) (alt_sign n)
  rw [sum_alt, if_pos hn] at h1
  have h4 : 2 * ((pairSum (fun i j => alt n i * alt n j) : ℤ) : ℝ) = 0 ^ 2 - n := by
    exact_mod_cast h1
  linarith

/-- E[sᵢsⱼ] under a finite probability weight `p`. -/
def corr {Ω : Type*} [Fintype Ω] {n : ℕ} (p : Ω → ℝ) (s : Ω → Fin n → ℤ) (i j : Fin n) : ℝ :=
  ∑ ω, p ω * ((s ω i * s ω j : ℤ) : ℝ)

theorem pairSum_corr {Ω : Type*} [Fintype Ω] {n : ℕ} (p : Ω → ℝ) (s : Ω → Fin n → ℤ) :
    pairSum (corr p s) = ∑ ω, p ω * ((pairSum (fun i j => s ω i * s ω j) : ℤ) : ℝ) := by
  simp only [pairSum, corr, Int.cast_sum, mul_sum]
  exact sum_comm

theorem average_ge {Ω : Type*} [Fintype Ω] (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (h1 : ∑ ω, p ω = 1)
    (g : Ω → ℝ) (b : ℝ) (hb : ∀ ω, b ≤ g ω) : b ≤ ∑ ω, p ω * g ω := by
  calc b = ∑ ω, p ω * b := by rw [← sum_mul, h1, one_mul]
    _ ≤ _ := sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left (hb ω) (hp ω)

/-- Odd n, averages: Σ_{i<j} E[sᵢsⱼ] ≥ −(n−1)/2. -/
theorem pairSum_corr_ge_odd {Ω : Type*} [Fintype Ω] {n : ℕ} (hn : Odd n) (p : Ω → ℝ)
    (hp : ∀ ω, 0 ≤ p ω) (h1 : ∑ ω, p ω = 1) (s : Ω → Fin n → ℤ)
    (hs : ∀ ω i, s ω i = 1 ∨ s ω i = -1) : -((n : ℝ) - 1) / 2 ≤ pairSum (corr p s) := by
  rw [pairSum_corr]
  exact average_ge p hp h1 _ _ fun ω => pairSum_sign_ge_odd hn (s ω) (hs ω)

/-- Every n, averages: Σ_{i<j} E[sᵢsⱼ] ≥ −n/2. -/
theorem pairSum_corr_ge {Ω : Type*} [Fintype Ω] {n : ℕ} (p : Ω → ℝ)
    (hp : ∀ ω, 0 ≤ p ω) (h1 : ∑ ω, p ω = 1) (s : Ω → Fin n → ℤ)
    (hs : ∀ ω i, s ω i = 1 ∨ s ω i = -1) : -(n : ℝ) / 2 ≤ pairSum (corr p s) := by
  rw [pairSum_corr]
  exact average_ge p hp h1 _ _ fun ω => pairSum_sign_ge (s ω) (hs ω)

end SdLean

#print axioms SdLean.control
#print axioms SdLean.two_mul_pairSum_sign
#print axioms SdLean.pairSum_sign_ge_odd
#print axioms SdLean.pairSum_sign_ge
#print axioms SdLean.attained_odd
#print axioms SdLean.attained_even
#print axioms SdLean.pairSum_corr_ge_odd
#print axioms SdLean.pairSum_corr_ge
