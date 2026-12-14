import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Complex.Basic
import GaussMove

/- The scalar certificate after the phase reduction in the manuscript.
   Its input coefficients come from the separate exact matrix replay. -/
namespace PhaseTest
set_option maxHeartbeats 800000
def q (a b c x : ℝ) : ℝ := a+b*x+c*x^2

theorem interval (a b c : ℝ) :
    (∀ x : ℝ, -1 ≤ x → x ≤ 1 → 0 ≤ q a b c x) ↔
    0 ≤ a-b+c ∧ 0 ≤ a+b+c ∧
    (0 < c → |b| ≤ 2*c → b^2 ≤ 4*a*c) := by
  unfold q
  constructor
  · intro h
    refine ⟨by linarith [h (-1) le_rfl (by norm_num)],
        by linarith [h 1 (by norm_num) le_rfl],?_⟩
    intro hc hb
    rw [abs_le] at hb
    have hp : 0 < 2*c := by positivity
    have v := h (-b/(2*c)) ((le_div_iff₀ hp).2 (by linarith))
        ((div_le_iff₀ hp).2 (by linarith))
    have eq : 4*c*(a+b*(-b/(2*c))+c*(-b/(2*c))^2)=4*a*c-b^2 := by
      field_simp
      ring
    linarith only [eq,mul_nonneg (by positivity : 0 ≤ 4*c) v]
  · rintro ⟨l,r,h⟩ x xl xr
    by_cases hc : c ≤ 0
    · have hq : 0 ≤ (1-x)*(1+x) := mul_nonneg (by linarith) (by linarith)
      linarith only [mul_nonneg (by linarith : 0 ≤ 1-x) l,
        mul_nonneg (by linarith : 0 ≤ 1+x) r, mul_nonpos_of_nonpos_of_nonneg hc hq]
    have pc := lt_of_not_ge hc
    by_cases hb : |b| ≤ 2*c
    · apply nonneg_of_mul_nonneg_right _ (show 0 < 4*c by positivity)
      linarith only [h pc hb,sq_nonneg (b+2*c*x)]
    rw [abs_le,not_and_or] at hb
    rcases hb with hl|hr
    · have hn : 0 ≤ -b-c*(1+x) := by nlinarith
      linarith only [r,mul_nonneg (by linarith : 0 ≤ 1-x) hn]
    · have hn : 0 ≤ b-c*(1-x) := by nlinarith
      linarith only [l,mul_nonneg (by linarith : 0 ≤ 1+x) hn]

def printed (x : ℝ) :=
    q 19997262064637619359735382073
      338710339835428851728888000000 468328093801838400000000000000 x

theorem coarse :
    0 < printed (-1) ∧ 0 < printed 0 ∧ 0 < printed 1 ∧
        printed (-5/13) < 0 := by
  norm_num [printed, q]

theorem affine (a b : ℝ) (l : 0 ≤ a-b) (r : 0 ≤ a+b) :
    ∀ x : ℝ, -1 ≤ x → x ≤ 1 → 0 ≤ q a b 0 x := by
  apply (interval a b 0).2
  exact ⟨by linarith,by linarith,fun h => False.elim (lt_irrefl _ h)⟩

open Complex in
theorem angle_real (u v r t a b c s : ℝ) :
    (((u : ℂ)-v*I)*(a+(c+s*I)*b)*(r+t*I)).re =
      a*(u*r+v*t)+b*(c*u*r-s*u*t+s*v*r+c*v*t) := by
  simp only [Complex.mul_re,Complex.add_re,Complex.mul_im,Complex.add_im,
    Complex.I_re,Complex.I_im,Complex.ofReal_re,Complex.ofReal_im,
    Complex.sub_re,Complex.sub_im]
  ring

theorem plane (u v c s : ℝ) (h : c^2+s^2=1) :
    (c*u-s*v)^2+(s*u+c*v)^2=u^2+v^2 := by
  linarith only [congrArg (fun t : ℝ => t*(u^2+v^2)) h]

#print axioms interval
#print axioms coarse
#print axioms affine
#print axioms angle_real
#print axioms plane
end PhaseTest
