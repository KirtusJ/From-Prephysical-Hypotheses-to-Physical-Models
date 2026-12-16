import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic

namespace RootLift

/-! Arithmetic for integral root pairings. Face selection from the Gram
enumeration and its geometric interpretation are separate obligations. -/

theorem even_saturation (h D e : ℤ) (hh : 1 ≤ h) (hp : 0 < e)
    (de : D = h^2 * (2*e)) (hd : D ≤ 6) :
    h = 1 := by
  by_contra ne
  have hh' : h ≥ 2 := by omega
  have he : 1 ≤ e := by omega
  nlinarith [mul_le_mul_of_nonneg_left he (sq_nonneg h)]

theorem lift68 (i j k : ℤ)
    (c1 : 2*j-7*k ≤ 8) (c2 : 2*i-9*j+24*k ≤ 10) (c3 : -6*i+j+21*k ≤ 7) :
    k ≤ 68 ∧ k ≠ 67 ∧ k ≠ 65 ∧ (k = 68 → i = 278 ∧ j = 242) ∧
    (k%2=1 → k ≤ 63) := by
  have up : 2*k ≤ 141 := by linarith
  have mid : 93*k - 37 ≤ 26*j := by linarith
  by_cases hs : k ≤ 64
  · omega
  have hk' : k=65 ∨ k=66 ∨ k=67 ∨ k=68 ∨ k=69 ∨ k=70 := by omega
  rcases hk' with hx|hx|hx|hx|hx|hx <;> subst k <;> omega

theorem lift67 (i j k : ℤ)
    (c1 : i+j-11*k ≤ 11) (c2 : -4*i-6*j+56*k ≤ 6) (c3 : -7*i-3*j+57*k ≤ 7) :
    j-4*k ≤ 67 ∧ (j-4*k = 67 → i = 266 ∧ j = 251 ∧ k = 46) ∧
    (i%2=1 → j%2=1 → k%2=1 → j-4*k ≤ 65) := by
  have up : 2*(j-4*k) ≤ 134 := by linarith
  have eq : j-4*k=67 → i = 266 ∧ j = 251 ∧ k = 46 := by
    intro e
    have u : i+j-11*k = 11 := by linarith
    have v : -4*i-6*j+56*k = 6 := by linarith
    have w : -7*i-3*j+57*k = 7 := by linarith
    exact ⟨by linarith,by linarith,by linarith⟩
  omega

theorem third_column (U C p q r H : ℝ)
    (h : 0 ≤ C-p+U) (qr : q ≤ r)
    (h₁ : U ≤ 2*H*(C+U-p))
    (h₂ : (p+q)/2 + H*(r-q) ≤ C) :
    U*r ≤ (2*C-p)*U+(2*C-p-q)*(C-p) := by
  have t := mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr qr)
  have s := mul_le_mul_of_nonneg_left h₂ h
  linear_combination t + 2*s

theorem pairing_thresholds (d v : ℤ) (cb : v^2 ≤ 2*d) :
    (66 ≤ v → 2178 ≤ d) ∧ (62 ≤ v → 1922 ≤ d) := by
  constructor <;> intro h <;> nlinarith

theorem primal_square (p q r a b c i j k : ℤ) :
    let m := p*q-a^2
    let δ := m*r+2*a*b*c-p*c^2-q*b^2
    p*m*(p*i^2+q*j^2+r*k^2+2*(a*i*j+b*i*k+c*j*k)) =
      m*(p*i+a*j+b*k)^2+(m*j+(p*c-a*b)*k)^2+p*δ*k^2 := by
  dsimp
  ring

theorem dual_square (p q r a b c x y z : ℤ) :
    let m := p*q-a^2
    let δ := m*r+2*a*b*c-p*c^2-q*b^2
    let N := (q*r-c^2)*x^2+(p*r-b^2)*y^2+m*z^2+
      2*((b*c-a*r)*x*y+(a*c-b*q)*x*z+(a*b-c*p)*y*z)
    m*N = δ*(q*x^2-2*a*x*y+p*y^2) +
      (m*z-(q*b-a*c)*x-(p*c-a*b)*y)^2 := by
  dsimp
  ring

theorem dual_bound (q₁ q₂ q₃ z r₁ r₂ r₃ m T : ℤ)
    (a : 0 ≤ r₁) (b : 0 ≤ r₂) (c : 0 ≤ r₃)
    (hm : 0 < m)
    (h : m*z = r₁*q₁+r₂*q₂+r₃*q₃)
    (c₁ c₂ c₃ : ℤ)
    (l₁ : q₁ ≤ c₁) (l₂ : q₂ ≤ c₂) (l₃ : q₃ ≤ c₃)
    (cut : r₁*c₁+r₂*c₂+r₃*c₃ < m*(T+1)) : z ≤ T := by
  by_contra! hx
  have x : m*(T+1) ≤ m*z := mul_le_mul_of_nonneg_left (by omega) hm.le
  nlinarith [mul_le_mul_of_nonneg_left l₁ a,
    mul_le_mul_of_nonneg_left l₂ b, mul_le_mul_of_nonneg_left l₃ c]

theorem exception_parity (q : ℤ) (h : q = 66 ∨ q = 68) :
    (1-q)%2=1 ∧ (-3-q)%2=1 := by omega

#print axioms even_saturation
#print axioms lift68
#print axioms lift67
#print axioms third_column
#print axioms pairing_thresholds
#print axioms primal_square
#print axioms dual_square
#print axioms dual_bound
#print axioms exception_parity

end RootLift
