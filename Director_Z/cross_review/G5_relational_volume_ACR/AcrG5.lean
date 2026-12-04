import Mathlib
/-! ACR Z5-G5-RV: algebraic identities used in the manuscript, checked in Lean 4.12.0 / Mathlib v4.12.0. -/
namespace AcrG5
/-- Theorem 1: the radial change r'^2 = r^2 + μ^2 carries f_0 to f_μ. -/
theorem f_shift (k r μ : ℝ) : k^2 + μ^2 - (r^2 + μ^2) = k^2 - r^2 := by ring
/-- Theorem 3: v_x^2 - |v_y|^2 = 1 - μ^2/ω^2 with ω^2 = k^2 + μ^2 - s^2 > 0. -/
theorem lorentz_speed (k s μ : ℝ) (h : 0 < k^2 + μ^2 - s^2) :
    (k^2 - s^2) / (k^2 + μ^2 - s^2) = 1 - μ^2 / (k^2 + μ^2 - s^2) := by
  field_simp; ring
/-- Theorem 3: the limiting value of W. -/
theorem W_limit (μ o : ℝ) (ho : 0 < o) :
    (μ^2 / o) / (1 + μ^2 / o) = μ^2 / (o + μ^2) := by
  have : 0 < o + μ^2 := by positivity
  field_simp
/-- §9: the value of G on a limiting mode. -/
theorem G_mode (k s μ : ℝ) (h : 0 < k^2 + μ^2 - s^2) (h2 : 0 < 2*k^2 + μ^2) :
    (1 + s^2 / (k^2 + μ^2 - s^2)) / (1 + (k^2 + s^2) / (k^2 + μ^2 - s^2))
      = 1/2 + μ^2 / (2 * (2*k^2 + μ^2)) := by
  have h4 : (0:ℝ) < k^2 + μ^2 + k^2 := by linarith
  have h5 : k^2 + μ^2 + k^2 ≠ 0 := ne_of_gt h4
  field_simp
  ring
/-- §9: the clock-dilation derivative 2a/(1+a+b)^2 is at most 1/2 (a = z_x^2, b = |z_y|^2). -/
theorem dilation (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : 2*a / (1 + a + b)^2 ≤ 1/2 := by
  have hp : 0 < (1 + a + b)^2 := by positivity
  rw [div_le_iff₀ hp]; nlinarith [sq_nonneg (1 - a), sq_nonneg b, mul_nonneg ha hb]
/-- Appendix: the miss operator's eigenvalue on v, 1 - c^2/(1+w), equals w when w^2 = 1 - c^2, w ≥ 0. -/
theorem miss_root (c w : ℝ) (hw : 0 ≤ w) (h : w^2 = 1 - c^2) : 1 - c^2 / (1 + w) = w := by
  have : 0 < 1 + w := by linarith
  field_simp; nlinarith
/-- §8.1: 1 - b^2/(b^2 + μ^2 - S^2) = γ. -/
theorem gamma_id (b μ S : ℝ) (h : 0 < b^2 + μ^2 - S^2) :
    1 - b^2 / (b^2 + μ^2 - S^2) = (μ^2 - S^2) / (b^2 + μ^2 - S^2) := by
  field_simp; ring
/-- §10: rationalized frequency difference. -/
theorem freq_diff (A B s : ℝ) (hA : 0 < A) (hB : 0 ≤ B) (h : A^2 - B^2 = s^2) : A - B = s^2 / (A + B) := by
  have : 0 < A + B := by linarith
  field_simp; nlinarith
end AcrG5
#print axioms AcrG5.f_shift
#print axioms AcrG5.lorentz_speed
#print axioms AcrG5.W_limit
#print axioms AcrG5.G_mode
#print axioms AcrG5.dilation
#print axioms AcrG5.miss_root
#print axioms AcrG5.gamma_id
#print axioms AcrG5.freq_diff
