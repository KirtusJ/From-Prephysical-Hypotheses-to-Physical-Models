import Mathlib

namespace Arrival

/-- The joint bin for a correct answer and cursor return. -/
noncomputable def good (p C : ℝ) := p^2 + (1-p)^2/2 + 2*C*p*(1-p)

noncomputable def sim5 (a b c d e f p : ℝ) :=
    a*(1-p)^5 + 5*b*p*(1-p)^4 + 10*c*p^2*(1-p)^3 +
      10*d*p^3*(1-p)^2 + 5*e*p^4*(1-p) + f*p^5

noncomputable def witness (f : ℝ → ℝ) :=
    9757/4095 * f 0 - 2053/396 * f (1/10) + 18064/3003 * f (7/20)
    - 11056/3003 * f (13/20) + 1037/396 * f (9/10) - 4712/4095 * f 1

theorem projection (a b c d e f : ℝ) : witness (sim5 a b c d e f) = c := by
  unfold witness sim5
  ring

theorem negative : witness (fun p => good p (-1/2)) = -1/20 := by
  norm_num [witness,good]

/-- A common uniform error on these six settings has a positive floor. -/
theorem error_floor (a b c d e f err : ℝ) (hc : 0 ≤ c)
    (h : ∀ p ∈ ({0,1/10,7/20,13/20,9/10,1} : Finset ℝ),
      |sim5 a b c d e f p - good p (-1/2)| ≤ err) :
    3/1262 ≤ err := by
  have h0 := (abs_le.mp (h 0 (by simp))).2
  have h1 := (abs_le.mp (h (1/10) (by simp))).1
  have h2 := (abs_le.mp (h (7/20) (by simp))).2
  have h3 := (abs_le.mp (h (13/20) (by simp))).1
  have h4 := (abs_le.mp (h (9/10) (by simp))).2
  have h5 := (abs_le.mp (h 1 (by simp))).1
  have u := projection a b c d e f
  have v := negative
  unfold witness at u v
  linarith only [h0,h1,h2,h3,h4,h5,hc,u,v]

/-- Worst-case conditional joint mass for six flags is nonnegative.
    The integer gap between two and three is essential. -/
theorem six_conditional (j : ℕ) (hj : j ≤ 6) (C : ℝ) (hc : -(1/2) ≤ C) :
    0 ≤ (j:ℝ)*(j-1:ℝ) + (6-j:ℝ)*(5-j:ℝ)/2 + 2*C*j*(6-j:ℝ) := by
  have hgap : 0 ≤ ((j:ℝ)-2)*((j:ℝ)-3) := by
    interval_cases j <;> norm_num
  have hbound : (j:ℝ) ≤ 6 := by exact_mod_cast hj
  have hprod := mul_nonneg (show 0 ≤ 2*C+1 by linarith)
    (mul_nonneg (Nat.cast_nonneg (α:=ℝ) j) (sub_nonneg.mpr hbound))
  nlinarith

noncomputable def w6 (C j : ℝ) := (j*(j-1)+(6-j)*(5-j)/2+2*C*j*(6-j))/30

theorem six_exact (p C : ℝ) :
    w6 C 0*(1-p)^6 + 6*w6 C 1*p*(1-p)^5 + 15*w6 C 2*p^2*(1-p)^4 +
    20*w6 C 3*p^3*(1-p)^3 + 15*w6 C 4*p^4*(1-p)^2 +
    6*w6 C 5*p^5*(1-p) + w6 C 6*p^6 = good p C := by
  unfold good w6
  ring

/-- Return alone is sampled by three flags. -/
theorem three_return (p C : ℝ) :
    (1-p)^3 + (3*p*(1-p)^2 + 3*p^2*(1-p))*((1+2*C)/3) + p^3 =
      (1-p)^2 + p^2 + 2*C*p*(1-p) := by
  ring

theorem two_impossible (q : ℝ) (h : 0 ≤ q) :
    (1-(1/2:ℝ))^2 + 2*q*(1/2)*(1-1/2) + (1/2)^2 > 1/4 := by
  linarith

#print axioms three_return
#print axioms two_impossible
#print axioms projection
#print axioms error_floor
#print axioms six_conditional
#print axioms six_exact
end Arrival
