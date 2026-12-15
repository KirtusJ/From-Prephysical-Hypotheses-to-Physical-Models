import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Calculus.Deriv.Mul

namespace TimingInterpolation

/- Interpolation of a twice differentiable reading and a first-cell
bound for a nonzero initial slope. f, g, h are actual derivatives. -/
open Set
variable {f g h : ℝ → ℝ}

theorem subtract_quad (f g : ℝ → ℝ) (M x : ℝ) (hf : HasDerivAt f (g x) x) :
    HasDerivAt (fun y => f y - M/2*y*y) (g x-M*x) x := by
  have hy := hasDerivAt_id' x
  convert hf.sub (((hasDerivAt_const x (M/2)).mul hy).mul hy) using 1
  ring

theorem subtract_linear (g h : ℝ → ℝ) (M x : ℝ) (hg : HasDerivAt g (h x) x) :
    HasDerivAt (fun y => g y - M*y) (h x-M) x := by
  convert hg.sub ((hasDerivAt_const x M).mul (hasDerivAt_id' x)) using 1
  ring

theorem adjusted_concave {a b M : ℝ} (hf : ∀ x, HasDerivAt f (g x) x)
    (hg : ∀ x, HasDerivAt g (h x) x) (hh : ∀ x ∈ Icc a b, h x ≤ M) :
    ConcaveOn ℝ (Icc a b) (fun y => f y - M/2*y*y) := by
  have d₁ := fun x => subtract_quad f g M x (hf x)
  have d₂ := fun x => subtract_linear g h M x (hg x)
  have hd : deriv (fun y => f y - M/2*y*y) = fun y => g y - M*y :=
    funext fun x => (d₁ x).deriv
  apply concaveOn_of_deriv2_nonpos' (convex_Icc a b)
  · exact fun x _ => (d₁ x).differentiableAt.differentiableWithinAt
  · rw [hd]
    exact fun x _ => (d₂ x).differentiableAt.differentiableWithinAt
  · intro x hx
    change deriv (deriv (fun y => f y - M/2*y*y)) x ≤ 0
    rw [hd,(d₂ x).deriv]
    exact sub_nonpos.mpr (hh x hx)

theorem interpolation {a b M s : ℝ} (hab : a ≤ b) (hs : 0 ≤ s) (ht : s ≤ 1)
    (hM : 0 ≤ M) (hf : ∀ x, HasDerivAt f (g x) x)
    (hg : ∀ x, HasDerivAt g (h x) x) (hh : ∀ x ∈ Icc a b, h x ≤ M) :
    (1-s)*f a + s*f b - M*(b-a)^2/8 ≤ f ((1-s)*a+s*b) := by
  have c := (adjusted_concave hf hg hh).2
    (left_mem_Icc.mpr hab) (right_mem_Icc.mpr hab)
    (show 0 ≤ 1-s from sub_nonneg.mpr ht) hs (by ring)
  simp only [smul_eq_mul] at c
  have d := mul_nonneg hM (sq_nonneg ((b-a)*(2*s-1)))
  linarith only [c,d]

theorem cell {a b M s D : ℝ} (hab : a ≤ b) (hs : 0 ≤ s) (ht : s ≤ 1)
    (hM : 0 ≤ M) (hf : ∀ x, HasDerivAt f (g x) x)
    (hg : ∀ x, HasDerivAt g (h x) x) (hh : ∀ x ∈ Icc a b, h x ≤ M)
    (ha : D+M*(b-a)^2/8 ≤ f a) (hb : D+M*(b-a)^2/8 ≤ f b) :
    D ≤ f ((1-s)*a+s*b) := by
  have e := interpolation hab hs ht hM hf hg hh
  linarith only [e,mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr ht),
    mul_le_mul_of_nonneg_left hb hs]

theorem first_cell {a b M : ℝ} (hM : 0 ≤ M)
    (hf : ∀ x, HasDerivAt f (g x) x) (hg : ∀ x, HasDerivAt g (h x) x)
    (hh : ∀ x ∈ Icc a b, -M ≤ h x) (hs : M*(b-a) ≤ g a) :
    MonotoneOn f (Icc a b) := by
  have d := fun x => subtract_linear g h (-M) x (hg x)
  have hmono : MonotoneOn (fun y => g y - (-M)*y) (Icc a b) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc a b) ?_ ?_ ?_
    · exact fun x _ => (d x).continuousAt.continuousWithinAt
    · exact fun x _ => (d x).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [(d x).deriv]
      exact sub_nonneg.mpr (hh x (interior_subset hx))
  refine monotoneOn_of_deriv_nonneg (convex_Icc a b) ?_ ?_ ?_
  · exact fun x _ => (hf x).continuousAt.continuousWithinAt
  · exact fun x _ => (hf x).differentiableAt.differentiableWithinAt
  · intro x hx
    have h₁ : x ∈ Icc a b := interior_subset hx
    have h₂ := hmono (left_mem_Icc.mpr (h₁.1.trans h₁.2)) h₁ h₁.1
    change g a - (-M)*a ≤ g x - (-M)*x at h₂
    rw [(hf x).deriv]
    linarith only [hs,h₂,mul_le_mul_of_nonneg_left h₁.2 hM]

#print axioms subtract_quad
#print axioms subtract_linear
#print axioms adjusted_concave
#print axioms interpolation
#print axioms cell
#print axioms first_cell
end TimingInterpolation
