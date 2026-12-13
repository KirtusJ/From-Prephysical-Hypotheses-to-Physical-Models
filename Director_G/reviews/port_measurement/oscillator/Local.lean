import Mathlib

namespace FourPairs
open Finset

def sign (a : Bool) : ℝ := if a then 1 else -1

def score (a b c d : Bool) : ℝ :=
  sign a * (sign c + sign d) + sign b * (sign c - sign d)

theorem vertices (a b c d : Bool) : score a b c d ≤ 2 := by
  cases a <;> cases b <;> cases c <;> cases d <;> norm_num [score, sign]

theorem localAverage {ι : Type} (s : Finset ι) (w : ι → ℝ)
    (a b c d : ι → Bool) (hw : ∀ i ∈ s, 0 ≤ w i) (hn : ∑ i ∈ s, w i = 1) :
    ∑ i ∈ s, w i * score (a i) (b i) (c i) (d i) ≤ 2 := by
  calc
    _ ≤ ∑ i ∈ s, w i * 2 := sum_le_sum fun i h =>
      mul_le_mul_of_nonneg_left (vertices _ _ _ _) (hw i h)
    _ = 2 := by rw [← sum_mul, hn, one_mul]

theorem fraction (C L R e : ℝ) (h : C = (1-e)*L + e*R)
    (hl : L ≤ 2) (hr : R ≤ 4) (h0 : 0 ≤ e) (h1 : e ≤ 1) :
    (C-2)/2 ≤ e := by
  nlinarith [mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr h1),
             mul_le_mul_of_nonneg_left hr h0]

theorem link (a b c d : ℝ) :
    (a+b)+(c+d)+(a-b)-(c-d) = 2*(a+d) := by ring

theorem binning (x : ℝ) (hx : |x| ≤ 1) : |x*(3-x^2)/2| ≤ 1 := by
  obtain ⟨a,b⟩ := abs_le.mp hx
  apply abs_le.mpr
  constructor
  · nlinarith [mul_nonneg (sq_nonneg (x+1)) (show 0 ≤ 2-x by linarith)]
  · nlinarith [mul_nonneg (sq_nonneg (x-1)) (show 0 ≤ 2+x by linarith)]

theorem axis (b r t c s z : ℝ) (hb : 0 ≤ b) (hr : 0 ≤ r)
    (ht : 0 ≤ c) (htc : c ≤ t) (hs : 0 ≤ s) (hn : c^2+s^2 = 1)
    (hz : z^2 ≤ (1-t^2)*r^2) : c*b-s*r ≤ t*b+z := by
  have q : z^2 ≤ (s*r)^2 := by
    have e : 1-t^2 ≤ s^2 := by nlinarith
    rw [mul_pow]
    exact le_trans hz (mul_le_mul_of_nonneg_right e (sq_nonneg r))
  have hz' : -(s*r) ≤ z := by nlinarith [mul_nonneg hs hr]
  nlinarith [mul_le_mul_of_nonneg_right htc hb]

theorem errorBudget (u v r a b d : ℝ) (hu : |u-a| ≤ d)
    (hv : |v-b| ≤ d) (h : r ≤ a + b) : r - 2*d ≤ u+v := by
  linarith [(abs_le.mp hu).1, (abs_le.mp hv).1]

#print axioms localAverage
#print axioms fraction
#print axioms link
#print axioms binning
#print axioms axis
#print axioms errorBudget
end FourPairs
