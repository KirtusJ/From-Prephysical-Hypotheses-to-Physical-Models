import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two-state echo with fixed first-order stochastic matrices. The outward
transition sends 0 and 1 to the rare midpoint with probabilities x and y.
The return sends the common and rare midpoints to 0 with probabilities u
and v. Calibration uses an initially fair bit and requires a fair final bit.
-/
namespace TwoStateMarkovEcho

structure Calibrated (ε x y u v : ℝ) : Prop where
  error_nonneg : 0 ≤ ε
  error_le_half : ε ≤ 1/2
  hx : 0 ≤ x ∧ x ≤ 1
  hy : 0 ≤ y ∧ y ≤ 1
  hu : 0 ≤ u ∧ u ≤ 1
  hv : 0 ≤ v ∧ v ≤ 1
  outward : x + y = 2*ε
  returning : (1-ε)*u + ε*v = 1/2

def imbalance (p : ℝ) := 2*p - 1
def rare (p x y : ℝ) := p*x + (1-p)*y
def finalZero (p x y u v : ℝ) := (1-rare p x y)*u + rare p x y*v

/-- Factorization is valid on the whole real line. Physical priors have 0 ≤ p ≤ 1. -/
theorem echo_factor {ε x y u v : ℝ} (h : Calibrated ε x y u v) (p : ℝ) :
    imbalance (finalZero p x y u v) = ((x-y)*(v-u))*imbalance p := by
  have outward : 2*(rare p x y - ε) = (x-y)*imbalance p := by
    unfold rare imbalance
    nlinarith only [h.outward]
  calc
    imbalance (finalZero p x y u v) = 2*(rare p x y - ε)*(v-u) := by
      unfold imbalance finalZero
      nlinarith only [h.returning]
    _ = ((x-y)*(v-u))*imbalance p := by rw [outward]; ring

theorem coefficient_bound {ε x y u v : ℝ} (h : Calibrated ε x y u v) :
    (1-ε)*|(x-y)*(v-u)| ≤ ε := by
  have denom : 0 ≤ 1-ε := by linarith [h.error_le_half]
  have diff : |x-y| ≤ 2*ε := abs_le.mpr
    ⟨by linarith [h.hx.1,h.outward], by linarith [h.hy.1,h.outward]⟩
  have centered : (1-ε)*(v-u) = v-1/2 := by nlinarith only [h.returning]
  have cap : |v-1/2| ≤ 1/2 := abs_le.mpr
    ⟨by linarith [h.hv.1], by linarith [h.hv.2]⟩
  calc
    (1-ε)*|(x-y)*(v-u)| = |x-y| * |(1-ε)*(v-u)| := by
      rw [abs_mul, abs_mul, abs_of_nonneg denom]; ring
    _ = |x-y| * |v-1/2| := by rw [centered]
    _ ≤ (2*ε)*(1/2) := mul_le_mul diff cap (abs_nonneg _) (by linarith [h.error_nonneg])
    _ = ε := by ring

theorem echo_bound {ε x y u v : ℝ} (h : Calibrated ε x y u v) (p : ℝ) :
    |imbalance (finalZero p x y u v)| ≤ (ε/(1-ε))*|imbalance p| := by
  have denom : 0 < 1-ε := by linarith [h.error_le_half]
  have hc : |(x-y)*(v-u)| ≤ ε/(1-ε) :=
    (le_div_iff₀ denom).mpr (by simpa [mul_comm] using coefficient_bound h)
  rw [echo_factor h, abs_mul]
  exact mul_le_mul_of_nonneg_right hc (abs_nonneg _)

theorem zero_error_fair_return {x y u v : ℝ} (h : Calibrated 0 x y u v) (p : ℝ) :
    finalZero p x y u v = 1/2 := by
  have hz : |imbalance (finalZero p x y u v)| ≤ 0 := by simpa using echo_bound h p
  have hd := abs_nonpos_iff.mp hz
  unfold imbalance at hd
  linarith

/-- At every allowed error, one calibrated strategy attains the coefficient.
In particular, sharpness does not require taking a limit of transition matrices. -/
theorem attainable (ε : ℝ) (h0 : 0 ≤ ε) (hhalf : ε ≤ 1/2) :
    ∃ x y u v : ℝ, Calibrated ε x y u v ∧ (x-y)*(v-u) = ε/(1-ε) := by
  have den : 0 < 1-ε := by linarith
  let u := (1/2-ε)/(1-ε)
  have hu : 0 ≤ u := div_nonneg (by linarith) den.le
  have hu' : u ≤ 1 := (div_le_one den).mpr (by linarith)
  have hcancel : u*(1-ε) = 1/2-ε := div_mul_cancel₀ _ den.ne'
  refine ⟨2*ε,0,u,1,?_,?_⟩
  · exact ⟨h0,hhalf,⟨by linarith,by linarith⟩,⟨by norm_num,by norm_num⟩,
           ⟨hu,hu'⟩,⟨by norm_num,by norm_num⟩,by ring,by nlinarith only [hcancel]⟩
  · apply (eq_div_iff den.ne').mpr
    nlinarith only [congrArg (fun a : ℝ => (2*ε)*a) hcancel]

end TwoStateMarkovEcho
