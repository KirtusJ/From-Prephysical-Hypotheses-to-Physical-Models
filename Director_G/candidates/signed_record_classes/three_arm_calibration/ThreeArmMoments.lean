import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity.Basic
import Mathlib.Tactic.Ring

/-! Pointwise algebra for real elementary arm amplitudes. The discriminant
    bounds the unmarked squared output at fixed power and intensity moments.
    The sign-averaging lemma applies to up to three orthogonal real class sums. -/
namespace ThreeArmMoments

def power (x y z : ℝ) := x^2 + y^2 + z^2
def quartic (x y z : ℝ) := x^4 + y^4 + z^4
def darkPort (x y z : ℝ) := (x+y+z)^2

theorem quartic_discriminant (x y z : ℝ) :
    32 * darkPort x y z * (3 * power x y z - darkPort x y z)^3 -
      (54 * quartic x y z - 27 * (power x y z)^2 -
        18 * power x y z * darkPort x y z + 7 * (darkPort x y z)^2)^2 =
      1728 * ((x-y)*(x-z)*(y-z)*(x+y+z))^2 := by
  unfold darkPort power quartic
  ring

theorem quartic_bound (x y z : ℝ) :
    (54 * quartic x y z - 27 * (power x y z)^2 -
        18 * power x y z * darkPort x y z + 7 * (darkPort x y z)^2)^2 ≤
      32 * darkPort x y z * (3 * power x y z - darkPort x y z)^3 := by
  linarith only [quartic_discriminant x y z, sq_nonneg ((x-y)*(x-z)*(y-z)*(x+y+z))]

theorem dark_power (x y z : ℝ) (h : x + y + z = 0) :
    2 * quartic x y z = (power x y z)^2 := by
  have hz : z = -(x+y) := by linarith
  rw [hz]
  unfold power quartic
  ring

/- These are class sums. Multiplying every arm in a class by the same
   sign leaves all three individual arm intensities unchanged. -/
theorem choose_class_signs (a b c : ℝ) :
    (a+b+c)^2 ≤ power a b c ∨ (a+b-c)^2 ≤ power a b c ∨
    (a-b+c)^2 ≤ power a b c ∨ (a-b-c)^2 ≤ power a b c := by
  have havg : (a+b+c)^2 + (a+b-c)^2 + (a-b+c)^2 + (a-b-c)^2 =
      4 * power a b c := by unfold power; ring
  by_contra! h
  obtain ⟨h₁,h₂,h₃,h₄⟩ := h
  linarith only [havg,h₁,h₂,h₃,h₄]

/-- When c is largest, choosing its sign opposite to the other two gives
    the minimum among the four inequivalent signs. -/
theorem least_signed_read (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hac : a ≤ c) (hbc : b ≤ c) :
    (a+b-c)^2 ≤ (a+b+c)^2 ∧ (a+b-c)^2 ≤ (a-b+c)^2 ∧
    (a+b-c)^2 ≤ (a-b-c)^2 := by
  have hc : 0 ≤ c := ha.trans hac
  constructor
  · nlinarith [mul_nonneg hc (add_nonneg ha hb)]
  constructor
  · nlinarith [mul_nonneg ha (sub_nonneg.mpr hbc)]
  · nlinarith [mul_nonneg hb (sub_nonneg.mpr hac)]

private theorem tangent_aux (t h c : ℝ) (ht : 0 ≤ t) (hc : 0 ≤ c)
    (hh : h^2 ≤ t^2) :
    0 ≤ 113 * quartic (t-h) (t+h) c -
      (7 * power (t-h) (t+h) c - 6 * ((t-h)+(t+h)-c)^2)^2 := by
  let A := 2*(3*t-2*c)^2*(7*t^2+36*t*c+14*c^2)
  let B := 2*(-14*c^2-336*c*t+818*t^2)
  have hid : 113 * quartic (t-h) (t+h) c -
      (7 * power (t-h) (t+h) c - 6 * ((t-h)+(t+h)-c)^2)^2 =
        A+B*h^2+30*h^4 := by dsimp [A,B,quartic,power]; ring
  rw [hid]
  have hA : 0 ≤ A := by dsimp [A]; positivity
  by_cases hB : 0 ≤ B
  · positivity
  · have hct : 2*t ≤ c := by
      by_contra! hn
      have hf : 0 ≤ (2*t-c)*(14*c+364*t) :=
        mul_nonneg (sub_nonneg.mpr hn.le) (by positivity)
      have he : B = 2*((2*t-c)*(14*c+364*t)+90*t^2) := by dsimp [B]; ring
      exact hB (by rw [he]; positivity)
    have hk : 0 ≤ c-2*t := sub_nonneg.mpr hct
    have he : A+B*t^2 = 112*(c-2*t)^4 + 848*(c-2*t)^3*t +
        1816*(c-2*t)^2*t^2+480*(c-2*t)*t^3+450*t^4 := by dsimp [A,B]; ring
    have hp : 0 ≤ A+B*t^2 := by rw [he]; positivity
    have hs := mul_le_mul_of_nonpos_left hh (le_of_not_ge hB)
    linarith only [hp, hs, show 0 ≤ 30*h^4 by positivity]

theorem tangent_discriminant (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    (7 * power a b c - 6 * (a+b-c)^2)^2 ≤ 113 * quartic a b c := by
  let t := (a+b)/2
  let h := (b-a)/2
  have hh : h^2 ≤ t^2 := by dsimp [h,t]; nlinarith [mul_nonneg ha hb]
  have proof := tangent_aux t h c (by dsimp [t]; positivity) hc hh
  have h₁ : t-h = a := by dsimp [t,h]; ring
  have h₂ : t+h = b := by dsimp [t,h]; ring
  rw [h₁,h₂] at proof
  linarith only [proof]

/-- A lab can use any output at least as large as the most destructive
    choice of real signs. M is the ensemble's mean power in the application. -/
theorem tangent_launch (a b c M D : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hM : 0 ≤ M) (hD : (a+b-c)^2 ≤ D) :
    0 ≤ 289*quartic a b c + 204*M*D - 238*M*power a b c + 113*M^2 := by
  have h := tangent_discriminant a b c ha hb hc
  have hid :
      113*(289*quartic a b c + 204*M*(a+b-c)^2 - 238*M*power a b c + 113*M^2) =
      (113*M-17*(7*power a b c-6*(a+b-c)^2))^2 +
      289*(113*quartic a b c-(7*power a b c-6*(a+b-c)^2)^2) := by ring
  have hmul := mul_le_mul_of_nonneg_left hD hM
  linarith only [hid, h, hmul, sq_nonneg (113*M-17*(7*power a b c-6*(a+b-c)^2))]

/-- A finite mixture of launches satisfying the pointwise polynomial test
    obeys the observed moment witness. The individual S can fluctuate. -/
theorem tangent_mixture {ι : Type*} [Fintype ι] (w S Q D : ι → ℝ) (M : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hw1 : ∑ i, w i = 1) (hM : ∑ i, w i*S i = M)
    (h : ∀ i, 0 ≤ 289*Q i+204*M*D i-238*M*S i+113*M^2) :
    125*M^2 ≤ 289*(∑ i, w i*Q i)+204*M*(∑ i, w i*D i) := by
  have total : 0 ≤ ∑ i, w i*(289*Q i+204*M*D i-238*M*S i+113*M^2) :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (h i))
  have he : ∑ i, w i*(289*Q i+204*M*D i-238*M*S i+113*M^2) =
      289*(∑ i, w i*Q i)+204*M*(∑ i, w i*D i)-238*M*M+113*M^2 := by
    calc
      _ = ∑ i, (289*(w i*Q i)+(204*M)*(w i*D i)-(238*M)*(w i*S i)+(113*M^2)*w i) := by
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = _ := by
        simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hw1, hM,
          mul_one]
  linarith only [he, total]

end ThreeArmMoments
