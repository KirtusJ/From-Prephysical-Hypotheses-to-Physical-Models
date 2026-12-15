import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- Logarithmic budget for the quantitative pure-state insertion.
x = log₂ ⟨k⟩, M ≥ 1. The power parameter p is derivative order plus
one. Use integer q = floor(x/(4M)) in the quotient estimate.
Analytic bounds on kernels and the packing are not axioms of this file. -/
namespace WindowGrowth
variable {M x p q t A n h J c P : ℝ}

theorem smallProfile (hM : 0 < M) :
    t*x - x^2/(16*M) ≤ 4*M*t^2 := by
  rw [sub_le_comm,le_div_iff₀ (by positivity)]
  nlinarith only [sq_nonneg (x-8*M*t)]

theorem divisor (hM : 0 < M) :
    (t+1)*x-x^2/(16*M) ≤ 4*M*(t+1)^2 :=
  smallProfile hM

theorem floorUpper (hM : 0 < M) (hq : 0 ≤ q) (lo : 4*M*q ≤ x) :
    2*M*q^2 ≤ x^2/(8*M) := by
  rw [le_div_iff₀ (by positivity)]
  have g := mul_nonneg (sub_nonneg.mpr lo)
    (show 0 ≤ x + 4*M*q by
      have u := mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 4) hM.le) hq
      linarith)
  nlinarith only [g]

theorem floorLower (hM : 0 < M) (hx : 0 ≤ x) (hi : x ≤ 4*M*(q+1)) :
    x^2/(4*M) ≤ (q+1)*x := by
  rw [div_le_iff₀ (by positivity)]
  linarith only [mul_le_mul_of_nonneg_right hi hx]

theorem quotient (hM : 0 < M) (hx : 0 ≤ x) (hp : 1 ≤ p) (ht : 0 ≤ t)
    (hq : 0 ≤ q) (lo : 4*M*q ≤ x) (hi : x ≤ 4*M*(q+1)) :
    M*(p+q)^2+(t-q)*x+x^2/(16*M) ≤ 6*M*(p+t)^2 := by
  have u := floorUpper hM hq lo
  have l := floorLower hM hx hi
  have d := divisor (t:=t) (x:=x) hM
  have aux : M*(p+q)^2+(t-q)*x+x^2/(16*M) ≤ 2*M*p^2+4*M*(t+1)^2 := by
    have a : x^2/(8*M) = 2*(x^2/(16*M)) := by field_simp; ring
    have b : x^2/(4*M) = 4*(x^2/(16*M)) := by field_simp; ring
    linarith only [u,l,d,a,b,mul_nonneg hM.le (sq_nonneg (p-q))]
  apply aux.trans
  have w : 0 ≤ p := by linarith
  have y := mul_nonneg ht (show 0 ≤ 2*p+t by positivity)
  have z := mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ 2*t+p+1 by positivity)
  nlinarith only [mul_nonneg hM.le y,mul_nonneg hM.le z]

/-- Affine derivative loss is a constant factor on the squared index. -/
theorem growth {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hp : 1 ≤ p) :
    (a*p+b)^2 ≤ ((a+b)*p)^2 := by
  have v : 0 ≤ p := by linarith
  have l : a*p+b ≤ (a+b)*p := by nlinarith
  have w : 0 ≤ a*p+b := by positivity
  nlinarith

/-- Take the new scale before iterating. The loss is absorbed at
every depth, with a fixed A chosen at the beginning. -/
theorem close (hc : 0 ≤ c) (ha : 2*c ≤ A) (hh : 0 ≤ h)
    (hj : 0 ≤ J) (budget : A*(n+h) ≤ J) :
    c*(J+A*(n+h)) ≤ A*(J+10+h) := by
  have aa : 0 ≤ A := by linarith
  linarith only [mul_le_mul_of_nonneg_left budget hc,
    mul_le_mul_of_nonneg_right ha hj,mul_nonneg aa hh,aa]

theorem scale (hs : P*(n+h) ≤ 3*J) (hp : 3*A ≤ P)
    (hnh : 0 ≤ n+h) : A*(n+h) ≤ J := by
  linarith only [hs,mul_le_mul_of_nonneg_right hp hnh]

theorem price (hp : 4*c*A+9 ≤ P) (hnh : 1 ≤ n+h) :
    c*A*(n+h) - (P*(n+h)-1)/4 ≤ -2*(n+h) := by
  linarith only [hnh,mul_le_mul_of_nonneg_right hp (by linarith : 0 ≤ n+h)]

#print axioms smallProfile
#print axioms divisor
#print axioms floorUpper
#print axioms floorLower
#print axioms quotient
#print axioms growth
#print axioms close
#print axioms scale
#print axioms price
end WindowGrowth
