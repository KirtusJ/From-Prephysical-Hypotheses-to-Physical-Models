import Mathlib.Tactic.GCongr
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import GaussMove

/- Real scalar bounds used after the operator estimates in the uniform
   sine construction. u = h^2, x = t^2. E bounds total second moments,
   d is the witnessed gap. The Weyl algebra estimates are in the text. -/
namespace SineProbe
set_option maxHeartbeats 600000

theorem amplitude (p s c : ℝ) (h : c^2+s^2=1) :
    (1-p+p*(c^2-s^2))^2+(2*p*c*s)^2 + 4*p*(1-p)*s^2 = 1 := by
  linear_combination (2*p+p^2*(c^2+s^2-1)) * h

theorem terms {u : ℝ} (hu : 0 ≤ u) (b : u ≤ 1/100) :
    16+16*u+4*u^2 ≤ 17 ∧
    112+504*u+1016*u^2+1016*u^3+504*u^4+112*u^5+8*u^6 ≤ 118 := by
  constructor
  · calc
      _ ≤ 16+16*(1/100:ℝ)+4*(1/100:ℝ)^2 := by gcongr
      _ ≤ _ := by norm_num
  · calc
      _ ≤ 112+504*(1/100:ℝ)+1016*(1/100:ℝ)^2+1016*(1/100:ℝ)^3+
          504*(1/100:ℝ)^4+112*(1/100:ℝ)^5+8*(1/100:ℝ)^6 := by gcongr
      _ ≤ _ := by norm_num

theorem uniform_error {u : ℝ} (b : u ≤ 1/100) :
    3*17+17^2*u+2*118+118^2*u ≤ 432 := by linarith

theorem partition {a b : ℝ} : 2*a*b ≤ a^2+b^2 := by
  linarith only [sq_nonneg (a-b)]

theorem sine_error {x E : ℝ} (hx : 0 ≤ x) (hE : 0 ≤ E)
    (small : x*E ≤ 1) :
    2*E*((x*E)^2/24+x*E/2) ≤ 2*x*E^2 := by
  have h : 0 ≤ x*E := by positivity
  linarith only [mul_le_mul_of_nonneg_left small (show 0 ≤ E*(x*E) by positivity),
    mul_nonneg hE h]

theorem choices {d E : ℝ} (hd : 0 < d) (he : d ≤ E) :
    0 < d/(1728*E) ∧ d/(1728*E) ≤ 1/100 ∧
    0 < d/(8*E^2) ∧ d/(8*E^2)*E ≤ 1 ∧
    2*(d/(8*E^2))*E^2+432*(d/(1728*E))*E=d/2 ∧
    (d/(8*E^2))*(d/(1728*E))*d/2=d^3/(27648*E^3) := by
  have hp : 0 < E := lt_of_lt_of_le hd he
  refine ⟨by positivity,?_,by positivity,?_,?_,?_⟩
  · rw [div_le_iff₀ (by positivity : 0 < 1728*E)]
    linarith
  · rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity : 0 < 8*E^2)]
    nlinarith
  · field_simp
    ring
  · field_simp
    ring

theorem transfer {u x W L d E : ℝ} (hu : 0 < u) (hx : 0 < x) (hd : 0 < d)
    (h1 : W ≤ u*L+432*u^2*x*E) (h2 : L ≤ -x*d+2*x^2*E^2)
    (h3 : 2*x*E^2+432*u*E ≤ d/2) :
    W ≤ -(x*u*d/2) ∧ W < 0 := by
  have n : W ≤ -(x*u*d/2) := by
    linarith only [h1,mul_le_mul_of_nonneg_left h2 hu.le,
      mul_le_mul_of_nonneg_left h3 (show 0 ≤ u*x by positivity)]
  exact ⟨n,lt_of_le_of_lt n (neg_neg_of_pos (by positivity))⟩

theorem coherent_cost (l d a b : ℝ) :
    (a+l*d+(b-l*d))^2=(a+b)^2 := by ring

/- Limiting displaced controls at pi / 2 flip the ground and addressed
   levels and preserve the other level, up to a scalar phase. -/
def flip (b : Bool) (i j : ℕ) :=
    if b then if j = 0 then i else if j = i then 0 else j else j

def pair (a b c d : Bool) : ℕ × ℕ :=
    (flip d 1 (flip c 2 (flip b 2 (flip a 1 0))),
     flip d 2 (flip c 2 (flip b 1 (flip a 1 0))))

theorem basis_cover :
    [pair false false false false, pair false true true false, pair true true false true,
      pair true true false false, pair true false false false, pair false false false true,
      pair false false true true, pair false true false false, pair false false true false] =
    [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)] := by rfl

#print axioms basis_cover
#print axioms amplitude
#print axioms terms
#print axioms uniform_error
#print axioms partition
#print axioms sine_error
#print axioms choices
#print axioms transfer
#print axioms coherent_cost
end SineProbe
