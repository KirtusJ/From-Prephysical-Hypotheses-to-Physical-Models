import Mathlib

/-!
Exact finite-matrix and polynomial coefficient calculations for the four-level
fixed-gap family. The analytic eigenvalue/response interpretation is stated
separately in the audit; it is not supplied by a hidden axiom in this file.
-/

namespace StaticResponse.FixedGap
noncomputable section
open Polynomial

def chainMatrix (f b L lam : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![-lam, -f, 0, 0;
     -f, 1 - lam, -f * b, 0;
     0, -f * b, 1 - lam, -f * L;
     0, 0, -f * L, 1 - lam]

def determinantFormula (f b L lam : ℝ) : ℝ :=
  -lam * (1 - lam) ^ 3 - f ^ 2 * (1 - lam) ^ 2 +
    (b ^ 2 + L ^ 2) * f ^ 2 * lam * (1 - lam) + L ^ 2 * f ^ 4

theorem determinant_calculation (f b L lam : ℝ) :
    Matrix.det (chainMatrix f b L lam) = determinantFormula f b L lam := by
  have hskip : (1 : Fin 4).succAbove (2 : Fin 3) = 3 := by decide
  rw [Matrix.det_succ_row_zero]
  simp [Fin.sum_univ_succ, Matrix.det_fin_three, Matrix.submatrix_apply,
    chainMatrix, determinantFormula, hskip]
  ring

def energySeries (a b c : ℝ) : ℝ[X] := C a * X + C b * X ^ 2 + C c * X ^ 3

/-- The polynomial variable is z=f². ε is the square of the middle coupling. -/
def substitutedDeterminant (ε L a b c : ℝ) : ℝ[X] :=
  let E := energySeries a b c;
  -E * (1 - E) ^ 3 - X * (1 - E) ^ 2 +
    C (ε + L ^ 2) * X * E * (1 - E) + C (L ^ 2) * X ^ 2

theorem substitution_matches_matrix {ε β L f a b c : ℝ} (hβ : β ^ 2 = ε) :
    (substitutedDeterminant ε L a b c).eval (f ^ 2) =
      Matrix.det (chainMatrix f β L ((energySeries a b c).eval (f ^ 2))) := by
  rw [determinant_calculation]
  simp [substitutedDeterminant, determinantFormula, hβ]
  ring_nf
  simp

theorem coefficient_one (ε L a b c : ℝ) :
    (substitutedDeterminant ε L a b c).coeff 1 = -a - 1 := by
  dsimp [substitutedDeterminant, energySeries]
  simp only [map_add, map_pow]
  ring_nf
  simp only [← Polynomial.C_pow, mul_assoc, Polynomial.coeff_add, Polynomial.coeff_sub,
    Polynomial.coeff_neg, Polynomial.coeff_mul_C, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_pow, Polynomial.coeff_C, Polynomial.coeff_X_pow_mul']
  norm_num [Polynomial.mul_coeff_zero, Polynomial.coeff_X]
  ring

theorem coefficient_two (ε L a b c : ℝ) :
    (substitutedDeterminant ε L a b c).coeff 2 =
      -b + 3 * a ^ 2 + 2 * a + (ε + L ^ 2) * a + L ^ 2 := by
  dsimp [substitutedDeterminant, energySeries]
  simp only [map_add, map_pow]
  ring_nf
  simp only [← Polynomial.C_pow, mul_assoc, Polynomial.coeff_add, Polynomial.coeff_sub,
    Polynomial.coeff_neg, Polynomial.coeff_mul_C, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_pow, Polynomial.coeff_C, Polynomial.coeff_X_pow_mul']
  norm_num [Polynomial.mul_coeff_zero, Polynomial.coeff_X]
  ring

theorem coefficient_three (ε L a b c : ℝ) :
    (substitutedDeterminant ε L a b c).coeff 3 =
      -c + 6 * a * b - 3 * a ^ 3 + 2 * b - a ^ 2 +
        (ε + L ^ 2) * b - (ε + L ^ 2) * a ^ 2 := by
  dsimp [substitutedDeterminant, energySeries]
  simp only [map_add, map_pow]
  ring_nf
  simp only [← Polynomial.C_pow, mul_assoc, Polynomial.coeff_add, Polynomial.coeff_sub,
    Polynomial.coeff_neg, Polynomial.coeff_mul_C, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_pow, Polynomial.coeff_C, Polynomial.coeff_X_pow_mul']
  norm_num [Polynomial.mul_coeff_zero, Polynomial.coeff_X]
  ring

theorem unique_coefficients (ε L a b c : ℝ)
    (h1 : (substitutedDeterminant ε L a b c).coeff 1 = 0)
    (h2 : (substitutedDeterminant ε L a b c).coeff 2 = 0)
    (h3 : (substitutedDeterminant ε L a b c).coeff 3 = 0) :
    a = -1 ∧ b = 1 - ε ∧ c = -(ε * L ^ 2 + ε ^ 2 - 4 * ε + 2) := by
  rw [coefficient_one] at h1
  have ha : a = -1 := by linarith
  rw [coefficient_two, ha] at h2
  have hb : b = 1 - ε := by nlinarith
  rw [coefficient_three, ha, hb] at h3
  exact ⟨ha, hb, by nlinarith⟩

theorem coefficient_cancellations (ε L : ℝ) :
    (substitutedDeterminant ε L (-1) (1 - ε)
      (-(ε * L ^ 2 + ε ^ 2 - 4 * ε + 2))).coeff 1 = 0 ∧
    (substitutedDeterminant ε L (-1) (1 - ε)
      (-(ε * L ^ 2 + ε ^ 2 - 4 * ε + 2))).coeff 2 = 0 ∧
    (substitutedDeterminant ε L (-1) (1 - ε)
      (-(ε * L ^ 2 + ε ^ 2 - 4 * ε + 2))).coeff 3 = 0 := by
  rw [coefficient_one, coefficient_two, coefficient_three]
  constructor
  · ring
  constructor <;> ring

/-- Algebraic derivative-ratio functional. A physical ratio requires b ≠ 0;
Lean's total division also assigns an algebraic value at b=0. -/
def responseKurtosis (a b c : ℝ) : ℝ := (-2 * a) * (-720 * c) / (-24 * b) ^ 2
def chainKurtosis (ε L : ℝ) : ℝ :=
  5 * (ε * L ^ 2 + ε ^ 2 - 4 * ε + 2) / (2 * (1 - ε) ^ 2)

theorem response_kurtosis_formula (ε L : ℝ) :
    responseKurtosis (-1) (1 - ε) (-(ε * L ^ 2 + ε ^ 2 - 4 * ε + 2)) =
      chainKurtosis ε L := by
  by_cases he : ε = 1
  · simp [he, responseKurtosis, chainKurtosis]
  · have hn : 1 - ε ≠ 0 := by intro h; apply he; linarith
    dsimp [responseKurtosis, chainKurtosis]
    field_simp
    ring

theorem kurtosis_quadratic (ε L : ℝ) :
    chainKurtosis ε L = (5 * ε / (2 * (1 - ε) ^ 2)) * L ^ 2 +
      5 * (ε ^ 2 - 4 * ε + 2) / (2 * (1 - ε) ^ 2) := by
  dsimp [chainKurtosis]
  ring

theorem kurtosis_unbounded_above {ε : ℝ} (he0 : 0 < ε) (he1 : ε < 1) (B : ℝ) :
    ∃ L : ℝ, 0 < L ∧ B < chainKurtosis ε L := by
  let a := 5 * ε / (2 * (1 - ε) ^ 2)
  let b := 5 * (ε ^ 2 - 4 * ε + 2) / (2 * (1 - ε) ^ 2)
  have ha : 0 < a := by
    dsimp [a]
    have hne : 1 - ε ≠ 0 := by linarith
    positivity
  let L := |(B - b) / a| + 2
  have hL : 1 < L := by dsimp [L]; linarith [abs_nonneg ((B - b) / a)]
  have ht : (B - b) / a < L := by dsimp [L]; linarith [le_abs_self ((B - b) / a)]
  have hm : B - b < L * a := (div_lt_iff₀ ha).mp ht
  have hs : L < L ^ 2 := by nlinarith
  have hp := mul_lt_mul_of_pos_left hs ha
  refine ⟨L, by linarith, ?_⟩
  rw [kurtosis_quadratic]
  change B < a * L ^ 2 + b
  nlinarith

theorem exact_large_coupling_witness :
    chainKurtosis (1 / 100) 1000 = 5051495 / 198 := by
  norm_num [chainKurtosis]

#print axioms determinant_calculation
#print axioms substitution_matches_matrix
#print axioms coefficient_one
#print axioms coefficient_two
#print axioms coefficient_three
#print axioms unique_coefficients
#print axioms coefficient_cancellations
#print axioms response_kurtosis_formula
#print axioms kurtosis_quadratic
#print axioms kurtosis_unbounded_above
#print axioms exact_large_coupling_witness

end
end StaticResponse.FixedGap
