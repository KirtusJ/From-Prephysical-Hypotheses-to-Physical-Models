import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

import Mathlib.Tactic.IntervalCases

namespace SpinCounts

/- Signed differences of normalized coefficients. Use z = J (J+1).
   The input amplitudes and their Jacobi projections are analytic inputs. -/
noncomputable def x (z : ℝ) : ℝ := z * (z-2)
noncomputable def ff (z : ℝ) : ℝ := 4*(z+24+144/z)
noncomputable def vv (z : ℝ) : ℝ := x z + 240 + 14400/x z
noncomputable def oddF (z : ℝ) : ℝ := 4*(z-12)^2/z
noncomputable def oddV (z : ℝ) : ℝ := (z-12)^2*(z+10)^2/x z
noncomputable def ratio (z : ℝ) : ℝ := (z+10)^2/(4*(z-2))
noncomputable def ev (z s f v : ℝ) : ℝ := 144*s + ff z*f + vv z*v
noncomputable def od (z f v : ℝ) : ℝ := oddF z*f + oddV z*v

lemma odd_ratios (z : ℝ) (hz : 20 ≤ z) : oddV z = ratio z * oddF z := by
  unfold oddV ratio oddF x
  have h : 0 < z := by linarith
  have k : 0 < z-2 := by linarith
  field_simp
  ring

lemma ratio_step {a b : ℝ} (ha : 20 ≤ a) (hab : a < b) :
    (ratio b - ratio a) * (4*(a-2)*(b-2)) =
      (b-a) * ((a-2)*(b-2)-144) := by
  unfold ratio
  have p : 0 < a-2 := by linarith
  have q : 0 < b-2 := by linarith
  field_simp
  ring

lemma ratio_strict {a b : ℝ} (ha : 20 ≤ a) (hab : a < b) : ratio a < ratio b := by
  have p : 0 < a-2 := by linarith
  have q : 0 < b-2 := by linarith
  have w : 0 < (a-2)*(b-2)-144 := by
    nlinarith [mul_nonneg (show 0 ≤ a-20 by linarith) q.le]
  have r := mul_pos (sub_pos.mpr hab) w
  rw [← ratio_step ha hab] at r
  exact sub_pos.mp (pos_of_mul_pos_left r (by positivity))


lemma odd_reduce (z f v : ℝ) (hz : 20 ≤ z) : od z f v = 0 ↔ f + ratio z * v = 0 := by
  unfold od
  have p : 0 < z := by linarith
  have q : 0 < z-12 := by linarith
  have nf : oddF z ≠ 0 := by unfold oddF; positivity
  rw [odd_ratios z hz, mul_comm (ratio z), mul_assoc, ←mul_add,
    mul_eq_zero, or_iff_right nf]

theorem two_odd_one_even {a b c s f v : ℝ} (ha : 20 ≤ a) (hab : a < b)
    (h₁ : od a f v = 0) (h₂ : od b f v = 0) (h₃ : ev c s f v = 0) :
    s = 0 ∧ f = 0 ∧ v = 0 := by
  rw [odd_reduce a f v ha] at h₁
  rw [odd_reduce b f v (le_trans ha hab.le)] at h₂
  have hp : (ratio b - ratio a) * v = 0 := by linear_combination h₂ - h₁
  have hv : v = 0 := (mul_eq_zero.mp hp).resolve_left (sub_pos.mpr (ratio_strict ha hab)).ne'
  subst v
  simp at h₁
  subst f
  simp [ev] at h₃
  exact ⟨h₃,rfl,rfl⟩

theorem odd_blind (s z : ℝ) : od z 0 0 = 0 ∧ ev z s 0 0 = 144*s := by simp [od,ev]

theorem low_waves (s f v : ℝ) :
    ev 20 s f v / 40320 * 12600 = 45*s + 64*f + 200*v ∧
    od 30 f v / 362880 = f/8400 + v/588 ∧
    od 56 f v / 6652800 = 11*f/529200 + 1331*v/3175200 := by
  refine ⟨?_,?_,?_⟩
  all_goals norm_num [od,ev,x,oddF,oddV,ff,vv]
  all_goals ring


noncomputable def gap (a b : ℝ) : ℝ :=
    144*(a+b-2)/(a*b-144)*(1-100/((a-2)*(b-2)))
noncomputable def chord (a b : ℝ) : ℝ := (a+b-2+gap a b)/4

lemma ff_step {a b : ℝ} (ha : 20 ≤ a) (hab : a < b) :
    ff b - ff a = 4*(b-a)*(a*b-144)/(a*b) := by
  have p : 0 < a := by linarith
  have q : 0 < b := by linarith
  unfold ff
  field_simp
  ring

lemma vv_step {a b : ℝ} (ha : 20 ≤ a) (hab : a < b) :
    vv b - vv a = chord a b * (ff b - ff a) := by
  have p : 0 < a := by linarith
  have q : 0 < b := by linarith
  have u : 0 < a-2 := by linarith
  have w : 0 < b-2 := by linarith
  have m : 0 < a*b-144 := by nlinarith
  rw [ff_step ha hab]
  unfold vv x chord gap
  field_simp
  ring

lemma ev_reduce {a b s f v : ℝ} (ha : 20 ≤ a) (hab : a < b)
    (h₁ : ev a s f v = 0) (h₂ : ev b s f v = 0) : f + chord a b * v = 0 := by
  have p : 0 < a := by linarith
  have q : 0 < b := by linarith
  have m : 0 < a*b-144 := by nlinarith
  have n : 0 < ff b - ff a := by
    rw [ff_step ha hab]
    exact div_pos (mul_pos (mul_pos (by norm_num) (sub_pos.mpr hab)) m) (mul_pos p q)
  have e : (ff b - ff a)*f + (vv b - vv a)*v = 0 := by
    unfold ev at h₁ h₂
    linear_combination h₂ - h₁
  rw [vv_step ha hab, mul_comm (chord a b), mul_assoc (ff b - ff a), ←mul_add] at e
  exact (mul_eq_zero.mp e).resolve_left n.ne'

theorem two_even_plus {a b c s f v : ℝ} (ha : 20 ≤ a) (hab : a < b)
    (h₁ : ev a s f v = 0) (h₂ : ev b s f v = 0)
    (h₃ : f+c*v = 0) (h : chord a b ≠ c) : s = 0 ∧ f = 0 ∧ v = 0 := by
  have e := ev_reduce ha hab h₁ h₂
  have k : (chord a b - c)*v = 0 := by linear_combination e - h₃
  have hv := (mul_eq_zero.mp k).resolve_left (sub_ne_zero.mpr h)
  subst v
  simp at h₃
  subst f
  simp [ev] at h₁
  exact ⟨h₁,rfl,rfl⟩


lemma gap_bounds {a b : ℝ} (ha : 20 ≤ a) (hb : 42 ≤ b) (hab : a < b) :
    144/(b-2) < gap a b ∧ gap a b < 348/a ∧ (156 ≤ a → gap a b < 2) := by
  have p : 0 < a := by linarith
  have q : 0 < b := by linarith
  have u : 0 < a-2 := by linarith
  have w : 0 < b-2 := by linarith
  have h : 840 ≤ a*b := by nlinarith
  have m : 0 < a*b-144 := by linarith
  have r : 0 < a+b-2 := by linarith
  have g := div_pos (mul_pos (show (0:ℝ) < 144 by norm_num) r) m
  have d := mul_pos u w
  have f : 4/5 < (1:ℝ)-100/((a-2)*(b-2)) := by
    have k : 100/((a-2)*(b-2)) < 1/5 := by
      rw [div_lt_iff₀ d]
      nlinarith
    linarith
  have e : 1-100/((a-2)*(b-2)) < (1:ℝ) := by
    exact sub_lt_self _ (by positivity)
  unfold gap
  have j := mul_lt_mul_of_pos_left e g
  rw [mul_one] at j
  refine ⟨lt_trans ?_ (mul_lt_mul_of_pos_left f g),lt_trans j ?_,fun h' => lt_trans j ?_⟩
  · rw [← mul_div_right_comm, div_lt_div_iff₀ w m]
    nlinarith [mul_nonneg (sub_nonneg.mpr hab.le) q.le,
               mul_nonneg (sub_nonneg.mpr hb) q.le]
  · rw [div_lt_div_iff₀ m p]
    nlinarith [mul_nonneg (sub_nonneg.mpr hab.le) p.le]
  · rw [div_lt_iff₀ m]
    nlinarith [mul_nonneg (sub_nonneg.mpr h') q.le]

theorem three_even {a b c s f v : ℝ} (ha : 20 ≤ a) (hb : 42 ≤ b)
    (hab : a < b) (hbc : b < c) (hd : 18 ≤ c-a)
    (h₁ : ev a s f v = 0) (h₂ : ev b s f v = 0) (h₃ : ev c s f v = 0) :
    s = 0 ∧ f = 0 ∧ v = 0 := by
  have hb' := le_trans ha hab.le
  apply two_even_plus ha hab h₁ h₂ (ev_reduce hb' hbc h₂ h₃)
  have k := (gap_bounds ha hb hab).2.1
  have k' := (gap_bounds hb' (le_trans hb hbc.le) hbc).1
  have r : 348/a < 18 := by
    rw [div_lt_iff₀ (show 0 < a by linarith)]
    linarith
  have p : 0 < c-2 := by linarith
  have d : 0 < 144/(c-2) := by positivity
  unfold chord
  linarith


lemma near_crossing {a b y : ℝ} {d : ℤ} (ha : 20 ≤ a) (hb : 42 ≤ b) (hy : 30 ≤ y)
    (hab : a < b) (step : y ≤ b-12 ∨ b+2 ≤ y)
    (delta : y+24-a-b = 2*d) (stuck : chord a b = ratio y) :
    b+2 ≤ y ∧ 1 ≤ d ∧ a < 156 ∧ 2*(d:ℝ)*a < 348 := by
  have p : 0 < y-2 := by linarith
  have q : 0 < b-2 := by linarith
  have w : 0 < a := by linarith
  have g := gap_bounds ha hb hab
  have minus : 4*ratio y = y+22+144/(y-2) := by
    unfold ratio
    field_simp
    ring
  rw [← stuck] at minus
  unfold chord at minus
  have i : 0 < 144/(y-2) := by positivity
  have hby : b+2 ≤ y := by
    rcases step with h | h
    · have u : 144/(y-2) < 6 := (div_lt_iff₀ p).mpr (by linarith)
      have v : 0 < 144/(b-2) := by positivity
      linarith [g.1]
    · exact h
  have little : 144/(y-2) < 144/(b-2) := by
    rw [div_lt_div_iff₀ p q]
    linarith
  have hd : 0 < (d:ℝ) := by linarith [g.1]
  have hn : 1 ≤ d := by
    have hp : 0 < d := by exact_mod_cast hd
    omega
  have hr : 1 ≤ (d:ℝ) := by exact_mod_cast hn
  refine ⟨hby, hn, ?_, ?_⟩
  · by_contra! h
    linarith [g.2.2 h]
  · rw [← lt_div_iff₀ w]
    linarith [g.2.1]


def E (i : ℤ) : ℤ := 2*i*(2*i+1)
def O (k : ℤ) : ℤ := (2*k+1)*(2*k+2)

lemma integer_cases {i j k d : ℤ} (hi : 2 ≤ i) (hij : i < j) (hk : 2 ≤ k)
    (sep : E j+2 ≤ O k) (hd : 1 ≤ d)
    (small : E i < 156) (bd : 2*d*E i < 348)
    (de : O k + 24 - E i - E j = 2*d) :
    (i=3 ∧ j=5 ∧ k=5) ∨ (i=3 ∧ j=6 ∧ k=6) ∨ (i=4 ∧ j=12 ∧ k=12) := by
  have upper : i ≤ 5 := by
    unfold E at small
    by_contra! hh
    nlinarith [show 6 ≤ i by omega]
  have jk : j ≤ k := by
    unfold E O at sep
    by_contra! hh
    have a : k+1 ≤ j := by omega
    nlinarith
  have diff : O k - E j = 4*j+2 ∨ O k - E j = 12*j+12 ∨ 20*j+30 ≤ O k - E j := by
    rcases (show k = j ∨ k = j+1 ∨ j+2 ≤ k by omega) with h|h|h
    · left; subst k; unfold O E; ring
    · right; left; subst k; unfold O E; ring
    · right; right; unfold O E
      nlinarith
  have orders : (k = j ∧ O k - E j = 4*j+2) ∨
      (j+1 ≤ k ∧ (O k - E j = 12*j+12 ∨ 20*j+30 ≤ O k - E j)) := by
    rcases (show k = j ∨ j+1 ≤ k by omega) with h|h
    · left; refine ⟨h,?_⟩; subst k; unfold O E; ring
    · have big : 12*j+12 ≤ O k - E j := by unfold O E; nlinarith
      omega
  have form : (i = 2 ∧ E i = 20) ∨ (i = 3 ∧ E i = 42) ∨
      (i = 4 ∧ E i = 72) ∨ (i = 5 ∧ E i = 110) := by
    interval_cases i <;> norm_num [E]
  rcases form with h|h|h|h <;> rw [h.2] at bd <;> omega


theorem mixed_separation {i j k : ℤ} (hi : 2 ≤ i) (hij : i < j) (hk : 2 ≤ k) :
    chord (E i) (E j) ≠ ratio (O k) := by
  intro h
  have ha : 20 ≤ E i := by unfold E; nlinarith
  have hb : 42 ≤ E j := by unfold E; nlinarith [show 3 ≤ j by omega]
  have hy : 30 ≤ O k := by unfold O; nlinarith
  have hab : E i < E j := by unfold E; nlinarith
  have step : O k ≤ E j - 12 ∨ E j + 2 ≤ O k := by
    rcases (show k+1 ≤ j ∨ j ≤ k by omega) with a|a
    · left; unfold O E; nlinarith
    · right; unfold O E; nlinarith
  let d := (2*k+1)*(k+1)+12-i*(2*i+1)-j*(2*j+1)
  have de : O k + 24 - E i - E j = 2*d := by unfold d O E; ring
  obtain ⟨p,q,r,s⟩ := near_crossing (d:=d) (by exact_mod_cast ha) (by exact_mod_cast hb)
    (by exact_mod_cast hy) (by exact_mod_cast hab) (by exact_mod_cast step)
    (by exact_mod_cast de) h
  have cases := integer_cases hi hij hk (by exact_mod_cast p) q
    (by exact_mod_cast r) (by exact_mod_cast s) de
  rcases cases with ⟨rfl,rfl,rfl⟩|⟨rfl,rfl,rfl⟩|⟨rfl,rfl,rfl⟩ <;>
    norm_num [chord,gap,ratio,E,O] at h

theorem two_even_one_odd {i j k : ℤ} (hi : 2 ≤ i) (hij : i < j) (hk : 2 ≤ k)
    {s f v : ℝ} (h₁ : ev (E i) s f v = 0) (h₂ : ev (E j) s f v = 0)
    (h₃ : od (O k) f v = 0) : s = 0 ∧ f = 0 ∧ v = 0 := by
  have ha : 20 ≤ E i := by unfold E; nlinarith
  have hy : 20 ≤ O k := by unfold O; nlinarith
  have hab : E i < E j := by unfold E; nlinarith
  apply two_even_plus (by exact_mod_cast ha) (by exact_mod_cast hab) h₁ h₂ _
    (mixed_separation hi hij hk)
  exact (odd_reduce (O k) f v (by exact_mod_cast hy)).mp h₃


/- For H=(j-3)...(j+3), the tails are G(j,p)/H with p=(-1)^j.
   These differences use the common denominator (j+4)*H. -/
noncomputable def gs (j p : ℝ) : ℝ := 24*j + 72*p
noncomputable def gf (j p : ℝ) : ℝ := 2*j*(j^2-1) + 144/j + 96*p
noncomputable def gv (j p : ℝ) : ℝ :=
  j*(j^2-1)*(j^2-4) + 2880/(j*(j^2-1)) + 240*p

theorem scalar_tail (j p : ℝ) :
    (j+4)*gs j p - (j-3)*gs (j+1) (-p) = (2*j+1)*72*(1+p) := by
  unfold gs
  ring

theorem fermion_tail {j : ℝ} (p : ℝ) (hj : 4 ≤ j) :
    (j+4)*gf j p - (j-3)*gf (j+1) (-p) =
      (2*j+1)*4*(j*(j+1)+24*p+144/(j*(j+1))) := by
  have h : 0 < j := by linarith
  unfold gf
  field_simp
  ring

theorem vector_tail {j : ℝ} (p : ℝ) (hj : 4 ≤ j) :
    (j+4)*gv j p - (j-3)*gv (j+1) (-p) =
      (2*j+1)*(x (j*(j+1))+240*p+14400/x (j*(j+1))) := by
  have h : 0 < j := by linarith
  have a : 0 < j^2-1 := by nlinarith
  have b : 0 < (j+1)^2-1 := by nlinarith
  have c : 0 < j*(j+1)-2 := by nlinarith
  unfold gv x
  field_simp
  ring

theorem full_weight : gs 4 1 / 5040 = 1/30 ∧ gf 4 1 / 5040 = 1/20 ∧
    gv 4 1 / 5040 = 1/5 := by norm_num [gs,gf,gv]


/- Lattice obstructions for waves 4, 5 and 6. In each case the third
   integer coordinate is in units of 1 / 352800. -/
theorem lattice_complex {s f v : ℤ}
    (a : |45*s+64*f+200*v| ≤ 2) (b : |7*f+100*v| ≤ 10)
    (c : |28*s+54*f+375*v| ≤ 65) :
    (s = 0 ∧ f = 0 ∧ v = 0) ∨ (s = 14 ∧ f = -13 ∧ v = 1) ∨
    (s = -14 ∧ f = 13 ∧ v = -1) := by
  rw [abs_le] at a b c
  have h : 15125*v = -196*(45*s+64*f+200*v)-638*(7*f+100*v)+315*(28*s+54*f+375*v) := by ring
  have m : -27247 ≤ 15125*v ∧ 15125*v ≤ 27247 := by rw [h]; constructor <;> linarith
  have r : -1 ≤ v := by omega
  have q : v ≤ 1 := by omega
  clear h m
  interval_cases v
  · have g : 13 ≤ f := by omega
    have i : f ≤ 15 := by omega
    interval_cases f <;> omega
  · have g : -1 ≤ f := by omega
    have i : f ≤ 1 := by omega
    interval_cases f <;> omega
  · have g : -15 ≤ f := by omega
    have i : f ≤ -13 := by omega
    interval_cases f <;> omega

theorem lattice_real {s f v : ℤ}
    (a : |45*s+128*f+400*v| ≤ 3) (b : |7*f+100*v| ≤ 8)
    (c : |14*s+54*f+375*v| ≤ 53) :
    (s = 0 ∧ f = 0 ∧ v = 0) ∨ (s = 31 ∧ f = -14 ∧ v = 1) ∨
    (s = -31 ∧ f = 14 ∧ v = -1) := by
  rw [abs_le] at a b c
  have h : 15125*v = -98*(45*s+128*f+400*v)-638*(7*f+100*v)+315*(14*s+54*f+375*v) := by ring
  have m : -22093 ≤ 15125*v ∧ 15125*v ≤ 22093 := by rw [h]; constructor <;> linarith
  have r : -1 ≤ v := by omega
  have q : v ≤ 1 := by omega
  clear h m
  interval_cases v
  · have g : 13 ≤ f := by omega
    have i : f ≤ 15 := by omega
    interval_cases f <;> omega
  · have g : -1 ≤ f := by omega
    have i : f ≤ 1 := by omega
    interval_cases f <;> omega
  · have g : -15 ≤ f := by omega
    have i : f ≤ -13 := by omega
    interval_cases f <;> omega

#print axioms odd_ratios
#print axioms ratio_step
#print axioms ratio_strict
#print axioms odd_reduce
#print axioms two_odd_one_even
#print axioms odd_blind
#print axioms low_waves
#print axioms ff_step
#print axioms vv_step
#print axioms ev_reduce
#print axioms two_even_plus
#print axioms gap_bounds
#print axioms three_even
#print axioms near_crossing
#print axioms integer_cases
#print axioms mixed_separation
#print axioms two_even_one_odd
#print axioms scalar_tail
#print axioms fermion_tail
#print axioms vector_tail
#print axioms full_weight
#print axioms lattice_complex
#print axioms lattice_real

end SpinCounts
