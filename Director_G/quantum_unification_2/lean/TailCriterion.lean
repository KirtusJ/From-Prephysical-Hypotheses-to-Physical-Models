import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace TailCriterion

/- Scalar steps in the uniform estimate. The proof in the note supplies
   the Clifford, transport and trajectory inequalities. -/

theorem chart_speed {u v du dv s : ℝ}
    (hs : 0 ≤ s) :
    (u*du+s*v*dv)^2 ≤ (u^2+s*v^2)*(du^2+s*dv^2) := by
  nlinarith only [mul_nonneg hs (sq_nonneg (u*dv-v*du))]

theorem radial {x z r : ℝ} (hr : 8/3 ≤ r)
    (hz : -(101/1000) ≤ z) (hx : x ≤ 128/100) :
    0 < r+z ∧ 2*x*r ≤ (8/3)*(r+z) := by
  constructor
  · linarith
  · nlinarith

theorem uniform {r w x comm : ℝ} (hr : 0 ≤ r)
    (hc : comm ≤ 1)
    (gap : r - 101/1000 ≤ w)
    (hx : x ≤ 128/100)
    (hd : 8/3 ≤ r → comm*w ≤ 2*x) :
    comm*r ≤ 8/3 := by
  rcases le_total r (8/3) with h|h
  · exact le_trans (mul_le_of_le_one_left hr hc) h
  · have h₁ : 0 < w := by linarith
    apply le_of_mul_le_mul_right _ h₁
    have A := mul_le_mul_of_nonneg_right (hd h) hr
    have B := mul_le_mul_of_nonneg_right hx hr
    linarith only [h,gap,A,B]

theorem swept {comm q g e : ℝ} (hg : 0 < g) (he : 0 ≤ e)
    (h : comm*(q*g) ≤ 8/3) :
    comm*q*e ≤ 8/3 * (e/g) := by
  rw [← mul_div_assoc, le_div_iff₀ hg]
  linarith only [mul_le_mul_of_nonneg_right h he]

theorem altered {a b x y x' y' z : ℝ} (ha : 0 ≤ a)
    (aa : a ≤ 1065/1000) (h : x ≤ a*y+b*z)
    (hy : 92/1000 ≤ y) (hx : x' ≤ x+1/7500)
    (h2 : y-1/7500 ≤ y') :
    x' ≤ (a+3/1000)*y'+b*z := by
  linarith only [h,hx,h2,hy,aa,mul_le_mul_of_nonneg_left h2 ha]

theorem stable_comoving {L U V : ℝ}
    (hl : 87690153 ≤ 10000000*L)
    (hu : 10000000*U ≤ 75070798) (hv : 10000000*V ≤ 1566452) :
    45/1000 < (49/50)*(L-90/7500) - (2601/2450) *
       ((1066859/1000000)*(U+90/7500)+(119520/1000000)*V) := by
  linarith

theorem stable_physical {L U V : ℝ}
    (hl : 87629531 ≤ 10000000*L)
    (hu : 10000000*U ≤ 75116091) (hv : 10000000*V ≤ 1575671) :
    26/1000 < (49/50)*(L-90/7500) - (2601/2450) *
       ((1067633/1000000)*(U+90/7500)+(132798/1000000)*V) := by
  linarith

/- For the adverse family, N ≥ 4, M = N+4. The bound exp(-12)<1/100000,
   the representation identity and the L² decomposition are inputs. -/

theorem tail_error {N w : ℝ} (hn : 4 ≤ N)
    (hh : w ≤ 1/100000) :
    (128/100)/200 + 2*((606/100*N+42/100)*w)/((396/100)*(N+4)) <
      7/1000 := by
  rw [← lt_sub_iff_add_lt', div_lt_iff₀ (by linarith : (0:ℝ) < 396/100*(N+4))]
  nlinarith

theorem residue_sign {m t u v c s : ℝ} (hm : 8 ≤ m)
    (ht : 0 < t) (hu : 0 < u) (hv : 0 ≤ v)
    (hc : 0 < c) (hs : 0 < s) :
    -(m*((m-3)*c+v*s))/(8*t*u) < 0 := by
  exact div_neg_of_neg_of_pos
    (neg_neg_of_pos (mul_pos (by linarith) (add_pos_of_pos_of_nonneg
       (mul_pos (by linarith) hc) (mul_nonneg hv hs.le))))
    (mul_pos (mul_pos (by norm_num) ht) hu)

theorem after_kick {s l h : ℝ} (hs : 1/2 ≤ s)
    (low : (99/100)*(87/100)*s ≤ l^2)
    (top : h^2 ≤ (13/100)*(1-(99/100)*s))
    (hl : 0 ≤ l) {u : ℝ} (step : l-h-7/1000 ≤ u) :
    15/100 < u^2 := by
  have a : 656/1000 < l := by nlinarith
  have b : h < 257/1000 := by nlinarith
  nlinarith

theorem over_test {a b x y z : ℝ}
    (ha : 0 ≤ a) (ha' : a ≤ 1073/1000)
    (hb : 0 ≤ b) (hb' : b ≤ 133/1000)
    (hx : 15/100 < x) (hy : y ≤ 13/100)
    (hz : z ≤ 18/10000) :
    0 < x-51/49*(a*y+b*z) := by
  linarith only [hx,ha',hb',mul_le_mul_of_nonneg_left hy ha,
                  mul_le_mul_of_nonneg_left hz hb]

#print axioms chart_speed
#print axioms radial
#print axioms uniform
#print axioms swept
#print axioms altered
#print axioms stable_comoving
#print axioms stable_physical
#print axioms tail_error
#print axioms residue_sign
#print axioms after_kick
#print axioms over_test

end TailCriterion
