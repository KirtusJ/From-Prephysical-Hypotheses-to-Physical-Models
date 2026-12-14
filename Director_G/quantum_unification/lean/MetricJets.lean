import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Coefficients are ordinary Taylor coefficients, without factorials
outside the series. These algebraic consequences take the wave equation's
velocity, acceleration and third derivative at the slice as inputs. -/
namespace MetricJets
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem contraction (y q : E) (a b : ℝ) :
    ⟪a • q - b • y,a • q - b • y⟫ =
      a^2 * ⟪q,q⟫ - a*b*(2*⟪q,y⟫) + b^2 * ⟪y,y⟫ := by
  rw [real_inner_sub_sub_self]
  simp only [real_inner_smul_left,real_inner_smul_right]
  ring

-- y and b both start at zero, with first derivatives p and 1.
-- B,A denote the next two derivatives of b, v,w those of y.
theorem second (p v : E) (B : ℝ) (hv : v = B • p) :
    v + (B/2) • p - ((1/2:ℝ) • v + B • p) = 0 := by
  rw [hv]
  module

theorem third (p v w L : E) (B A : ℝ) (hw : w = L + A • p) :
    (1/2:ℝ) • w + (B/2) • v + (A/6) • p -
        ((1/6:ℝ) • w + (B/2) • v + (A/2) • p) = (1/3:ℝ) • L := by
  rw [hw]
  module

theorem sixth (z : ℕ → E) (L : E)
    (h0 : z 0 = 0) (h1 : z 1 = 0) (h2 : z 2 = 0)
    (h3 : z 3 = (1/3:ℝ) • L) :
    9 * (∑ i ∈ Finset.range 7, ⟪z i,z (6-i)⟫) = ⟪L,L⟫ := by
  norm_num [Finset.sum_range_succ,h0,h1,h2,h3,real_inner_smul_left,
    real_inner_smul_right]
  ring

theorem eigen (p L : E) (m : ℝ)
    (h1 : ⟪L,p⟫ = -m * ⟪p,p⟫) (h2 : ⟪L,L⟫ = m^2 * ⟪p,p⟫) :
    L = (-m) • p := by
  apply sub_eq_zero.mp
  apply (inner_self_eq_zero (𝕜 := ℝ)).mp
  rw [real_inner_sub_sub_self]
  simp only [real_inner_smul_left,real_inner_smul_right,h1,h2]
  ring

-- Trace of the normal form on a rank-one angular patch.
theorem curvature {a b c r h k l : ℝ} (hr : r ≠ 0) (hh : h ≠ 0)
    (e : a^2 + b^2 + (r*h*k)^2 = c)
    (f : a^2 + b^2 + (r*h*l)^2 = c) : k = l ∨ k = -l := by
  have t : (r*h)^2 * (k^2-l^2) = 0 := by linear_combination e - f
  have hkl := (mul_eq_zero.mp t).resolve_left (pow_ne_zero _ (mul_ne_zero hr hh))
  exact sq_eq_sq_iff_eq_or_eq_neg.mp (sub_eq_zero.mp hkl)

-- From S_ij at fourth order, after subtracting the known time terms.
-- The pointwise divergence terms sum by an orthonormal spatial trace.
theorem spatialTrace {ι : Type*} [Fintype ι] (v : ι → E)
    (div fourth : ι → ℝ) (L : E)
    (hl : ∑ i, v i = L)
    (hd : ∀ i, div i = ⟪v i,L⟫ + fourth i / 8) :
    (∑ i, (div i - fourth i / 8)) = ⟪L,L⟫ := by
  calc
    _ = ∑ i, ⟪v i,L⟫ := Finset.sum_congr rfl (fun i _ => by rw [hd]; ring)
    _ = _ := by rw [← sum_inner,hl]

theorem curveFourth (r h k a b : ℝ) :
    6*(r*h*k)^2 + 2*r*((r*h*k)*k*h) = 8*(r*h*k)^2 ∧
      4*(-r*a*k*b*(r*h*k) - r*b*k*a*(r*h*k)) =
        -8*r^2*h*k^2*a*b := by
  constructor <;> ring

#print axioms spatialTrace
#print axioms curveFourth
#print axioms contraction
#print axioms second
#print axioms third
#print axioms sixth
#print axioms eigen
#print axioms curvature
end MetricJets
