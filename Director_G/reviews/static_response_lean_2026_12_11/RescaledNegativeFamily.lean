import Mathlib

/-!
A rescaled three-level negative-kurtosis family. Its excited gaps are A and 1,
with A ≥ 1; ground port (1,0), excited block [[0,q],[q,0]], q² = ε/A.
The file checks the finite determinant, perturbative coefficient cancellations,
spectral curvature functional, and coefficient-kurtosis unboundedness.
The analytic simple-eigenvalue theorem and derivative identification are not
formalized here. The coefficient names below do not stand in for those bridges.
-/

open scoped BigOperators

noncomputable section

namespace StaticResponse.RescaledNegative

def gap (A : ℝ) : Fin 2 → ℝ := ![A, 1]
def port : Fin 2 → ℝ := ![1, 0]
def block (q : ℝ) : Fin 2 → Fin 2 → ℝ := ![![0, q], ![q, 0]]
def moment (A : ℝ) (k : ℕ) : ℝ := ∑ i : Fin 2, (port i) ^ 2 / (gap A i) ^ k
def twoStep (A q : ℝ) (i : Fin 2) : ℝ :=
  ∑ j : Fin 2, block q i j * port j / gap A j
def weight (A q : ℝ) : ℝ := ∑ i : Fin 2, (twoStep A q i) ^ 2 / gap A i
def curvature (A q : ℝ) : ℝ := -1 + weight A q / (moment A 1 * moment A 2)

theorem gaps_at_least_one {A : ℝ} (hA : 1 ≤ A) (i : Fin 2) : 1 ≤ gap A i := by
  fin_cases i <;> simp [gap, hA]

theorem gap_one_attained (A : ℝ) : gap A 1 = 1 := by simp [gap]

theorem active_gap (A : ℝ) (i : Fin 2) (hp : port i ≠ 0) : gap A i = A := by
  fin_cases i <;> simp [port, gap] at *

theorem moment_exact (A : ℝ) (k : ℕ) : moment A k = 1 / A ^ k := by
  simp [moment, port, gap, Fin.sum_univ_two]

theorem weight_exact (A q : ℝ) : weight A q = q ^ 2 / A ^ 2 := by
  simp [weight, twoStep, port, gap, block, Fin.sum_univ_two, div_pow]

theorem curvature_exact {A q ε : ℝ} (hA : A ≠ 0) (hq : q ^ 2 = ε / A) :
    curvature A q = -1 + ε := by
  rw [curvature, weight_exact, moment_exact, moment_exact, hq]
  field_simp

/-- This is H(E)-zI for H₀=diag(0,A,1) and the stated real symmetric port. -/
def shiftedHamiltonian (A q E z : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![-z, -E, 0; -E, A - z, -E * q; 0, -E * q, 1 - z]

def characteristic (A q E z : ℝ) : ℝ :=
  z ^ 3 - (A + 1) * z ^ 2 + A * z - (1 + q ^ 2) * E ^ 2 * z + E ^ 2

theorem determinant_exact (A q E z : ℝ) :
    Matrix.det (shiftedHamiltonian A q E z) = -characteristic A q E z := by
  simp [shiftedHamiltonian, characteristic, Matrix.det_fin_three]
  ring

def coeff2 (A c₂ : ℝ) : ℝ := A * c₂ + 1
def coeff4 (A q c₂ c₄ : ℝ) : ℝ := A * c₄ - (A + 1) * c₂ ^ 2 - (1 + q ^ 2) * c₂
def coeff6 (A q c₂ c₄ c₆ : ℝ) : ℝ :=
  A * c₆ - 2 * (A + 1) * c₂ * c₄ + c₂ ^ 3 - (1 + q ^ 2) * c₄

def jet (c₂ c₄ c₆ E : ℝ) : ℝ := c₂ * E ^ 2 + c₄ * E ^ 4 + c₆ * E ^ 6

def remainder (A q c₂ c₄ c₆ E : ℝ) : ℝ :=
  3 * c₂ ^ 2 * c₄ - (A + 1) * (c₄ ^ 2 + 2 * c₂ * c₆) - (1 + q ^ 2) * c₆ +
  (3 * c₂ ^ 2 * c₆ + 3 * c₂ * c₄ ^ 2 - 2 * (A + 1) * c₄ * c₆) * E ^ 2 +
  (c₄ ^ 3 + 6 * c₂ * c₄ * c₆ - (A + 1) * c₆ ^ 2) * E ^ 4 +
  (3 * c₄ ^ 2 * c₆ + 3 * c₂ * c₆ ^ 2) * E ^ 6 +
  3 * c₄ * c₆ ^ 2 * E ^ 8 + c₆ ^ 3 * E ^ 10

/-- Exact polynomial expansion, with the remainder explicitly factored by E⁸. -/
theorem characteristic_jet_expansion (A q c₂ c₄ c₆ E : ℝ) :
    characteristic A q E (jet c₂ c₄ c₆ E) =
      coeff2 A c₂ * E ^ 2 + coeff4 A q c₂ c₄ * E ^ 4 +
      coeff6 A q c₂ c₄ c₆ * E ^ 6 + E ^ 8 * remainder A q c₂ c₄ c₆ E := by
  unfold characteristic jet coeff2 coeff4 coeff6 remainder
  ring

def e2 (A : ℝ) : ℝ := -1 / A
def e4 (A ε : ℝ) : ℝ := (1 - ε) / A ^ 3
def e6 (A ε : ℝ) : ℝ := (ε * A - (1 - ε) * (2 - ε)) / A ^ 5

theorem coefficients_cancel {A q ε : ℝ} (hA : A ≠ 0) (hq : q ^ 2 = ε / A) :
    coeff2 A (e2 A) = 0 ∧ coeff4 A q (e2 A) (e4 A ε) = 0 ∧
      coeff6 A q (e2 A) (e4 A ε) (e6 A ε) = 0 := by
  unfold coeff2 coeff4 coeff6 e2 e4 e6
  rw [hq]
  constructor
  · field_simp
  constructor <;> field_simp <;> ring

/-- The triangular coefficient equations force the displayed coefficients. -/
theorem coefficients_unique {A q ε c₂ c₄ c₆ : ℝ} (hA : A ≠ 0) (hq : q ^ 2 = ε / A)
    (h₂ : coeff2 A c₂ = 0) (h₄ : coeff4 A q c₂ c₄ = 0)
    (h₆ : coeff6 A q c₂ c₄ c₆ = 0) :
    c₂ = e2 A ∧ c₄ = e4 A ε ∧ c₆ = e6 A ε := by
  obtain ⟨h₂', h₄', h₆'⟩ := coefficients_cancel hA hq
  have he₂ : c₂ = e2 A := by
    have h : A * (c₂ - e2 A) = 0 := by
      dsimp [coeff2] at h₂ h₂'
      linear_combination h₂ - h₂'
    exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hA)
  rw [he₂] at h₄ h₆
  have he₄ : c₄ = e4 A ε := by
    have h : A * (c₄ - e4 A ε) = 0 := by
      dsimp [coeff4] at h₄ h₄'
      linear_combination h₄ - h₄'
    exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hA)
  rw [he₄] at h₆
  have he₆ : c₆ = e6 A ε := by
    have h : A * (c₆ - e6 A ε) = 0 := by
      dsimp [coeff6] at h₆ h₆'
      linear_combination h₆ - h₆'
    exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hA)
  exact ⟨he₂, he₄, he₆⟩

theorem determinant_residual_order_eight {A q ε : ℝ} (hA : A ≠ 0)
    (hq : q ^ 2 = ε / A) (E : ℝ) :
    Matrix.det (shiftedHamiltonian A q E (jet (e2 A) (e4 A ε) (e6 A ε) E)) =
      -(E ^ 8 * remainder A q (e2 A) (e4 A ε) (e6 A ε) E) := by
  rw [determinant_exact, characteristic_jet_expansion]
  obtain ⟨h₂, h₄, h₆⟩ := coefficients_cancel hA hq
  rw [h₂, h₄, h₆]
  ring

def coefficientKurtosis (A ε : ℝ) : ℝ :=
  (5 / 2 : ℝ) * ((-e2 A) * (-e6 A ε) / (e4 A ε) ^ 2)

def kurtosisFormula (A ε : ℝ) : ℝ :=
  5 * ((1 - ε) * (2 - ε) - ε * A) / (2 * (1 - ε) ^ 2)

theorem coefficient_kurtosis_exact {A ε : ℝ} (hA : A ≠ 0) (hε : ε ≠ 1) :
    coefficientKurtosis A ε = kurtosisFormula A ε := by
  have he : 1 - ε ≠ 0 := sub_ne_zero.mpr (Ne.symm hε)
  unfold coefficientKurtosis kurtosisFormula e2 e4 e6
  field_simp
  ring

/-- The coefficient functional has no lower bound with both excited gaps ≥ 1. -/
theorem coefficient_kurtosis_unbounded_below {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1)
    (B : ℝ) : ∃ A : ℝ, 1 ≤ A ∧ coefficientKurtosis A ε < B := by
  let T : ℝ := ((1 - ε) * (2 - ε) - (2 / 5 : ℝ) * B * (1 - ε) ^ 2) / ε
  let A : ℝ := max 1 T + 1
  have hA : 1 ≤ A := by
    have hm : (1 : ℝ) ≤ max 1 T := le_max_left _ _
    dsimp [A]
    linarith
  have hTA : T < A := by
    have hm : T ≤ max 1 T := le_max_right _ _
    dsimp [A]
    linarith
  have hlin : (1 - ε) * (2 - ε) - (2 / 5 : ℝ) * B * (1 - ε) ^ 2 < A * ε := by
    exact (div_lt_iff₀ hε0).mp hTA
  refine ⟨A, hA, ?_⟩
  rw [coefficient_kurtosis_exact (by linarith) (ne_of_lt hε1)]
  unfold kurtosisFormula
  have hd : 0 < 2 * (1 - ε) ^ 2 := mul_pos (by norm_num) (sq_pos_of_pos (by linarith))
  apply (div_lt_iff₀ hd).mpr
  have hpos := mul_pos (show (0 : ℝ) < 5 by norm_num) (sub_pos.mpr hlin)
  apply sub_pos.mp
  convert hpos using 1
  ring

/-- A finite real-vector norm bound for the actual port, independent of A. -/
theorem port_action_norm_bound {q : ℝ} (hq : q ^ 2 ≤ 1) (x y z : ℝ) :
    y ^ 2 + (x + q * z) ^ 2 + (q * y) ^ 2 ≤ 2 * (x ^ 2 + y ^ 2 + z ^ 2) := by
  have hsq := sq_nonneg (q * x - z)
  have hsum : 0 ≤ x ^ 2 + y ^ 2 + z ^ 2 := by positivity
  have hprod := mul_nonneg (sub_nonneg.mpr hq) hsum
  nlinarith

theorem bounded_coupling_exists {A ε : ℝ} (hA : 1 ≤ A) (hε0 : 0 ≤ ε) (hε1 : ε ≤ 1) :
    ∃ q : ℝ, 0 ≤ q ∧ q ^ 2 = ε / A ∧ q ^ 2 ≤ 1 := by
  have hp : 0 < A := by linarith
  refine ⟨Real.sqrt (ε / A), Real.sqrt_nonneg _, Real.sq_sqrt (div_nonneg hε0 hp.le), ?_⟩
  rw [Real.sq_sqrt (div_nonneg hε0 hp.le)]
  exact (div_le_one hp).mpr (le_trans hε1 hA)

theorem bounded_port_fixed_gap_family {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (B : ℝ) :
    ∃ A q : ℝ, 1 ≤ A ∧ 0 ≤ q ∧ q ^ 2 = ε / A ∧
      curvature A q = -1 + ε ∧ coefficientKurtosis A ε < B ∧
      (∀ i : Fin 2, 1 ≤ gap A i) ∧
      (∀ x y z : ℝ, y ^ 2 + (x + q * z) ^ 2 + (q * y) ^ 2 ≤
        2 * (x ^ 2 + y ^ 2 + z ^ 2)) := by
  obtain ⟨A, hA, hK⟩ := coefficient_kurtosis_unbounded_below hε0 hε1 B
  obtain ⟨q, hq0, hq, hq1⟩ := bounded_coupling_exists hA hε0.le hε1.le
  exact ⟨A, q, hA, hq0, hq, curvature_exact (by linarith) hq, hK,
    gaps_at_least_one hA, port_action_norm_bound hq1⟩

end StaticResponse.RescaledNegative

#print axioms StaticResponse.RescaledNegative.gaps_at_least_one
#print axioms StaticResponse.RescaledNegative.gap_one_attained
#print axioms StaticResponse.RescaledNegative.active_gap
#print axioms StaticResponse.RescaledNegative.moment_exact
#print axioms StaticResponse.RescaledNegative.weight_exact
#print axioms StaticResponse.RescaledNegative.curvature_exact
#print axioms StaticResponse.RescaledNegative.determinant_exact
#print axioms StaticResponse.RescaledNegative.characteristic_jet_expansion
#print axioms StaticResponse.RescaledNegative.coefficients_cancel
#print axioms StaticResponse.RescaledNegative.coefficients_unique
#print axioms StaticResponse.RescaledNegative.determinant_residual_order_eight
#print axioms StaticResponse.RescaledNegative.coefficient_kurtosis_exact
#print axioms StaticResponse.RescaledNegative.coefficient_kurtosis_unbounded_below
#print axioms StaticResponse.RescaledNegative.port_action_norm_bound
#print axioms StaticResponse.RescaledNegative.bounded_coupling_exists
#print axioms StaticResponse.RescaledNegative.bounded_port_fixed_gap_family
