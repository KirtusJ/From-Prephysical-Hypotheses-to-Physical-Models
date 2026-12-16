import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace GaugeVacuum

/- U76. Local algebra of a tilted adjoint soft term. All quantities
   are real. Masses are in units of a positive gravitino mass.
   The ODE, the field content and the matching prescription are inputs. -/
open Real

theorem hidden_bilinear (w κ S : ℝ) (h : S = 1-3*κ) :
    -w-2+3*κ = -(w-1)-(2+S) := by
  linarith

theorem even_square (w S : ℝ) :
    (w-1)^2+S+(-w-1-S) = w*(w-3) := by ring

theorem odd_square (w S : ℝ) :
    (w-1)^2+S-(-w-1-S) = w*(w-1)+2*(1+S) := by ring

theorem both_heavy {w S : ℝ} (hs : -2 ≤ S)
    (hw : w ≤ -4 ∨ 4 ≤ w) :
    0 < (w-1)^2+S+(-w-1-S) ∧ 0 < (w-1)^2+S-(-w-1-S) := by
  rw [even_square, odd_square]
  rcases hw with h|h <;> constructor <;> nlinarith

theorem orbit_pair (S v : ℝ) (hs : -2 ≤ S) (hv : 2 < v) :
    (0-1:ℝ)^2+S+(0-1-S) = 0 ∧
      0 < (0-1:ℝ)^2+S-(0-1-S)+v := by
  constructor <;> linarith

theorem higgs_identity (u d b x y : ℝ) :
    u * (u*x^2+2*b*x*y+d*y^2) = (u*x+b*y)^2+(u*d-b^2)*y^2 := by ring

theorem higgs_positive {u d b x y : ℝ} (hu : 0 < u) (hd : 0 < u*d-b^2)
    (h : x ≠ 0 ∨ y ≠ 0) : 0 < u*x^2+2*b*x*y+d*y^2 := by
  apply pos_of_mul_pos_right _ hu.le
  rw [higgs_identity]
  by_cases hy : y = 0
  · have hx := h.resolve_right (not_not.mpr hy)
    subst y
    simp only [mul_zero, add_zero, zero_pow (by decide : 2 ≠ 0)]
    exact sq_pos_of_ne_zero (mul_ne_zero hu.ne' hx)
  exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hd (sq_pos_of_ne_zero hy))

def adj (e a : ℝ) : ℝ := e * (a-2)
noncomputable def shift (e a : ℝ) : ℝ :=
  2 * adj e a / (1+3*e + √((1+3*e)^2+4*e*adj e a))

theorem radicand {e a : ℝ} (he : 0 ≤ e) (ha : 0 ≤ a) :
    1 ≤ (1+3*e)^2+4*e*adj e a := by
  unfold adj
  nlinarith [mul_nonneg (sq_nonneg e) ha]

theorem sqrt_floor {e a : ℝ} (he : 0 ≤ e) (ha : 0 ≤ a) :
    1 ≤ √((1+3*e)^2+4*e*adj e a) := by
  simpa using Real.sqrt_le_sqrt (radicand he ha)

theorem regular_stationarity {e a : ℝ} (he : 0 ≤ e) (ha : 0 ≤ a) :
    e*(1+shift e a)^2+(1+e)*(1+shift e a) = 1+e*a := by
  have h := sqrt_floor he ha
  have d : 0 < 1+3*e+√((1+3*e)^2+4*e*adj e a) := by linarith
  have p := Real.sq_sqrt (show 0 ≤ (1+3*e)^2+4*e*adj e a by
    linarith [radicand he ha])
  set t := √((1+3*e)^2+4*e*adj e a)
  set k := 1+3*e+t
  have E : shift e a * k = 2 * adj e a := div_mul_cancel₀ _ d.ne'
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show
    (e*(1+shift e a)^2+(1+e)*(1+shift e a)-(1+e*a))*k^2 = 0 from ?_)).resolve_right
      (pow_ne_zero 2 d.ne')
  calc
    _ = e*(shift e a * k)^2+(1+3*e)*(shift e a * k)*k-adj e a*k^2 := by
      rw [adj]
      ring
    _ = 0 := by
      rw [E]
      unfold k
      linear_combination -(adj e a)*p

theorem shift_control {e a : ℝ} (he : 0 ≤ e) (ha : 0 ≤ a) :
    |shift e a| ≤ e * |a-2| := by
  have h := sqrt_floor he ha
  have d : 2 ≤ 1+3*e+√((1+3*e)^2+4*e*adj e a) := by linarith
  have dd : 0 < 1+3*e+√((1+3*e)^2+4*e*adj e a) := by linarith
  unfold shift
  rw [abs_div, abs_of_pos dd, div_le_iff₀ dd, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)]
  have w : |adj e a| = e * |a-2| := by rw [adj, abs_mul, abs_of_nonneg he]
  rw [w, mul_comm (2:ℝ)]
  exact mul_le_mul_of_nonneg_left d (mul_nonneg he (abs_nonneg (a-2)))

theorem regular_unique {p q e a : ℝ} (he : 0 ≤ e) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (h : e*p^2+(1+e)*p = 1+e*a) (g : e*q^2+(1+e)*q = 1+e*a) : p = q := by
  have eq : (p-q)*(e*(p+q)+1+e)=0 := by linear_combination h-g
  have hpos : 0 < e*(p+q)+1+e := by positivity
  exact sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_right hpos.ne')

theorem stationary_rescale (n e q a : ℝ) (hs : e*(n+q) = 1)
    (hq : e*q^2+(1+e)*q = 1+e*a) : n*(q-1)+2*q^2 = a := by
  linear_combination (n+q)*hq - (q^2+q-a)*hs

theorem unit_at_input (n S : ℝ) : n*(1-1)+2*(1:ℝ)^2+S=(2+S)*1 := by ring

/- Cancellation, including a nonzero input bilinear. -/
theorem mass_reduction (n q r Z Zs c : ℝ) :
    Z*c+r*(n+Zs)-r*(n+q) = Z*c+r*(Zs-q) := by ring

theorem soft_reduction (n q r Z Zs b S T : ℝ)
    (h : n*(q-1)+2*q^2+T = (2+S)*Zs) :
    Z*b-r*(n+Zs)+r*(n+q)*q = Z*b+r*((1+S)*Zs-T-q^2) := by
  linear_combination r*h

theorem soft_defect (n q r Z Zs b S T : ℝ)
    (h : n*(q-1)+2*q^2+T = (2+S)*Zs) :
    Z*b+r*((1+S)*Zs-T)-(Z*b-r*(n+Zs)+r*(n+q)*q) = r*q^2 := by
  rw [soft_reduction n q r Z Zs b S T h]
  ring

/- Pole square P and static coefficient. K and V are fixed. -/
theorem kinetic_inversion (K d V P : ℝ)
    (hv : V ≠ 0) (hk : K-d/2 ≠ 0) (hp : P = 25*V^2/(K-d/2)) :
    1 / ((K-d/2)*P) = 1 / (25*V^2) ∧
    2 * (K-25*V^2/P) = d := by
  have he : P * (K-d/2) = 25*V^2 := (eq_div_iff hk).mp hp
  have hn : P ≠ 0 := by rw [hp]; exact div_ne_zero (by positivity) hk
  have hi : 25*V^2/P = K-d/2 := (div_eq_iff hn).mpr (by rw [mul_comm (K-d/2) P]; exact he.symm)
  rw [hi, mul_comm (K-d/2) P, he]
  exact ⟨rfl, by ring⟩

/- A spectral cap in Rayleigh form. No lower spectral cap is used. -/
def boundedAbove (u d b c : ℝ) : Prop :=
  ∀ x y : ℝ, (u+c^2)*x^2+2*b*x*y+(d+c^2)*y^2 ≤ 36/25*(x^2+y^2)

theorem bilinear_bound {u d b c : ℝ} (hu : 16/25 ≤ u) (hd : 16/25 ≤ d)
    (hc : 1/4 ≤ c^2) (hm : boundedAbove u d b c) :
    |b| ≤ 11/20 ∧ c^2 ≤ 4/5 := by
  have hp := hm 1 1
  have hn := hm 1 (-1)
  exact ⟨abs_le.mpr ⟨by linarith, by linarith⟩, by linarith⟩

theorem bilinear_equality {u d b c : ℝ} (hu : 16/25 ≤ u) (hd : 16/25 ≤ d)
    (hc : 1/4 ≤ c^2) (hm : boundedAbove u d b c) (he : |b| = 11/20) :
    u = 16/25 ∧ d = 16/25 ∧ c^2 = 1/4 := by
  have hp := hm 1 1
  have hn := hm 1 (-1)
  rcases le_total 0 b with s|s
  · rw [abs_of_nonneg s] at he
    exact ⟨by linarith, by linarith, by linarith⟩
  · rw [abs_of_nonpos s] at he
    exact ⟨by linarith, by linarith, by linarith⟩

theorem sharp_upper : boundedAbove (16/25) (16/25) (11/20) (1/2) := by
  intro x y
  linarith [sq_nonneg (x-y)]

theorem sharp_lower (x y : ℝ) :
    17/50*(x^2+y^2) ≤ 89/100*x^2+2*(11/20)*x*y+89/100*y^2 := by
  linarith [sq_nonneg (x+y)]

theorem psd_does_not_imply_cap :
    ¬ boundedAbove (16/25) (16/25) (14/25) (1/2) ∧
      ∀ x y : ℝ, x ≠ 0 ∨ y ≠ 0 →
        0 < 89/100*x^2+2*(14/25)*x*y+89/100*y^2 := by
  constructor
  · intro h
    have := h 1 1
    norm_num at this
  · intro x y h
    apply higgs_positive (by norm_num) (by norm_num) h

/- With unknown K, the static coefficient and either observation alone
   need not determine d. The pair (KX,K1) still suffices. -/
theorem joint_inversion (K d : ℝ) :
    2*((K-d/2)-(K-d))=d ∧ 2*(K-d/2)-(K-d)=K := by
  constructor <;> ring

theorem pole_fibre (K d h : ℝ) :
    (K+h)-(d+2*h)/2=K-d/2 ∧ (K+h)-(d+2*h)=K-d-h := by
  constructor <;> ring

theorem analytic_root_positive {e a : ℝ} (he : 0 ≤ e) (ha : 0 ≤ a) :
    0 < 1+shift e a := by
  have h := sqrt_floor he ha
  have hd : 0 < 1+3*e+√((1+3*e)^2+4*e*adj e a) := by linarith
  have hf : 1+e ≤ √((1+3*e)^2+4*e*adj e a) := by
    have h1 : (1+e)^2 ≤ (1+3*e)^2+4*e*adj e a := by
      unfold adj
      nlinarith [mul_nonneg (sq_nonneg e) ha]
    have hr := Real.sqrt_le_sqrt h1
    rwa [Real.sqrt_sq (by positivity : (0:ℝ) ≤ 1+e)] at hr
  rw [add_comm, ← neg_lt_iff_pos_add, shift, lt_div_iff₀ hd]
  unfold adj at *
  nlinarith [mul_nonneg he ha]

#print axioms hidden_bilinear
#print axioms even_square
#print axioms odd_square
#print axioms both_heavy
#print axioms orbit_pair
#print axioms higgs_identity
#print axioms higgs_positive
#print axioms radicand
#print axioms sqrt_floor
#print axioms regular_stationarity
#print axioms shift_control
#print axioms regular_unique
#print axioms stationary_rescale
#print axioms unit_at_input
#print axioms mass_reduction
#print axioms soft_reduction
#print axioms soft_defect
#print axioms kinetic_inversion
#print axioms bilinear_bound
#print axioms bilinear_equality
#print axioms sharp_upper
#print axioms sharp_lower
#print axioms psd_does_not_imply_cap
#print axioms joint_inversion
#print axioms pole_fibre
#print axioms analytic_root_positive

end GaugeVacuum
