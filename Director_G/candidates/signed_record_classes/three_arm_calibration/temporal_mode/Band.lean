import Mathlib

/-! Once the common real-mode bound is known, only two response
    eigenvalues enter the extremal score. Mode indices below the top
    can be any finite type. The integral extension is analytic. -/
namespace Band
open Finset

theorem topTwo {ι : Type*} [Fintype ι] (w e : ι → ℝ)
    (a b x f : ℝ) (he : ∀ i, e i ≤ b) (hn : ∀ i, 0 ≤ w i)
    (h : b ≤ a) (hx : x ≤ f) (hw : x + ∑ i, w i = 1) :
    a*x + ∑ i, e i*w i ≤ a*f+b*(1-f) := by
  have hh := sum_le_sum (s := univ) fun i _ => mul_le_mul_of_nonneg_right (he i) (hn i)
  rw [← mul_sum] at hh
  linarith only [hh, mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hx),
    congrArg (fun z : ℝ => b*z) hw]

/-- The two eigenvectors can be occupied by opposite and common
    components in one label, with weights 3/4 and 1/4. -/
theorem realize (a b r : ℝ) (hr : r^2=3) :
    let x := r/2
    let y : ℝ := 1/2
    x^2+y^2=1 ∧ (-x)^2+y^2=1 ∧ x*(-x)+y*y= -(1/2) ∧
      a*x^2+b*y^2 = (3*a+b)/4 := by
  dsimp
  refine ⟨by linarith, by linarith, by linarith, ?_⟩
  linarith only [congrArg (fun z : ℝ => a*z) hr]

/-- A unit-trace band, with half-width normalized to 1/2
    in cycles per pulse. c is an upper bound for the top eigenvalue. -/
theorem coarse (a b c f : ℝ) (hs : a+b ≤ 1) (ha : a ≤ c)
    (h : 1/2 ≤ f) (h' : f ≤ 1) :
    a*f + b*(1-f) ≤ (1-f)+(2*f-1)*c := by
  linarith only [mul_le_mul_of_nonneg_right hs (sub_nonneg.mpr h'),
    mul_le_mul_of_nonneg_right ha (show 0 ≤ 2*f-1 by linarith)]

theorem budget (p q signed steady : ℝ)
    (hp : p ≤ 66211/100000) (hq : 72905/100000 ≤ q)
    (hs : signed ≤ p + (1-p)/50) (ht : 49*q/50 ≤ steady) :
    signed + 45/1000 < steady := by linarith

#print axioms topTwo
#print axioms realize
#print axioms coarse
#print axioms budget
end Band
