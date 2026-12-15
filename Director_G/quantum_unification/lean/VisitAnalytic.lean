import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Each ordered pair of nonoverlapping visits gives a product of
two endpoint differences times a gap propagator. On the closed
upper half-plane none can grow with the duration of a visit. -/
namespace VisitAnalytic

noncomputable def prop (z : ℂ) (u : ℝ) := Complex.exp (Complex.I*z*u)
noncomputable def rect (z : ℂ) (a b g : ℝ) :=
  -(prop z g * (1 - prop z a) * (1 - prop z b))

theorem bounded (z : ℂ) (hz : 0 ≤ z.im) {u : ℝ} (hu : 0 ≤ u) : ‖prop z u‖ ≤ 1 := by
  unfold prop
  rw [Complex.norm_exp, Real.exp_le_one_iff]
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re,
    Complex.I_im, zero_mul, one_mul, zero_sub, mul_zero, sub_zero, neg_mul]
  exact neg_nonpos.mpr (mul_nonneg hz hu)

theorem rectangle (z : ℂ) (hz : 0 ≤ z.im) {a b g : ℝ} (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hg : 0 ≤ g) : ‖rect z a b g‖ ≤ 4 := by
  have e : ∀ t : ℝ, 0 ≤ t → ‖1 - prop z t‖ ≤ 2 := by
    intro t ht
    exact (norm_sub_le _ _).trans (by rw [norm_one]; linarith [bounded z hz ht])
  unfold rect
  rw [norm_neg, norm_mul, norm_mul]
  calc
    _ ≤ (1 : ℝ) * 2 * 2 := by
      exact mul_le_mul (mul_le_mul (bounded z hz hg) (e a ha) (norm_nonneg _) zero_le_one)
        (e b hb) (norm_nonneg _) (by norm_num)
    _ = 4 := by norm_num

theorem vertical (u t : ℝ) :
    prop (Complex.I*t) u = (↑(Real.exp (-t*u)) : ℂ) := by
  unfold prop
  rw [Complex.ofReal_exp, ← mul_assoc, Complex.I_mul_I]
  push_cast
  ring_nf

theorem realOnRay (a b g t : ℝ) : (rect (Complex.I*t) a b g).im = 0 := by
  unfold rect
  simp only [vertical, Complex.neg_im, Complex.mul_im, Complex.ofReal_im,
    Complex.sub_im, Complex.one_im, zero_mul, mul_zero, zero_add, sub_zero, neg_zero]

-- For real times this factorization equals the oriented four-endpoint sum.
theorem endpoints (z : ℂ) (a b g : ℝ) :
    rect z a b g = prop z (a+g)+prop z (g+b)-prop z g-prop z (a+g+b) := by
  unfold rect prop
  simp only [Complex.ofReal_add, mul_add, Complex.exp_add]
  ring

theorem uncertainty {q c e l h : ℝ} (hl : 0 ≤ l) (hh : 0 ≤ h)
    (lo : |l*c-q| ≤ e) (hi : |h*c-q| ≤ e) :
    |(h-l)*q| ≤ (h+l)*e := by
  calc
    _ = |l*(h*c-q)-h*(l*c-q)| := by congr 1; ring
    _ ≤ |l*(h*c-q)|+|h*(l*c-q)| := abs_sub _ _
    _ ≤ (h+l)*e := by
      rw [abs_mul,abs_mul,abs_of_nonneg hl,abs_of_nonneg hh,add_mul,add_comm]
      exact add_le_add (mul_le_mul_of_nonneg_left lo hh) (mul_le_mul_of_nonneg_left hi hl)

#print axioms bounded
#print axioms rectangle
#print axioms vertical
#print axioms realOnRay
#print axioms endpoints
#print axioms uncertainty
end VisitAnalytic
