import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic

namespace CyclicExtension

/- Finite algebra for the cyclic extension. The geometric identifications
   and holomorphic deformation argument are separate. -/
open Module

section Cubic
variable {K A B C : Type} [Field K] [CharZero K]
  [AddCommGroup A] [Module K A] [FiniteDimensional K A]
  [AddCommGroup B] [Module K B] [AddCommGroup C] [Module K C]

def questions (W : A →ₗ[K] B →ₗ[K] C →ₗ[K] K) (f : Fin 6 → B) (c : C) :
    A →ₗ[K] (Fin 6 → K) where
  toFun a i := W a (f i) c
  map_add' a a' := by ext i; simp
  map_smul' r a := by ext i; simp

variable (W : A →ₗ[K] B →ₗ[K] C →ₗ[K] K)

omit [FiniteDimensional K A] in
theorem parity (b : B) (τ : B → B) (h : ∀ a b' c, W a (τ b') c = - W a b' c)
    (hb : τ b = b) (a : A) (c : C) : W a b c = 0 := by
  have he := h a b c
  rw [hb] at he
  have h2 : (2 : K) ≠ 0 := by norm_num
  apply (mul_eq_zero.mp ?_).resolve_left h2
  rw [two_mul]
  exact eq_neg_iff_add_eq_zero.mp he

omit [CharZero K] in
theorem kernel_size (d : finrank K A = 10) (f : Fin 6 → B) (c : C) :
    4 ≤ finrank K (LinearMap.ker (questions W f c)) := by
  have h := (questions W f c).finrank_range_add_finrank_ker
  have g := (questions W f c).range.finrank_le
  have h6 : finrank K (Fin 6 → K) = 6 := by simp
  omega

/-- B is spanned by b and the six f i. The hypotheses model a nonzero
    quark pairing Q, the residue character and one even B direction. -/
theorem critical (d : finrank K A = 10) (b : B) (Q : B →ₗ[K] K)
    (hq : Q b ≠ 0) (τ : B → B) (h : ∀ a b' c, W a (τ b') c = - W a b' c)
    (hb : τ b = b) (f : Fin 6 → B)
    (spans : ∀ F : B →ₗ[K] K, F b = 0 → (∀ i, F (f i) = 0) → ∀ y, F y = 0)
    (c : C) (hc : c ≠ 0) :
    ∃ a : A, a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0 ∧ Q b ≠ 0 ∧
      (∀ x, W x b c = 0) ∧ (∀ y, W a y c = 0) ∧ (∀ z, W a b z = 0) := by
  have h6 : finrank K (Fin 6 → K) = 6 := by simp
  have hn : LinearMap.ker (questions W f c) ≠ ⊥ :=
    LinearMap.ker_ne_bot_of_finrank_lt (by omega)
  obtain ⟨a, ha, ha'⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hn
  have hb' : b ≠ 0 := by
    intro he
    exact hq (by rw [he, map_zero])
  refine ⟨a, ha', hb', hc, hq, fun x => parity W b τ h hb x c, ?_, parity W b τ h hb a⟩
  refine spans ((W a).flip c) (parity W b τ h hb a c) ?_
  intro i
  exact congrFun (LinearMap.mem_ker.mp ha) i

end Cubic

/-- Characters of A,B,C for the two independent edge scalings are
    (1,0), (0,1), (-1,-1). A B-dual component has weight (0,-1). -/
theorem obstruction_degree (i j k : ℕ)
    (x : (i : ℤ) - k = 0) (y : (j : ℤ) - k = -1) :
    i = j + 1 ∧ k = j + 1 ∧ 1 ≤ i ∧ 1 ≤ k := by omega

theorem even_index (m hp1 hp2 hm1 hm2 : ℕ)
    (plus : (hp2 : ℤ) - hp1 = -3 - m)
    (minus : (hm2 : ℤ) - hm1 = 3 + m) :
    hp1 + hm1 = hp2 + hm2 ∧ 3 + m ≤ hp1 ∧ 3 + m ≤ hm2 := by omega

theorem minimal_index (m hp1 hp2 hm1 hm2 : ℕ)
    (plus : (hp2 : ℤ) - hp1 = -3 - m)
    (minus : (hm2 : ℤ) - hm1 = 3 + m)
    (semi : hp1 + hm1 ≤ 3 + m) :
    hp1 = 3 + m ∧ hm2 = 3 + m ∧ hp2 = 0 ∧ hm1 = 0 := by omega

#print axioms parity
#print axioms kernel_size
#print axioms critical
#print axioms obstruction_degree
#print axioms even_index
#print axioms minimal_index

end CyclicExtension
