import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Bounds for a radial free-field covariance. p = P(x) is twice the
rescaled momentum variance, q = Q(x) the position variance. Inputs
are the real tail estimates obtained by integrating the window.
No claim here about the Fourier support of a window. -/
namespace NoiseRange
variable {x p q a b c p₀ b₁ : ℝ}

theorem small (hp : p₀ ≤ p) (hp₀ : 0 ≤ p₀) (hc : 0 ≤ c)
    (hb : b₁ ≤ b) (hb₁ : 0 ≤ b₁) (hq : c*b ≤ q)
    (choose : 1 ≤ c*(p₀*b₁)) : 1 ≤ p*q := by
  rw [mul_left_comm] at choose
  exact choose.trans (mul_le_mul hp
    ((mul_le_mul_of_nonneg_left hb hc).trans hq)
    (mul_nonneg hc hb₁) (hp₀.trans hp))

theorem large (hx : 1 ≤ x) (hp : x ≤ p) (ha : 0 ≤ a)
    (hb : x*a ≤ b) (hc : 2 ≤ c)
    (eq : x*q=1-2*a+c*x*b) : 1 ≤ p*q := by
  have hb' : a ≤ b := le_trans (by simpa using
    (mul_le_mul_of_nonneg_right hx ha)) hb
  have f : (2:ℝ) ≤ c*x := by nlinarith
  have g : 2*a ≤ c*x*b :=
    mul_le_mul f hb' ha (by linarith)
  have one : 1 ≤ x*q := by linarith
  have hq : 0 ≤ q := by
    by_contra! hn
    have z := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ x by linarith) hn.le
    linarith
  exact one.trans (mul_le_mul_of_nonneg_right hp hq)

theorem cost (hp : 0 < p) (h : 1 ≤ p*q) :
    0 ≤ p + x^2*q - 2*x := by
  have g := mul_le_mul_of_nonneg_left h (sq_nonneg x)
  apply nonneg_of_mul_nonneg_right _ hp
  nlinarith [sq_nonneg (p-x)]

/-- Test the trace contraction against an arbitrary real part of
the anomalous covariance. It cancels between opposite wave vectors. -/
theorem trace (n m ω u : ℝ) :
    (ω/2)*(2*n*u-2*m) + (ω/2)*(2*n*u+2*m) = 2*ω*n*u := by ring

theorem closeEdge {d r e h : ℝ} (vac : d*r^4 ≤ -h)
    (localBound : e*r^4 < h) (excess : p ≤ d+e) :
    p < 0 := by
  have hp : p*r^4 ≤ (d+e)*r^4 :=
    mul_le_mul_of_nonneg_right excess (by positivity)
  by_contra! hn
  have h0 : 0 ≤ p*r^4 := mul_nonneg hn (by positivity)
  linarith

#print axioms small
#print axioms large
#print axioms cost
#print axioms trace
#print axioms closeEdge
end NoiseRange
