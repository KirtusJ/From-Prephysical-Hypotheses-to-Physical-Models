import Mathlib
/-! B1(2), QU1 builder NOTES lines 46-55.  Convention: ⟪x, y⟫ = Σ conj(x i) * y i
(conjugate-linear in the FIRST argument).  Coordinates of C^2 ⊗ C^2 ordered
(e0e0', e0e1', e1e0', e1e1'); e_j, e'_j orthonormal standard bases; c = d_C^2 symbolic. -/
open Complex ComplexConjugate
noncomputable section

-- Control
theorem control_I_sq : Complex.I ^ 2 = -1 := by simp

/-- inner product, conjugate in the first argument -/
def ip (x y : Fin 4 → ℂ) : ℂ := ∑ i, conj (x i) * y i
def ip2 (x y : Fin 2 → ℂ) : ℂ := ∑ i, conj (x i) * y i
def tens (a b : Fin 2 → ℂ) : Fin 4 → ℂ := ![a 0 * b 0, a 0 * b 1, a 1 * b 0, a 1 * b 1]
def U0 (s : ℂ) : Fin 4 → ℂ := ![1, 0, 0, s]      -- e0e0' + s e1e1'
def U1 (s : ℂ) : Fin 4 → ℂ := ![0, 1, -s, 0]     -- e0e1' - s e1e0'
/-- marginal of ψ_s against test v, s = +1 (ψ+) or s = -1 (ψ-) -/
def q (c s : ℂ) (v : Fin 4 → ℂ) : ℝ := c.re * (normSq (ip (U0 s) v) + normSq (ip (U1 s) v))
def e (j : Fin 2) : Fin 2 → ℂ := fun i => if i = j then 1 else 0

/-- Abstract form: general complex α, β, real c. -/
theorem B1_2_abstract (c : ℝ) (α0 α1 β0 β1 : ℂ) :
    c * (normSq (conj α0 * conj β0 + conj α1 * conj β1) + normSq (conj α0 * conj β1 - conj α1 * conj β0))
  - c * (normSq (conj α0 * conj β0 - conj α1 * conj β1) + normSq (conj α0 * conj β1 + conj α1 * conj β0))
  = 4 * c * (conj α0 * α1 * (conj β0 * β1 - conj β1 * β0)).re
  ∧ 4 * c * (conj α0 * α1 * (conj β0 * β1 - conj β1 * β0)).re
  = -8 * c * (conj α0 * α1).im * (conj β0 * β1).im := by
  constructor <;>
  · simp only [normSq_apply, mul_re, mul_im, add_re, add_im, sub_re, sub_im, conj_re, conj_im]
    ring

/-- Vector model: q+ - q- on a product test a ⊗ b, with α_j = ⟪a, e_j⟫, β_j = ⟪b, e'_j⟫. -/
theorem B1_2_vector (c : ℝ) (a b : Fin 2 → ℂ) :
    let α0 := ip2 a (e 0); let α1 := ip2 a (e 1); let β0 := ip2 b (e 0); let β1 := ip2 b (e 1)
    q c 1 (tens a b) - q c (-1) (tens a b)
      = 4 * c * (conj α0 * α1 * (conj β0 * β1 - conj β1 * β0)).re := by
  simp only [q, ip, ip2, tens, U0, U1, e, Fin.sum_univ_four, Fin.sum_univ_two]
  simp [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, normSq_apply]
  ring

/-- Corollary: β0, β1 real ⇒ q+ = q- (abstract form). -/
theorem B1_2_real (c : ℝ) (α0 α1 β0 β1 : ℂ) (h0 : β0.im = 0) (h1 : β1.im = 0) :
    c * (normSq (conj α0 * conj β0 + conj α1 * conj β1) + normSq (conj α0 * conj β1 - conj α1 * conj β0))
  = c * (normSq (conj α0 * conj β0 - conj α1 * conj β1) + normSq (conj α0 * conj β1 + conj α1 * conj β0)) := by
  have h := (B1_2_abstract c α0 α1 β0 β1).1.trans (B1_2_abstract c α0 α1 β0 β1).2
  have : (conj β0 * β1).im = 0 := by simp [mul_im, h0, h1]
  rw [this] at h; linarith

/-- Corollary in the vector model: b with real coordinates ⇒ q+ = q- on a ⊗ b. -/
theorem B1_2_real_vector (c : ℝ) (a b : Fin 2 → ℂ) (h0 : (b 0).im = 0) (h1 : (b 1).im = 0) :
    q c 1 (tens a b) = q c (-1) (tens a b) := by
  have h := B1_2_vector c a b
  simp only [ip2, e, Fin.sum_univ_two] at h
  simp [mul_re, mul_im, h0, h1] at h
  linarith

/-- Entangled test T = e0e0' + e1e1', coefficients (1,0,0,1): q+ = 4c, q- = 0. -/
theorem B1_2_entangled (c : ℝ) :
    q c 1 ![1, 0, 0, 1] = 4 * c ∧ q c (-1) ![1, 0, 0, 1] = 0 := by
  constructor <;> (simp [q, ip, U0, U1, Fin.sum_univ_four, normSq_apply]; try norm_num) <;> ring

#print axioms control_I_sq
#print axioms B1_2_abstract
#print axioms B1_2_vector
#print axioms B1_2_real
#print axioms B1_2_real_vector
#print axioms B1_2_entangled
end
