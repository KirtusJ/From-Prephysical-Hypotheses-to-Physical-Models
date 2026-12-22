import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.FieldSimp

/-! Statement 2 (Z5, FORM F6; finding Z6-11): the balanced-contrast bound. -/

open Finset
open scoped ComplexConjugate

namespace SdLean

/-- Σ_{i<j} f i j. (Same definition as in SignSum.lean.) -/
def pairSum {R : Type*} [AddCommMonoid R] {n : ℕ} (f : Fin n → Fin n → R) : R :=
  ∑ p ∈ univ.filter (fun p : Fin n × Fin n => p.1 < p.2), f p.1 p.2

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

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

local notation "⟪" x ", " y "⟫" => @inner ℂ E _ x y

theorem re_inner_smul_smul (a b : ℝ) (x y : E) :
    (⟪(a : ℂ) • x, (b : ℂ) • y⟫).re = a * b * (⟪x, y⟫).re := by
  rw [inner_smul_left, inner_smul_right, Complex.conj_ofReal, ← mul_assoc, ← Complex.ofReal_mul,
    Complex.re_ofReal_mul]

/-- The Cauchy kernel 1/(pᵢ+pⱼ), paired with vectors, is positive. Proof by elimination of one
index at a time: 1/(pᵢ+pⱼ) = 2p_k/((pᵢ+p_k)(pⱼ+p_k)) + (pᵢ−p_k)(pⱼ−p_k)/((pᵢ+p_k)(pⱼ+p_k)(pᵢ+pⱼ)). -/
theorem cauchy_nonneg {ι : Type*} [DecidableEq ι] (p : ι → ℝ) (hp : ∀ i, 0 < p i)
    (S : Finset ι) : ∀ w : ι → E, 0 ≤ ∑ i ∈ S, ∑ j ∈ S, (⟪w i, w j⟫).re / (p i + p j) := by
  induction S using Finset.induction_on with
  | empty => intro w; simp
  | @insert k S hk ih =>
    intro w
    let u : ι → E := fun i => (((p i + p k)⁻¹ : ℝ) : ℂ) • w i
    let w' : ι → E := fun i => (((p i - p k) * (p i + p k)⁻¹ : ℝ) : ℂ) • w i
    have hw'k : w' k = 0 := by simp [w']
    have key : ∀ i j, (⟪w i, w j⟫).re / (p i + p j)
        = 2 * p k * (⟪u i, u j⟫).re + (⟪w' i, w' j⟫).re / (p i + p j) := by
      intro i j
      have h1 := (add_pos (hp i) (hp k)).ne'
      have h2 := (add_pos (hp j) (hp k)).ne'
      have h3 := (add_pos (hp i) (hp j)).ne'
      simp only [u, w', re_inner_smul_smul]
      field_simp
      ring
    have hu : ∑ i ∈ insert k S, ∑ j ∈ insert k S, (⟪u i, u j⟫).re
        = ‖∑ i ∈ insert k S, u i‖ ^ 2 := by
      rw [← inner_self_eq_norm_sq (𝕜 := ℂ), sum_inner]
      simp only [inner_sum, map_sum, RCLike.re_eq_complex_re]
    have hw' : ∑ i ∈ insert k S, ∑ j ∈ insert k S, (⟪w' i, w' j⟫).re / (p i + p j)
        = ∑ i ∈ S, ∑ j ∈ S, (⟪w' i, w' j⟫).re / (p i + p j) := by
      rw [sum_insert hk]
      simp only [sum_insert hk, hw'k, inner_zero_left, inner_zero_right, Complex.zero_re,
        zero_div, sum_const_zero, zero_add]
    simp only [key, sum_add_distrib, ← mul_sum]
    rw [hu, hw']
    have := ih w'
    have := hp k
    positivity

/-- K(v,w) = 2 Re⟨v,w⟩ / (|v|² + |w|²). -/
noncomputable def contrast (v w : E) : ℝ := 2 * (⟪v, w⟫).re / (‖v‖ ^ 2 + ‖w‖ ^ 2)

/-- **Statement 2 in any complex inner-product space** (the generality of Z6-11). -/
theorem pairSum_contrast_ge {n : ℕ} (v : Fin n → E) (hv : ∀ i, v i ≠ 0) :
    -(n : ℝ) / 2 ≤ pairSum fun i j => contrast (v i) (v j) := by
  have hp : ∀ i, 0 < ‖v i‖ ^ 2 := fun i => pow_pos (norm_pos_iff.2 (hv i)) 2
  have h0 := cauchy_nonneg (fun i => ‖v i‖ ^ 2) hp univ v
  have hs := sum_sum_eq_diag_add_two_pairSum (fun i j => contrast (v i) (v j)) (fun i j => by
    have e : (⟪v i, v j⟫).re = (⟪v j, v i⟫).re := by rw [← inner_conj_symm, Complex.conj_re]
    simp only [contrast, e, add_comm (‖v i‖ ^ 2)])
  have hd : ∀ i, contrast (v i) (v i) = 1 := fun i => by
    have h : (⟪v i, v i⟫).re = ‖v i‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) (v i)
    have := (hp i).ne'
    unfold contrast; rw [h]; field_simp; ring
  have h2 : ∑ i, ∑ j, contrast (v i) (v j)
      = 2 * ∑ i, ∑ j, (⟪v i, v j⟫).re / (‖v i‖ ^ 2 + ‖v j‖ ^ 2) := by
    simp only [mul_sum, contrast, mul_div_assoc]
  simp only [hd, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at hs
  linarith

theorem sq_norm_eq_normSq (z : ℂ) : ‖z‖ ^ 2 = Complex.normSq z := by
  rw [Complex.normSq_eq_abs, Complex.norm_eq_abs]

/-- **Statement 2 for ℂ**, written with conjugates and `normSq`. -/
theorem pairSum_contrast_ge_complex {n : ℕ} (v : Fin n → ℂ) (hv : ∀ i, v i ≠ 0) :
    -(n : ℝ) / 2 ≤ pairSum fun i j =>
      2 * (conj (v i) * v j).re / (Complex.normSq (v i) + Complex.normSq (v j)) := by
  have h := pairSum_contrast_ge v hv
  simpa only [contrast, Complex.inner, sq_norm_eq_normSq] using h

/-- **Statement 2 for ℂᵈ**, written in coordinates. -/
theorem pairSum_contrast_ge_coord {n d : ℕ} (v : Fin n → Fin d → ℂ) (hv : ∀ i, v i ≠ 0) :
    -(n : ℝ) / 2 ≤ pairSum fun i j =>
      2 * (∑ k, conj (v i k) * v j k).re
        / (∑ k, Complex.normSq (v i k) + ∑ k, Complex.normSq (v j k)) := by
  have h := pairSum_contrast_ge (E := EuclideanSpace ℂ (Fin d)) v hv
  have hn : ∀ x : EuclideanSpace ℂ (Fin d), ‖x‖ ^ 2 = ∑ k, Complex.normSq (x k) := fun x => by
    rw [EuclideanSpace.norm_eq, Real.sq_sqrt (sum_nonneg fun _ _ => sq_nonneg _)]
    exact sum_congr rfl fun k _ => sq_norm_eq_normSq _
  have hi : ∀ x y : EuclideanSpace ℂ (Fin d), (inner x y : ℂ) = ∑ k, conj (x k) * y k :=
    fun x y => by rw [PiLp.inner_apply]; rfl
  simpa only [contrast, hn, hi] using h

end SdLean

#print axioms SdLean.pairSum_contrast_ge
#print axioms SdLean.pairSum_contrast_ge_complex
#print axioms SdLean.pairSum_contrast_ge_coord
