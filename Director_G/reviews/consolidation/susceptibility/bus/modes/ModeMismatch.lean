import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
namespace ModeMismatch

noncomputable def score (k u : ℝ) :=
  2*((1-u)^2+(k*u)^2+((1-k)*u)^2)+4*Real.sqrt 2*(1-u)*(k*u)
noncomputable def a (k : ℝ) := Real.sqrt 2*k-1
def b (k : ℝ) := k*(1-k)
noncomputable def optimum (k : ℝ) := a k / (2*(a k+b k))
theorem margin (k u : ℝ) :
    score k u-2=4*u*(a k*(1-u)-b k*u) := by unfold score a b; ring
theorem sign_criterion (k : ℝ) : 0<a k ↔ 1/Real.sqrt 2<k := by
  have hs : 0<Real.sqrt 2 := by positivity
  rw [div_lt_iff₀ hs]; unfold a; constructor <;> intro h <;> linarith
theorem max_identity (k u : ℝ) (hd : 0<a k+b k) :
    2+a k^2/(a k+b k)-score k u =
      4*(a k+b k)*(u-optimum k)^2 := by
  have h := margin k u
  have eq : score k u=2+4*u*(a k*(1-u)-b k*u) := by linarith
  rw [eq]
  unfold optimum
  field_simp [hd.ne']; ring
theorem threshold (k : ℝ) (h0 : 0≤k) (h1 : k≤1) :
    (∃ u : ℝ, 0<u ∧ u<1 ∧ 2<score k u) ↔ 1/Real.sqrt 2<k := by
  have hb : 0≤b k := mul_nonneg h0 (sub_nonneg.mpr h1)
  rw [←sign_criterion]
  constructor
  · rintro ⟨u,hu,hu1,hs⟩
    by_contra h
    have hn : a k ≤ 0 := le_of_not_gt h
    have t : a k*(1-u)-b k*u ≤ 0 :=
      sub_nonpos.mpr ((mul_nonpos_of_nonpos_of_nonneg hn (sub_nonneg.mpr hu1.le)).trans
        (mul_nonneg hb hu.le))
    have hm := mul_nonpos_of_nonneg_of_nonpos (show 0≤4*u by positivity) t
    linarith [margin k u]
  · intro ha
    have hd : 0<a k+b k := by linarith
    refine ⟨optimum k, div_pos ha (by positivity), ?_, ?_⟩
    · unfold optimum
      apply (div_lt_iff₀ (by positivity)).mpr
      linarith
    · have hm := max_identity k (optimum k) hd
      simp only [sub_self,zero_pow, mul_zero] at hm
      have hp : 0<a k^2/(a k+b k) := div_pos (pow_pos ha _) hd
      linarith
#print axioms threshold
end ModeMismatch
