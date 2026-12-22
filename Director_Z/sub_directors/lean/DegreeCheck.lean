import Closure

/-! Independent check (22 Dec 2026): the degree hypothesis of `closure_iff`.
1. The "if" direction holds with no degree hypothesis and no non-emptiness hypotheses.
2. The "only if" direction fails when A has degree 0: a witness with W = Fin 2, R = Fin 1. -/

open Finset Matrix
open scoped Kronecker

namespace SdLean
section
variable {W R : Type*} [Fintype W] [DecidableEq W] [Fintype R] [DecidableEq R]

theorem closure_if {M a : ℕ} (hM : M ≠ 0) {A : Matrix W W ℂ} (hA : IsClassStep M a A)
    (C : W → Matrix R R ℂ) (c : ℕ) (hC : ∀ x, IsClassStep M c (C x)) :
    IsClassStep M (a * c) ((A ⊗ₖ (1 : Matrix R R ℂ)) * controlled C) := by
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
end

/-- Witness family: C 0 = [1] (degree 1), C 1 = [0] (degree 0). -/
def Cw : Fin 2 → Matrix (Fin 1) (Fin 1) ℂ := fun x _ _ => if x = 0 then 1 else 0

theorem zero_isClassStep {n : Type*} [Fintype n] [DecidableEq n] (M : ℕ) :
    IsClassStep M 0 (0 : Matrix n n ℂ) :=
  ⟨fun _ _ => Or.inl rfl, fun _ => by simp [colCount], fun _ => by simp [rowCount], by simp⟩

theorem witness_lhs (M : ℕ) :
    IsClassStep M 0 (((0 : Matrix (Fin 2) (Fin 2) ℂ) ⊗ₖ (1 : Matrix (Fin 1) (Fin 1) ℂ)) * controlled Cw) := by
  simpa using zero_isClassStep (n := Fin 2 × Fin 1) M

theorem witness_rhs_false (M : ℕ) :
    ¬ ∃ c, (0 : ℕ) = 0 * c ∧ ∀ x, IsClassStep M c (Cw x) := by
  rintro ⟨c, -, h⟩
  have h0 := (h 0).col 0
  have h1 := (h 1).col 0
  simp [colCount, Cw] at h0 h1
  omega

/-- With degree 0 for A (A = 0), the "only if" direction of `closure_iff` fails. -/
theorem closure_onlyIf_fails_deg0 (M : ℕ) :
    ¬ (IsClassStep M 0 (((0 : Matrix (Fin 2) (Fin 2) ℂ) ⊗ₖ (1 : Matrix (Fin 1) (Fin 1) ℂ)) * controlled Cw) →
        ∃ c, (0 : ℕ) = 0 * c ∧ ∀ x, IsClassStep M c (Cw x)) :=
  fun h => witness_rhs_false M (h (witness_lhs M))

/-- The witness family has gains in μ_M for every M: each entry is 0 or 1. -/
theorem Cw_entries (M : ℕ) (x : Fin 2) (r s : Fin 1) : Cw x r s = 0 ∨ Cw x r s ^ M = 1 := by
  fin_cases x <;> simp [Cw]

end SdLean

#print axioms SdLean.closure_if
#print axioms SdLean.closure_onlyIf_fails_deg0
#print axioms SdLean.Cw_entries
