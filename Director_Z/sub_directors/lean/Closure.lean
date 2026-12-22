import Mathlib.Data.Complex.Abs
import Mathlib.Data.Complex.BigOperators
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.Matrix.Kronecker
import Mathlib.Tactic.FieldSimp

/-! Statement 3 (Z5, S2; SPECIFICATION section 2, statement 1): the counting lemma and the closure theorem. -/

open Finset Matrix
open scoped Kronecker ComplexConjugate

namespace SdLean

section Lemma
variable {n : Type*} [Fintype n] [DecidableEq n]

/-- Number of non-zero entries of column j. -/
noncomputable def colCount (Y : Matrix n n ℂ) (j : n) : ℕ := (univ.filter fun i => Y i j ≠ 0).card
/-- Number of non-zero entries of row i. -/
noncomputable def rowCount (Y : Matrix n n ℂ) (i : n) : ℕ := (univ.filter fun j => Y i j ≠ 0).card

theorem conj_mul_self_of_unimodular {z : ℂ} (h : z = 0 ∨ Complex.abs z = 1) :
    conj z * z = if z ≠ 0 then 1 else 0 := by
  rcases h with h | h
  · simp [h]
  · have hz : z ≠ 0 := fun h0 => by simp [h0] at h
    rw [if_pos hz, mul_comm, Complex.mul_conj, Complex.normSq_eq_abs, h]; simp

theorem colCount_of_gram (Y : Matrix n n ℂ) (D : ℂ)
    (h : ∀ i j, Y i j = 0 ∨ Complex.abs (Y i j) = 1) (hY : Yᴴ * Y = D • (1 : Matrix n n ℂ))
    (j : n) : (colCount Y j : ℂ) = D := by
  have e := congrFun (congrFun hY j) j
  simp only [mul_apply, conjTranspose_apply, smul_apply, one_apply_eq, smul_eq_mul, mul_one] at e
  rw [← e, colCount, card_filter, Nat.cast_sum]
  refine sum_congr rfl fun i _ => ?_
  have := conj_mul_self_of_unimodular (h i j)
  rw [Complex.star_def, this]; push_cast; rfl

/-- For a square matrix, Y*Y = D·I gives YY* = D·I when D ≠ 0. -/
theorem gram_comm (Y : Matrix n n ℂ) (D : ℂ) (hD : D ≠ 0)
    (hY : Yᴴ * Y = D • (1 : Matrix n n ℂ)) : Y * Yᴴ = D • (1 : Matrix n n ℂ) := by
  have h1 : (D⁻¹ • Yᴴ) * Y = 1 := by rw [smul_mul, hY, smul_smul, inv_mul_cancel₀ hD, one_smul]
  have h2 := mul_eq_one_comm.1 h1
  rw [Matrix.mul_smul] at h2
  rw [← h2, smul_smul, mul_inv_cancel₀ hD, one_smul]

/-- **Lemma of statement 3.** Entries 0 or of modulus 1 and Y*Y = D·I: every column and
every row has exactly D non-zero entries. D is any complex number; the conclusion makes it a count. -/
theorem count_of_gram (Y : Matrix n n ℂ) (D : ℂ)
    (h : ∀ i j, Y i j = 0 ∨ Complex.abs (Y i j) = 1) (hY : Yᴴ * Y = D • (1 : Matrix n n ℂ)) :
    (∀ j, (colCount Y j : ℂ) = D) ∧ (∀ i, (rowCount Y i : ℂ) = D) := by
  have hc := colCount_of_gram Y D h hY
  refine ⟨hc, fun i => ?_⟩
  by_cases hD : D = 0
  · have h0 : ∀ a b, Y a b = 0 := fun a b => by
      have := hc b
      rw [hD, Nat.cast_eq_zero, colCount, card_eq_zero, filter_eq_empty_iff] at this
      exact not_not.1 (this (mem_univ a))
    simp [rowCount, h0, hD]
  · have hr := colCount_of_gram Yᴴ D (fun a b => by
      rcases h b a with h | h
      · left; simp [h]
      · right; rw [conjTranspose_apply, Complex.star_def, Complex.abs_conj, h])
      (by rw [conjTranspose_conjTranspose]; exact gram_comm Y D hD hY) i
    rw [← hr]
    simp [rowCount, colCount]

end Lemma

/-- D1 of the SPECIFICATION: a class step of degree D with gains in μ_M. -/
structure IsClassStep {n : Type*} [Fintype n] [DecidableEq n] (M D : ℕ) (A : Matrix n n ℂ) :
    Prop where
  entry : ∀ i j, A i j = 0 ∨ A i j ^ M = 1
  col : ∀ j, colCount A j = D
  row : ∀ i, rowCount A i = D
  gram : Aᴴ * A = (D : ℂ) • (1 : Matrix n n ℂ)

theorem abs_of_pow {M : ℕ} (hM : M ≠ 0) {z : ℂ} (h : z = 0 ∨ z ^ M = 1) :
    z = 0 ∨ Complex.abs z = 1 := by
  refine h.imp id fun h => ?_
  have : Complex.abs z ^ M = 1 := by rw [← map_pow, h, _root_.map_one]
  exact (pow_eq_one_iff_of_nonneg (Complex.abs.nonneg z) hM).1 this

section Step
variable {n : Type*} [Fintype n] [DecidableEq n]

/-- D1's count clause follows from its other two. -/
theorem IsClassStep.of_gram {M D : ℕ} (hM : M ≠ 0) {A : Matrix n n ℂ}
    (he : ∀ i j, A i j = 0 ∨ A i j ^ M = 1) (hg : Aᴴ * A = (D : ℂ) • (1 : Matrix n n ℂ)) :
    IsClassStep M D A := by
  obtain ⟨hc, hr⟩ := count_of_gram A D (fun i j => abs_of_pow hM (he i j)) hg
  exact ⟨he, fun j => by exact_mod_cast hc j, fun i => by exact_mod_cast hr i, hg⟩

theorem IsClassStep.conjTranspose {M D : ℕ} (hM : M ≠ 0) {A : Matrix n n ℂ}
    (h : IsClassStep M D A) : IsClassStep M D Aᴴ := by
  refine .of_gram hM (fun i j => ?_) ?_
  · rcases h.entry j i with e | e
    · left; simp [e]
    · right; rw [conjTranspose_apply, ← star_pow, e, star_one]
  · rw [conjTranspose_conjTranspose]
    by_cases hD : (D : ℂ) = 0
    · have hD' : D = 0 := by exact_mod_cast hD
      have h0 : A = 0 := by
        ext a b
        have := h.col b
        rw [hD', colCount, card_eq_zero, filter_eq_empty_iff] at this
        exact not_not.1 (this (mem_univ a))
      simp [h0, hD]
    · exact gram_comm A D hD h.gram

theorem isClassStep_conjTranspose_iff {M D : ℕ} (hM : M ≠ 0) {A : Matrix n n ℂ} :
    IsClassStep M D Aᴴ ↔ IsClassStep M D A :=
  ⟨fun h => by simpa using h.conjTranspose hM, fun h => h.conjTranspose hM⟩

end Step

section Closure
variable {W R : Type*} [Fintype W] [DecidableEq W] [Fintype R] [DecidableEq R]

/-- The controlled step Σ_x |x⟩⟨x| ⊗ C_x on W × R. -/
def controlled (C : W → Matrix R R ℂ) : Matrix (W × R) (W × R) ℂ :=
  ∑ x, stdBasisMatrix x x (1 : ℂ) ⊗ₖ C x

theorem controlled_apply (C : W → Matrix R R ℂ) (p q : W × R) :
    controlled C p q = if p.1 = q.1 then C p.1 p.2 q.2 else 0 := by
  rw [controlled, Matrix.sum_apply]
  simp only [kroneckerMap_apply, stdBasisMatrix]
  rw [sum_eq_single p.1]
  · by_cases h : p.1 = q.1 <;> simp [h]
  · intro x _ hx; simp [hx]
  · simp

theorem step_apply (A : Matrix W W ℂ) (C : W → Matrix R R ℂ) (y x : W) (r s : R) :
    ((A ⊗ₖ (1 : Matrix R R ℂ)) * controlled C) (y, r) (x, s) = A y x * C x r s := by
  rw [mul_apply, Fintype.sum_prod_type, sum_eq_single x, sum_eq_single r]
  · simp [controlled_apply]
  · intro t _ ht; simp [one_apply_ne ht.symm]
  · simp
  · intro z _ hz; simp [controlled_apply, hz]
  · simp

theorem step_gram (A : Matrix W W ℂ) (C : W → Matrix R R ℂ) (x x' : W) (r s : R) :
    (((A ⊗ₖ (1 : Matrix R R ℂ)) * controlled C)ᴴ * ((A ⊗ₖ (1 : Matrix R R ℂ)) * controlled C))
      (x, r) (x', s) = (Aᴴ * A) x x' * ((C x)ᴴ * C x') r s := by
  rw [mul_apply, Fintype.sum_prod_type, mul_apply, mul_apply, sum_mul_sum]
  refine sum_congr rfl fun y _ => sum_congr rfl fun t _ => ?_
  rw [conjTranspose_apply, step_apply, step_apply, conjTranspose_apply, conjTranspose_apply,
    star_mul']
  ring

/-- **Statement 3, order (A ⊗ I)·G.** -/
theorem closure_iff [Nonempty W] [Nonempty R] {M a : ℕ} (hM : M ≠ 0) (ha : a ≠ 0)
    {A : Matrix W W ℂ} (hA : IsClassStep M a A) (C : W → Matrix R R ℂ) (D : ℕ) :
    IsClassStep M D ((A ⊗ₖ (1 : Matrix R R ℂ)) * controlled C) ↔
      ∃ c, D = a * c ∧ ∀ x, IsClassStep M c (C x) := by
  have ha' : (a : ℂ) ≠ 0 := by exact_mod_cast ha
  constructor
  · intro h
    have hent : ∀ x r s, C x r s = 0 ∨ C x r s ^ M = 1 := by
      intro x r s
      have hx := hA.col x
      have : (univ.filter fun i => A i x ≠ 0).Nonempty := by
        rw [← card_pos]; unfold colCount at hx; omega
      obtain ⟨y, hy⟩ := this
      have hy : A y x ≠ 0 := (mem_filter.1 hy).2
      have hyM := (hA.entry y x).resolve_left hy
      have e := h.entry (y, r) (x, s)
      rw [step_apply, mul_pow, hyM, one_mul] at e
      exact e.imp (fun e => (mul_eq_zero.1 e).resolve_left hy) id
    have hgr : ∀ x, (C x)ᴴ * C x = ((D : ℂ) / a) • (1 : Matrix R R ℂ) := by
      intro x
      ext r s
      have e := congrFun (congrFun h.gram (x, r)) (x, s)
      rw [step_gram, hA.gram] at e
      simp only [smul_apply, one_apply, smul_eq_mul, Prod.mk.injEq, true_and, if_true,
        mul_one] at e ⊢
      rw [div_mul_eq_mul_div, ← e]; field_simp
    have hcnt := fun x => count_of_gram (C x) _ (fun r s => abs_of_pow hM (hent x r s)) (hgr x)
    obtain ⟨x₀⟩ := ‹Nonempty W›
    obtain ⟨r₀⟩ := ‹Nonempty R›
    have hc := (hcnt x₀).1 r₀
    refine ⟨colCount (C x₀) r₀, ?_, fun x => .of_gram hM (hent x) (by rw [hc]; exact hgr x)⟩
    have : (D : ℂ) = a * (colCount (C x₀) r₀ : ℂ) := by rw [hc]; field_simp
    exact_mod_cast this
  · rintro ⟨c, rfl, hC⟩
    refine .of_gram hM ?_ ?_
    · rintro ⟨y, r⟩ ⟨x, s⟩
      rw [step_apply]
      rcases hA.entry y x with e | e
      · left; simp [e]
      · rcases (hC x).entry r s with f | f
        · left; simp [f]
        · right; rw [mul_pow, e, f, one_mul]
    · ext ⟨x, r⟩ ⟨x', s⟩
      rw [step_gram, hA.gram]
      by_cases hx : x = x'
      · subst hx
        rw [(hC x).gram]
        simp [one_apply]
      · simp [one_apply, hx]

theorem kronecker_one_conjTranspose (A : Matrix W W ℂ) :
    (A ⊗ₖ (1 : Matrix R R ℂ))ᴴ = Aᴴ ⊗ₖ (1 : Matrix R R ℂ) := by
  ext ⟨y, r⟩ ⟨x, s⟩
  simp only [conjTranspose_apply, kroneckerMap_apply, star_mul', one_apply]
  by_cases h : r = s
  · simp [h]
  · simp [h, Ne.symm h]

theorem controlled_conjTranspose (C : W → Matrix R R ℂ) :
    (controlled C)ᴴ = controlled fun x => (C x)ᴴ := by
  ext p q
  rw [conjTranspose_apply, controlled_apply, controlled_apply]
  by_cases h : p.1 = q.1
  · simp [h]
  · simp [h, Ne.symm h]

/-- **Statement 3, order G·(A ⊗ I).** -/
theorem closure_iff' [Nonempty W] [Nonempty R] {M a : ℕ} (hM : M ≠ 0) (ha : a ≠ 0)
    {A : Matrix W W ℂ} (hA : IsClassStep M a A) (C : W → Matrix R R ℂ) (D : ℕ) :
    IsClassStep M D (controlled C * (A ⊗ₖ (1 : Matrix R R ℂ))) ↔
      ∃ c, D = a * c ∧ ∀ x, IsClassStep M c (C x) := by
  rw [← isClassStep_conjTranspose_iff hM, conjTranspose_mul, controlled_conjTranspose,
    kronecker_one_conjTranspose, closure_iff hM ha (hA.conjTranspose hM)]
  simp only [isClassStep_conjTranspose_iff hM]

end Closure
end SdLean

#print axioms SdLean.count_of_gram
#print axioms SdLean.IsClassStep.of_gram
#print axioms SdLean.closure_iff
#print axioms SdLean.closure_iff'
