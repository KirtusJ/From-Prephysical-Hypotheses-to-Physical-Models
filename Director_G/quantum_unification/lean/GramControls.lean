import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GramControls

/- One Cartan field B with flux f and scale a. Check the first
integral, dominant inequalities and the Born-Infeld comparison. -/
theorem first_integral (a f l : ℝ) (ha : 0<a) :
    f^2/a^2-l*(2*f^4)/a^6 =
      2*a^2*((f/a^2)^2/2-l*(f/a^2)^4) := by
  field_simp
  ring

theorem conserved_stress (l b H : ℝ) :
    (b-4*l*b^3)*(-2*H*b)+
    2*H*((b^2/2-l*b^4)+(b^2/2-3*l*b^4))=0 := by ring

theorem dominant (l b : ℝ) (hl : 0≤l) (hr : 4*l*b^2≤1) :
    |b^2/2-3*l*b^4| ≤ b^2/2-l*b^4 := by
  rw [abs_le]
  have h := mul_le_mul_of_nonneg_right hr (sq_nonneg b)
  have hp : 0 ≤ l*b^4 := by positivity
  constructor <;> nlinarith

theorem born_check (l b : ℝ) (hl : 0<l) :
    0 < 1/(1+8*l*b^2) ∧ 1/(1+8*l*b^2) ≤ 1 := by
  have h : 0 ≤ 8*l*b^2 := by positivity
  refine ⟨by positivity, ?_⟩
  rw [div_le_iff₀ (by linarith : 0<1+8*l*b^2)]
  linarith

/- The residue uses a bilinear dot product, not a Hermitian norm.
   Lists consist of three complex components represented as real pairs. -/
def residue (a b c d e f r s t u v w : ℝ) : ℝ × ℝ :=
  (a*r-b*s+c*t-d*u+e*v-f*w, a*s+b*r+c*u+d*t+e*w+f*v)

theorem poles :
    residue 1 0 0 1 2 0 1 0 0 1 (-1) 0 = (-2, 0) ∧
    residue 2 0 0 2 2 0 0 0 0 2 (-2) 0 = (-8, 0) ∧
    residue 0 0 0 0 2 0 0 0 0 2 0 0 = (0, 0) := by
  norm_num [residue]

theorem pole_mismatch (b : ℝ) : ¬(1-b=2 ∧ b=0) := by
  rintro ⟨h1,h2⟩
  linarith

#print axioms first_integral
#print axioms conserved_stress
#print axioms dominant
#print axioms born_check
#print axioms poles
#print axioms pole_mismatch
end GramControls
