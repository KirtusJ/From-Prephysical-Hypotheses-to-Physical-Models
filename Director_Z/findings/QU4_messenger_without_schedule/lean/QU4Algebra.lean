/- Algebra of the note QU4 (messengers without a schedule). Lean 4.12.0, Mathlib v4.12.0.
   L1: one coin toss at every site reverses the second-signing step, momentum by momentum.
   L2-L4: reading and correcting an orientation, in any ring, for any numbers of free steps
   before, between and after the contacts.
   Not covered: the entropy bound, the spectral argument, the momentum estimate. -/
import Mathlib

namespace QU4

/-- L1. `S A(k) S = 2 A(k)^†`, with `z = e^{ik}`, `w = e^{-ik}`, for the unnormalized step and coin. -/
theorem toss {R : Type*} [CommRing R] (z w : R) :
    !![1, 1; 1, -1] * !![w, -w; z, z] * !![1, 1; 1, -1] = (2 : R) • !![z, w; -z, w] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

variable {A : Type*} [Ring A]

/-- L2. A map that commutes with `K` keeps the parts selected by `1 + K` aligned, at every later time. -/
theorem keep {K U : A} (h : U * K = K * U) (hK : K * K = 1) (a b : ℕ) :
    (1 - K) * (U ^ b * (1 + K) * U ^ a) = 0 := by
  have hc : Commute U K := h
  have h1 : (1 - K) * U ^ b = U ^ b * (1 - K) :=
    ((Commute.one_right (U ^ b)).sub_right (hc.pow_left b)).eq.symm
  have h2 : (1 - K) * (1 + K) = 0 := by
    have : (1 - K) * (1 + K) = 1 - K * K := by noncomm_ring
    rw [this, hK, sub_self]
  calc (1 - K) * (U ^ b * (1 + K) * U ^ a) = ((1 - K) * U ^ b) * (1 + K) * U ^ a := by noncomm_ring
    _ = U ^ b * ((1 - K) * (1 + K)) * U ^ a := by rw [h1]; noncomm_ring
    _ = 0 := by rw [h2]; noncomm_ring

/-- L3. A map that anticommutes with `K` turns the parts selected by `1 - K` into aligned ones,
    whatever free steps come before, between and after. -/
theorem correct {K U R : A} (h : U * K = K * U) (hR : R * K = -(K * R)) (hK : K * K = 1) (a b c : ℕ) :
    (1 - K) * (U ^ c * R * U ^ b * (1 - K) * U ^ a) = 0 := by
  have hc : Commute U K := h
  have h1 : (1 - K) * U ^ c = U ^ c * (1 - K) :=
    ((Commute.one_right (U ^ c)).sub_right (hc.pow_left c)).eq.symm
  have h2 : U ^ b * (1 - K) = (1 - K) * U ^ b := ((Commute.one_right (U ^ b)).sub_right (hc.pow_left b)).eq
  have h3 : R * (1 - K) = (1 + K) * R := by rw [mul_sub, hR, mul_one, add_mul, one_mul, sub_neg_eq_add]
  have h4 : (1 - K) * (1 + K) = 0 := by
    have : (1 - K) * (1 + K) = 1 - K * K := by noncomm_ring
    rw [this, hK, sub_self]
  calc (1 - K) * (U ^ c * R * U ^ b * (1 - K) * U ^ a)
      = ((1 - K) * U ^ c) * R * (U ^ b * (1 - K)) * U ^ a := by noncomm_ring
    _ = U ^ c * (1 - K) * (R * (1 - K)) * U ^ b * U ^ a := by rw [h1, h2]; noncomm_ring
    _ = U ^ c * ((1 - K) * (1 + K)) * R * U ^ b * U ^ a := by rw [h3]; noncomm_ring
    _ = 0 := by rw [h4]; noncomm_ring

/-- L4. Two commuting quarter turns: `K = -J₁J₂` is an involution, and the two backward contacts
    together multiply by `J₁J₂ = -K`. -/
theorem contact {J₁ J₂ : A} (h : J₁ * J₂ = J₂ * J₁) (h1 : J₁ * J₁ = -1) (h2 : J₂ * J₂ = -1) :
    (-(J₁ * J₂)) * (-(J₁ * J₂)) = 1 ∧ (-J₂) * (-J₁) = J₁ * J₂ := by
  constructor
  · calc (-(J₁ * J₂)) * (-(J₁ * J₂)) = J₁ * (J₂ * J₁) * J₂ := by noncomm_ring
      _ = (J₁ * J₁) * (J₂ * J₂) := by rw [← h]; noncomm_ring
      _ = 1 := by rw [h1, h2]; noncomm_ring
  · rw [neg_mul_neg, h]

end QU4

#print axioms QU4.toss
#print axioms QU4.keep
#print axioms QU4.correct
#print axioms QU4.contact
