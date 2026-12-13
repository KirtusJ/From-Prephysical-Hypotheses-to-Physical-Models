import Mathlib

namespace PhaseGrid

/-- A nontrivial frequency that wraps after M steps cancels exactly. -/
theorem cancel {M : ℕ} {z : ℂ} (cycle : z^M=1) (step : z≠1) :
    ∑ j ∈ Finset.range M, z^j = 0 := by
  have h := geom_sum_mul z M
  rw [cycle, sub_self] at h
  exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr step)

/-- The grid moment of frequency f reproduces the continuous answer
    below the first wrap, for a primitive step. -/
theorem low {M : ℕ} {z : ℂ} (cycle : z^M=1)
    (primitive : ∀ f : ℕ, 0 < f → f < M → z^f ≠ 1)
    (f : ℕ) (pos : 0 < f) (lt : f < M) :
    ∑ j ∈ Finset.range M, (z^j)^f = 0 := by
  have h : (z^f)^M=1 := by rw [← pow_mul, Nat.mul_comm, pow_mul, cycle, one_pow]
  simp_rw [← pow_mul, Nat.mul_comm _ f, pow_mul]
  exact cancel h (primitive f pos lt)

theorem wrap {M : ℕ} {z : ℂ} (cycle : z^M=1) :
    ∑ j ∈ Finset.range M, (z^j)^M = M := by
  simp_rw [← pow_mul, Nat.mul_comm _ M, pow_mul, cycle, one_pow]
  simp

/-- For a unit vector orthogonal to all the finite phases, its
    continuous probability is at least the smallest binomial weight. -/
theorem supportTest {ι : Type*} (s : Finset ι) (p coeff : ι → ℝ) (w : ℝ)
    (normalized : ∑ i ∈ s, coeff i ^ 2 = 1)
    (floorP : ∀ i ∈ s, w ≤ p i) :
    w ≤ ∑ i ∈ s, p i * coeff i ^ 2 := by
  calc
    w = w * ∑ i ∈ s, coeff i ^ 2 := by rw [normalized, mul_one]
    _ = ∑ i ∈ s, w * coeff i ^ 2 := Finset.mul_sum ..
    _ ≤ _ := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_right (floorP i hi) (sq_nonneg _)

/-- Uniform randomization over two matching axes gives half the squared amplitude. -/
theorem twoBatches (x y c : ℝ) (phase : x^2+y^2=1) :
    ((2*c*x)^2+(2*c*y)^2)/2 = 2*c^2 := by
  linear_combination 2*c^2*phase

theorem eight : (1 + 1/(2:ℚ)^8)/2 = 257/512 ∧
    (1+(1/(2:ℚ)^8)^2)/2 = 65537/131072 := by norm_num

#print axioms cancel
#print axioms low
#print axioms wrap
#print axioms supportTest
#print axioms twoBatches
#print axioms eight
end PhaseGrid
