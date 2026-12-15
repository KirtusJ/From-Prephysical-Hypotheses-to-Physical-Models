import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Data.Nat.Choose.Sum

namespace CylFilter

/- Timing filter acting on the auxiliary energy coordinate. -/
open Real Filter Topology
open scoped BigOperators

theorem phase (x : ℝ) :
    ((1-cos (2*x))/2)^2+(sin (2*x)/2)^2 = sin x ^ 2 := by
  have h := sin_sq_add_cos_sq (2*x)
  rw [cos_two_mul] at h ⊢
  nlinarith [sin_sq_add_cos_sq x]

theorem diff (x : ℝ) (k : ℕ) :
    (((1-cos (2*x))/2)^2+(sin (2*x)/2)^2)^k = sin x ^ (2*k) := by
  rw [phase,pow_mul]

theorem product (x : ℝ) (k : ℕ) :
    ∑ j ∈ Finset.range (k+1), (sin x ^ 2)^j * (cos x ^ 2)^(k-j) * (k.choose j : ℝ) = 1 := by
  rw [← add_pow,sin_sq_add_cos_sq,one_pow]

theorem bound (u : ℝ) (hu : 0<u) (k : ℕ) :
    sin (π*u) ^ (2*k) / u^(2*k) ≤ π^(2*k) := by
  rw [← div_pow, ← Even.pow_abs (by exact even_two_mul k)]
  apply pow_le_pow_left₀ (abs_nonneg _)
  rw [abs_div,abs_of_pos hu,div_le_iff₀ hu]
  exact abs_sin_le_abs.trans_eq (abs_of_pos (mul_pos pi_pos hu))

theorem limit (u : ℕ → ℝ) (h : Tendsto u atTop (𝓝 0))
    (hp : ∀ i, 0 < u i) (k : ℕ) :
    Tendsto (fun i => sin (π*u i) ^ (2*k) / (u i)^(2*k)) atTop (𝓝 (π^(2*k))) := by
  have h1 : Tendsto (fun i => π*u i) atTop (𝓝[≠] 0) := by
    refine tendsto_inf.mpr ⟨by simpa using h.const_mul π, ?_⟩
    exact tendsto_principal.mpr (Eventually.of_forall (fun i => (mul_pos pi_pos (hp i)).ne'))
  have h2 : Tendsto (fun i => sin (π*u i)/(π*u i)) atTop (𝓝 1) := by
    have hh := (hasDerivAt_sin 0).tendsto_slope_zero.comp h1
    simpa only [Function.comp_def,zero_add,sin_zero,sub_zero,cos_zero,smul_eq_mul,
      div_eq_mul_inv,mul_comm] using hh
  have h3 := (h2.mul_const π).pow (2*k)
  rw [one_mul] at h3
  refine h3.congr (fun i => ?_)
  change (sin (π*u i)/(π*u i)*π)^(2*k) = _
  rw [← div_pow]
  congr 1
  field_simp [pi_pos.ne',(hp i).ne']
  ring

theorem vanish (k : ℕ) (hk : k ≠ 0) : sin (π*1)^(2*k)=0 := by
  simp [hk]

theorem positive (u : ℝ) (h : 0<u) (g : u<1) (k : ℕ) :
    0<sin (π*u)^(2*k) :=
  pow_pos (sin_pos_of_pos_of_lt_pi (mul_pos pi_pos h)
    (by simpa using mul_lt_mul_of_pos_left g pi_pos)) _

#print axioms phase
#print axioms diff
#print axioms product
#print axioms bound
#print axioms limit
#print axioms vanish
#print axioms positive
end CylFilter
