import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The trine statements certify the rational boundary expression after the
geometric minimization has reduced to that boundary. The binary statements
use genuine two-by-two joint tables and separately calibrated outward/return
rows, with real-valued probabilities.
-/
namespace SharpTrineEcho

noncomputable def boundary (x : ℝ) := 3*(7+4*x)/(7+x)^2

theorem boundary_residual {x : ℝ} (hx : 0 ≤ x) :
    boundary x - 3/7 = 3*x*(14-x)/(7*(7+x)^2) := by
  have hn : (7+x) ≠ 0 := by linarith
  unfold boundary
  field_simp
  ring

theorem boundary_lower {s : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1) :
    (3/7:ℝ) ≤ boundary (s+s^2) := by
  have h0 : 0 ≤ s+s^2 := by positivity
  have h2 : s+s^2 ≤ 2 := by nlinarith [mul_nonneg hs (sub_nonneg.mpr hs')]
  have h14 : 0 ≤ 14-(s+s^2) := by linarith
  have h := boundary_residual h0
  have hr : 0 ≤ 3*(s+s^2)*(14-(s+s^2))/(7*(7+(s+s^2))^2) := by positivity
  linarith

theorem boundary_attained : boundary 0 = 3/7 := by norm_num [boundary]

theorem contraction_constant :
    (1-Real.sqrt (3/7))/(1+Real.sqrt (3/7)) = (5-Real.sqrt 21)/2 := by
  have hsq : (Real.sqrt 21)^2 = 21 := Real.sq_sqrt (by norm_num)
  have hr : Real.sqrt (3/7) = Real.sqrt 21 / 7 := by
    apply (Real.sqrt_eq_iff_eq_sq (by norm_num) (by positivity)).mpr
    nlinarith only [hsq]
  rw [hr]
  apply (div_eq_iff (by positivity : 1 + Real.sqrt 21/7 ≠ 0)).mpr
  nlinarith only [hsq]

/-- The (1,1) cell is j. The four inequalities assert nonnegativity of
all four cells for given row and column marginals p and q. -/
structure Joint (p q j : ℝ) : Prop where
  cell11 : 0 ≤ j
  cell10 : j ≤ p
  cell01 : j ≤ q
  cell00 : 0 ≤ 1-p-q+j

def radius (p q : ℝ) : ℝ :=
  max (min (p*(1-q)) ((1-p)*q)) (min (p*q) ((1-p)*(1-q)))

/-- Sharp absolute covariance bound from the four cells of a binary table. -/
theorem covariance_bound {p q j : ℝ} (h : Joint p q j) :
    |j-p*q| ≤ radius p q := by
  have hi : j-p*q ≤ min (p*(1-q)) ((1-p)*q) :=
    le_min (by linarith [h.cell10]) (by linarith [h.cell01])
  have lo : p*q-j ≤ min (p*q) ((1-p)*(1-q)) :=
    le_min (by linarith [h.cell11]) (by nlinarith only [h.cell00])
  apply abs_le.mpr
  constructor
  · have := lo.trans (le_max_right (min (p*(1-q)) ((1-p)*q)) _)
    unfold radius
    linarith
  · exact hi.trans (le_max_left _ _)

/-- Every sharp covariance coefficient is attained by one of the two Fréchet
endpoints. This is an existence result for actual normalized joint tables. -/
theorem covariance_attained {p q : ℝ} (hp : 0 ≤ p ∧ p ≤ 1) (hq : 0 ≤ q ∧ q ≤ 1) :
    ∃ j, Joint p q j ∧ |j-p*q| = radius p q := by
  let low := max 0 (p+q-1)
  let high := min p q
  have hL : Joint p q low :=
    ⟨le_max_left _ _,max_le hp.1 (by linarith [hq.2]),
     max_le hq.1 (by linarith [hp.2]),by
       have := le_max_right (0:ℝ) (p+q-1); dsimp [low]; linarith⟩
  have hH : Joint p q high :=
    ⟨le_min hp.1 hq.1,min_le_left _ _,min_le_right _ _,by
       dsimp [high]; rcases le_total p q with h|h <;>
         simp [min_eq_left, min_eq_right, h] <;> linarith [hp.2,hq.2]⟩
  have H : high-p*q = min (p*(1-q)) ((1-p)*q) := by
    dsimp [high]
    rcases le_total p q with h|h
    · rw [min_eq_left h, min_eq_left (by nlinarith : p*(1-q) ≤ (1-p)*q)]; ring
    · rw [min_eq_right h, min_eq_right (by nlinarith : (1-p)*q ≤ p*(1-q))]; ring
  have L : p*q-low = min (p*q) ((1-p)*(1-q)) := by
    dsimp [low]
    by_cases h : p+q-1 ≤ 0
    · rw [max_eq_left h, min_eq_left (by nlinarith : p*q ≤ (1-p)*(1-q))]; ring
    · rw [max_eq_right (by linarith : 0 ≤ p+q-1),
          min_eq_right (by nlinarith : (1-p)*(1-q) ≤ p*q)]; ring
  by_cases h : p*q-low ≤ high-p*q
  · refine ⟨high,hH,?_⟩
    have pos : 0 ≤ high-p*q := by
      rw [H]; exact le_min (mul_nonneg hp.1 (by linarith [hq.2]))
                           (mul_nonneg (by linarith [hp.2]) hq.1)
    rw [abs_of_nonneg pos]; unfold radius; rw [← H,← L,max_eq_left h]
  · refine ⟨low,hL,?_⟩
    have pos : 0 ≤ p*q-low := by
      rw [L]; exact le_min (mul_nonneg hp.1 hq.1)
        (mul_nonneg (by linarith [hp.2]) (by linarith [hq.2]))
    rw [abs_of_nonpos (by linarith : low-p*q ≤ 0)]
    unfold radius; rw [← H,← L,max_eq_right (by linarith)]; ring

/-- Applies to both endpoints p=0,1 or q=0,1 without dividing by a zero variance.
Here x,y are outward rare probabilities for the two input states; u,v are
return probabilities for the first input state on the common/rare midpoint. -/
theorem binary_echo_bound {p q x y u v : ℝ}
    (hp : 0 ≤ p ∧ p ≤ 1) (hq : 0 ≤ q ∧ q ≤ 1)
    (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (hu : 0 ≤ u ∧ u ≤ 1) (hv : 0 ≤ v ∧ v ≤ 1)
    (outward : p*x+(1-p)*y = q) (returning : (1-q)*u+q*v = p) :
    (p*(1-p))*(q*(1-q))*|(x-y)*(v-u)| ≤ (radius p q)^2 := by
  have hp' : 0 ≤ 1-p := by linarith [hp.2]
  have hq' : 0 ≤ 1-q := by linarith [hq.2]
  have forward : Joint p q (p*x) := by
    refine ⟨mul_nonneg hp.1 hx.1,?_,?_,?_⟩
    · nlinarith only [mul_nonneg hp.1 (sub_nonneg.mpr hx.2)]
    · nlinarith only [outward,mul_nonneg hp' hy.1]
    · nlinarith only [outward,mul_nonneg hp' (sub_nonneg.mpr hy.2)]
  have backward : Joint p q (q*v) := by
    refine ⟨mul_nonneg hq.1 hv.1,?_,?_,?_⟩
    · nlinarith only [returning,mul_nonneg hq' hu.1]
    · nlinarith only [mul_nonneg hq.1 (sub_nonneg.mpr hv.2)]
    · nlinarith only [returning,mul_nonneg hq' (sub_nonneg.mpr hu.2)]
  have f : (p*(1-p))*(x-y) = p*x-p*q := by
    nlinarith only [congrArg (fun z : ℝ => p*z) outward]
  have g : (q*(1-q))*(v-u) = q*v-p*q := by
    nlinarith only [congrArg (fun z : ℝ => q*z) returning]
  have a := covariance_bound forward
  have b := covariance_bound backward
  have rpos : 0 ≤ radius p q := (abs_nonneg _).trans a
  calc
    _ = |(p*(1-p))*(x-y)| * |(q*(1-q))*(v-u)| := by
      simp only [abs_mul, abs_of_nonneg hp.1, abs_of_nonneg hp',
                 abs_of_nonneg hq.1, abs_of_nonneg hq']; ring
    _ = |p*x-p*q| * |q*v-p*q| := by rw [f,g]
    _ ≤ _ := by rw [sq]; exact mul_le_mul a b (abs_nonneg _) rpos

end SharpTrineEcho
