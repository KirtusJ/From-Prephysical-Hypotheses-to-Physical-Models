import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace PositiveBranch

/- U70. Necessary inequalities in the leading real system. No assumption
   of small scalar splittings inside a sfermion multiplet at matching. -/
open Real

theorem determinant_bound {u d b : ℝ} (tr0 : 0 ≤ u+d)
    (tr : u+d ≤ 4) (det : b^2 ≤ u*d) : -2 ≤ b ∧ b ≤ 2 := by
  have h : b^2 ≤ 4 := by
    nlinarith [sq_nonneg (u-d), mul_nonneg (sub_nonneg.mpr tr)
      (show 0 ≤ 4 + (u+d) by linarith)]
  constructor <;> nlinarith

theorem shift (Z Zs xI xX bI bX q qI r s a ρ : ℝ)
    (hx : Z*xI = xX+r*(q-Zs*qI))
    (hb : Z*bI = 2*Z*xI-3*Z*ρ-r*Zs*(a-1+(1-qI)^2))
    (hr : 3*Z*ρ = 2*xX-bX+r*(1-s-(1-q)^2)) :
    Z*bI = bX+r*(q^2+s-Zs*(qI^2+a)) := by
  linear_combination 2*hx + hb - hr

def burden (a s Zs : ℝ) : ℝ := (a-s)+(1+a)*(Zs-1)

theorem shift_defect {q qI Zs : ℝ}
    (hq : 0 ≤ q) (hq' : q ≤ 1)
    (hi : 99999/100000 ≤ qI) (his : qI ≤ 1)
    (hz : Zs ≤ 2) :
    q^2-1+Zs*(1-qI^2) ≤ 1/10000 := by
  have qi : 0 ≤ 1-qI^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hz qi]

theorem phase_failure {Z Zs bI bX r a s q qI : ℝ}
    (hz : 0 < Z) (hr : 18 ≤ r) (hb : bX ≤ 0)
    (hfit : Z*bI = bX+r*(q^2+s-Zs*(qI^2+a)))
    (herr : q^2-1+Zs*(1-qI^2) ≤ 1/10000)
    (hg : Z/9+3/1000 < burden a s Zs) :
    bI < -2 := by
  unfold burden at hg
  have h : q^2+s-Zs*(qI^2+a) < -Z/9 := by linarith
  have hr' : 0 < r := by linarith
  have a1 := mul_lt_mul_of_pos_left h hr'
  have a2 := mul_le_mul_of_nonneg_right hr hz.le
  exact lt_of_mul_lt_mul_left (by linarith : Z*bI < Z*(-2)) hz.le

/- The scalar comparison uses a=initial adjoint square, s=final.
   D is the down-multiplet loss, C the remaining adjoint loss.
   P, J below are integrated squared couplings. -/
noncomputable def endP (t : ℝ) := 366/10000 + 3*t

noncomputable def alpha (t : ℝ) := 237/1000 + 14*(t - 15/1000)

noncomputable def minimum (M : ℝ) := 64/100 * (927/1000) - 5/53*M

theorem alpha_bound {t : ℝ} (ht : 15/1000 ≤ t)
    (h0 : 763/1000 ≤ exp (-27/100)) (h1 : exp (-27/100) ≤ 77/100) :
    1-exp (-18*t) ≤ alpha t := by
  have q := mul_le_mul_of_nonneg_left (add_one_le_exp (-18*t-(-27/100)))
    (exp_pos (-27/100)).le
  rw [← exp_add, show (-27/100:ℝ)+(-18*t-(-27/100)) = -18*t by ring] at q
  unfold alpha
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr ht)]

theorem bound_top {M u d a v A t : ℝ}
    (hM : M = u+d+a) (hu : 64/100 ≤ u) (hd : 64/100 ≤ d)
    (ha : 64/100 ≤ a) (hv : v ≤ 144/100)
    (ht : 15/1000 ≤ t) (ht' : t ≤ 24/1000)
    (hA : A ≤ alpha t*(u+2*v)/3) :
    A ≤ 28/100 + (33/2)*(t-15/1000) + 121/1000*(M-192/100) := by
  have hy : 0 ≤ alpha t := by unfold alpha; linarith
  have hz : alpha t ≤ 363/1000 := by unfold alpha; linarith
  have hv' := mul_le_mul_of_nonneg_left hv hy
  have hu' := mul_le_mul_of_nonneg_right hz (sub_nonneg.mpr hu)
  unfold alpha at *
  linarith

theorem lower_minimum {d a C j M : ℝ} (ha : 64/100 ≤ a)
    (hd : d ≤ 24/53*M) (hj' : j ≤ 288/100000)
    (hc : C ≤ (126/5)*j*a) :
    minimum M ≤ a - 5/24*d - C := by
  unfold minimum
  have h := mul_le_mul_of_nonneg_right hj' (show 0 ≤ a by linarith)
  linarith

theorem scalar_drop {M A C D a s w : ℝ} (hs : s = a-5/24*D-C)
    (hd : (24/53)*w*(M-A-C) ≤ D)
    (hw : w ≤ 1) (hc : 0 ≤ C) :
    (5/53)*w*(M-A) + 9/10*C ≤ a-s := by
  linarith [mul_le_mul_of_nonneg_right hw hc]

noncomputable def zz (t p : ℝ) := exp (576/125*t - 48/5*p)
noncomputable def fade (p : ℝ) := (5/53)*(1 - exp (-(106/5)*p))

theorem interpolate (x y u : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1) :
    exp ((1-u)*x+u*y) ≤ (1-u)*exp x + u*exp y :=
  convexOn_exp.2 (Set.mem_univ _) (Set.mem_univ _) (sub_nonneg.mpr hu') hu
    (by ring : (1-u)+u = 1)

theorem z_chord {t u : ℝ} (ht : 15/1000 ≤ t) (ht' : t ≤ 24/1000)
    (hu : 0 ≤ u) (hu' : u ≤ 1)
    (h0 : exp (576/125*(24/1000)) ≤ 112/100)
    (h1 : exp (-(71424/100000)) ≤ 49/100) :
    zz t (u*endP t) ≤ (1-u)*(112/100) + u*(49/100) := by
  have a : exp (576/125*t) ≤ 112/100 :=
    le_trans (exp_le_exp.mpr (by linarith)) h0
  have b : exp (576/125*t - 48/5*endP t) ≤ 49/100 := by
    apply le_trans _ h1
    rw [exp_le_exp]
    unfold endP
    linarith
  unfold zz
  have d := interpolate (576/125*t) (576/125*t-48/5*endP t) u hu hu'
  rw [show (1-u)*(576/125*t)+u*(576/125*t-48/5*endP t) =
      576/125*t-48/5*(u*endP t) by ring] at d
  exact d.trans (add_le_add (mul_le_mul_of_nonneg_left a (sub_nonneg.mpr hu'))
    (mul_le_mul_of_nonneg_left b hu))

theorem fade_chord {t u : ℝ} (ht : 15/1000 ≤ t) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hi : exp (-(106/5)*endP (15/1000)) ≤ 18/100) :
    u*(77/1000) ≤ fade (u*endP t) := by
  have h : exp (-(106/5)*endP t) ≤ 18/100 := by
    apply le_trans _ hi
    rw [exp_le_exp]
    unfold endP
    linarith
  have d := interpolate 0 (-(106/5)*endP t) u hu hu'
  rw [exp_zero, show (1-u)*0+u*(-(106/5)*endP t) =
      (-(106/5))*(u*endP t) by ring] at d
  unfold fade
  linarith [mul_le_mul_of_nonneg_left h hu]

noncomputable def margin (M A a t j : ℝ) :=
  77/1000*(M-A) + 9/10*(126/5)*j*minimum M +
  (1+a)*(421/50*t - 2*endP t - 42/5*j) - (49/100)/9

theorem j_cost {M j : ℝ} (hM : 192/100 ≤ M) (hj : 0 ≤ j)
    (hj' : j ≤ 288/100000) :
    929/100*j-7/1000*(M-192/100) ≤ 9/10*(126/5)*j*minimum M := by
  unfold minimum
  linarith [mul_le_mul_of_nonneg_right hj' (sub_nonneg.mpr hM)]

theorem end_margin {M A a t j : ℝ} (hM : 192/100 ≤ M)
    (ha : 64/100 ≤ a) (ha' : a+128/100 ≤ M)
    (ht : 15/1000 ≤ t) (ht' : t ≤ 24/1000)
    (hA : A ≤ 28/100 + 33/2*(t-15/1000) + 121/1000*(M-192/100))
    (hj : 0 ≤ j) (hj' : j ≤ 12/100*t) :
    3/1000 < margin M A a t j := by
  have hjc := j_cost hM hj (by linarith : j ≤ 288/100000)
  have v : -(53/1000) ≤ 421/50*t - 2*endP t - 42/5*j := by
    unfold endP
    linarith
  have hv := mul_le_mul_of_nonneg_left v (sub_nonneg.mpr ha)
  unfold margin endP
  unfold endP at hv
  linarith

theorem begin_margin {M a t j : ℝ} (hM : M ≤ 432/100) (ha : 64/100 ≤ a)
    (ht : 15/1000 ≤ t) (hj : 0 ≤ j) (hj' : j ≤ 12/100*t) :
    3/1000 < 9/10*(126/5)*j*minimum M +
      (1+a)*(421/50*t - 42/5*j) - (112/100)/9 := by
  have hs : 0 ≤ minimum M := by unfold minimum; linarith
  have hc : 0 ≤ 9/10*(126/5)*j*minimum M := by positivity
  have hg : 1/10 ≤ 421/50*t - 42/5*j := by linarith
  have hh := mul_le_mul_of_nonneg_left hg (show 0 ≤ 1+a by linarith)
  linarith

theorem both {b e u : ℝ} (hb : 3/1000 < b) (he : 3/1000 < e)
    (hu : 0 ≤ u) (hu' : u ≤ 1) : 3/1000 < (1-u)*b+u*e := by
  have h := lt_min hb he
  have f := mul_le_mul_of_nonneg_left (min_le_left b e) (sub_nonneg.mpr hu')
  have g := mul_le_mul_of_nonneg_left (min_le_right b e) hu
  linarith

theorem comparison {M A a t j s Z Zs C u : ℝ}
    (hM : 192/100 ≤ M) (hM' : M ≤ 432/100)
    (ha : 64/100 ≤ a) (ha' : a+128/100 ≤ M)
    (ht : 15/1000 ≤ t) (ht' : t ≤ 24/1000)
    (hA : A ≤ 28/100 + 33/2*(t-15/1000) + 121/1000*(M-192/100))
    (hj : 0 ≤ j) (hj' : j ≤ 12/100*t) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hC : (126/5)*j*minimum M ≤ C)
    (hd : fade (u*endP t)*(M-A) + 9/10*C ≤ a-s)
    (hs : 421/50*t - 2*(u*endP t) - 42/5*j ≤ Zs-1)
    (hz : Z ≤ zz t (u*endP t))
    (h0 : exp (576/125*(24/1000)) ≤ 112/100)
    (h1 : exp (-(71424/100000)) ≤ 49/100)
    (hi : exp (-(106/5)*endP (15/1000)) ≤ 18/100) :
    Z/9+3/1000 < burden a s Zs := by
  have he := end_margin hM ha ha' ht ht' hA hj hj'
  have hb := begin_margin hM' ha ht hj hj'
  have h := both hb he hu hu'
  have l := mul_le_mul_of_nonneg_left hs (show 0 ≤ 1+a by linarith)
  have q := mul_le_mul_of_nonneg_right (fade_chord ht hu hu' hi)
    (show 0 ≤ M-A by linarith)
  have z := hz.trans (z_chord ht ht' hu hu' h0 h1)
  unfold margin at h
  unfold burden
  linarith only [h, l, q, z, hd, hC]

/- Bounding the scalar logarithms before the adjoint coupling improves.
   A and d need not have nonnegative derivatives everywhere. -/
theorem faces {U D S T : ℝ}
    (hu : 64/100 ≤ U) (hd : 64/100 ≤ D) (hs : 64/100 ≤ S)
    (ht : 64/100 ≤ T) (hu' : U ≤ 144/100) (hd' : D ≤ 144/100)
    (hs' : S ≤ 144/100) (ht' : T ≤ 144/100) :
    6/11*(U+D+S) ≤ U+2*T ∧
    24/53*(U+D+S) ≤ U+2*T ∧
    (U+2*T)/3 + S ≤ U+D+S ∧
    5/53*(U+D+S) ≤ S := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem scalar_box {U D S T A B F E : ℝ}
    (hu : 64/100 ≤ U) (hd : 64/100 ≤ D) (hs : 64/100 ≤ S)
    (ht : 64/100 ≤ T) (hu' : U ≤ 144/100) (hd' : D ≤ 144/100)
    (hs' : S ≤ 144/100) (ht' : T ≤ 144/100)
    (hF : 0 ≤ F) (hF' : F ≤ 1) (hE : 0 ≤ E) (hE' : E ≤ 1)
    (hA : 0 ≤ A) (hA' : A ≤ 117/1000*(U+2*T))
    (hB : B ≤ 24/53*(901/1000)*(U+D+S)) :
    32/100 ≤ T-A ∧ T-A ≤ 144/100 ∧
    -(73/1000) ≤ (1-F)*(D-U+A)/11 ∧
    (1-F)*(D-U+A)/11 ≤ 13/100 ∧
    (E-1)*(U+2*T-3*A-B) ≤ 24/100 := by
  have h := (faces hu hd hs ht hu' hd' hs' ht').1
  have a : -8/10 ≤ D-U+A := by linarith
  have b : D-U+A ≤ 14/10 := by linarith
  have c : -(24/100) ≤ U+2*T-3*A-B := by linarith
  refine ⟨by linarith, by linarith, ?_, ?_, ?_⟩
  · linarith [mul_le_mul_of_nonneg_left a (sub_nonneg.mpr hF')]
  · linarith [mul_le_mul_of_nonneg_left b (sub_nonneg.mpr hF')]
  · linarith [mul_le_mul_of_nonneg_left c (sub_nonneg.mpr hE')]

theorem mean_identity (T z f : ℝ) :
    T+z/6+f/6 = ((T+z/3-2*f/3)+(T+f))/2 := by ring

theorem thresholds (Q R D L E p y : ℝ) :
    let H := 2*p/3+y/6
    let u := 3/5*(-H-(L+2*E)/12-(Q+8*R+2*D)/36)
    let v := 1/3-H-(3*Q+L)/12
    let w := 1/2-(2*Q+R+D)/12
    5*u-3*v-2*w = -2+Q-(R+E)/2 ∧
    4*(5*u-12*v+7*w)/15 =
      -2/15+8*p/5+2*y/5+(7*Q-5*R-3*D+3*L-2*E)/15 := by
  dsimp
  constructor <;> ring

theorem unified (a b x : ℝ) :
    let u := x+2/5*a
    let v := x+2*b
    let w := x+a+3*b;
    -5*u+3*v+2*w = 12*b ∧
    4*(-5*u+12*v-7*w)/15 = -12*a/5+4*b/5 := by
  dsimp
  constructor <;> ring

theorem below (x y z H w g : ℝ) :
    let a := 44*z/5+27*y/10+199*x/50-17*H/10
    let b := 12*z+(35/6+64*w/3)*y+9*x/10-3*H/2
    let c := (-26+48*g)*z+9*y/2+11*x/10-2*H
    (-5*a+3*b+2*c) = -15*x+(13+64*w)*y+(-60+96*g)*z ∧
    4*(-5*a+12*b-7*c)/15 =
      -112*x/25+(100+1024*w)*y/15+(376-448*g)*z/5+6*H/5 := by
  dsimp
  constructor <;> ring

theorem above (x y z H : ℝ) :
    let a := 199*x/25+27*y/5+88*z/5-26*H/5
    let b := 9*x/5+25*y+24*z-6*H
    let c := 11*x/5+9*y+14*z-4*H
    (-5*a+3*b+2*c) = -30*x+66*y+12*z ∧
    4*(-5*a+12*b-7*c)/15 =
      -224*x/25+56*y+136*z/5-24*H/5 := by
  dsimp
  constructor <;> ring

theorem telescoping (w s y v : ℝ) :
    let d := w+s
    let R := d+v
    (44*w+40*(s-y)+36*y+36*v = 36*R+4*(w+d-y)) ∧
    38*w/15-26*(s-y)/15+2*y = -26*s/15+38*w/15+56*y/15 := by
  dsimp
  constructor <;> ring

theorem no_joint_point {u d Z Zs bI bX r a s q qI : ℝ}
    (tr0 : 0 ≤ u+d) (tr : u+d ≤ 4) (det : bI^2 ≤ u*d)
    (hz : 0 < Z) (hr : 18 ≤ r) (hb : bX ≤ 0)
    (hfit : Z*bI = bX+r*(q^2+s-Zs*(qI^2+a)))
    (hq : 0 ≤ q) (hq' : q ≤ 1)
    (hi : 99999/100000 ≤ qI) (hi' : qI ≤ 1)
    (hz' : Zs ≤ 2) (hg : Z/9+3/1000 < burden a s Zs) :
    False := by
  have hh := shift_defect hq hq' hi hi' hz'
  exact (not_lt.mpr (determinant_bound tr0 tr det).1)
    (phase_failure hz hr hb hfit hh hg)

/- Rational Taylor enclosures for the analytic comparison. -/
set_option maxHeartbeats 1200000 in
theorem exponential_caps :
    (763/1000 ≤ exp (-27/100) ∧ exp (-27/100) ≤ 77/100) ∧
    exp (576/125*(24/1000)) ≤ 112/100 ∧
    exp (-(71424/100000)) ≤ 49/100 ∧
    exp (-(106/5)*endP (15/1000)) ≤ 18/100 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have h := Real.exp_bound (x := -27/100) (by rw [abs_le]; constructor <;> norm_num) (by decide : 0 < 6)
    rw [abs_le, abs_of_nonpos (by norm_num : (-27/100:ℝ) ≤ 0)] at h
    norm_num [Finset.sum_range_succ, Nat.factorial] at h ⊢
    constructor <;> linarith
  · refine (Real.exp_bound' (n:=4) (by norm_num) (by norm_num) (by decide)).trans ?_
    norm_num [Finset.sum_range_succ, Nat.factorial]
  · have h := Real.exp_bound (x := -(71424/100000)) (by rw [abs_le]; constructor <;> norm_num) (by decide : 0 < 8)
    rw [abs_le, abs_of_nonpos (by norm_num : (-(71424/100000):ℝ) ≤ 0)] at h
    norm_num [Finset.sum_range_succ, Nat.factorial] at h ⊢
    linarith
  · rw [neg_mul, exp_neg, inv_le_iff_one_le_mul₀ (exp_pos _)]
    have h := Real.sum_le_exp_of_nonneg (x := 106/5*endP (15/1000)) (by unfold endP; norm_num) 7
    unfold endP at *
    norm_num [Finset.sum_range_succ, Nat.factorial] at h ⊢
    linarith

/-- Analytic assembly from differential comparison inequalities. Integrating
the actual ODEs, the lower-scale inverse coupling enclosures, and the physical
interpretation of any matrix at I are separate from this result. -/
theorem exclusion {U D T a M t j u A C d s Z Zs q qI r xX xI bI bX ρ : ℝ}
    (hm : M = U+D+a) (hU : 64/100 ≤ U) (hD : 64/100 ≤ D)
    (hT : T ≤ 144/100) (ha : 64/100 ≤ a) (hm' : M ≤ 432/100)
    (ht : 15/1000 ≤ t) (ht' : t ≤ 24/1000)
    (hj : 0 ≤ j) (hj' : j ≤ 12/100*t)
    (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hA : A ≤ (1-exp (-18*t))*(U+2*T)/3) (htop : 0 ≤ U+2*T)
    (hc : 126/5*j*minimum M ≤ C)
    (hs : s = a-5/24*d-C)
    (hd : 24/53*(1-exp (-(106/5)*(u*endP t)))*(M-A-C) ≤ d)
    (hz : Z ≤ zz t (u*endP t)) (hz' : 0 < Z)
    (hsl : 421/50*t - 2*(u*endP t) - 42/5*j ≤ Zs-1) (hsh : Zs ≤ 2)
    (hqx : 0 ≤ q) (hqx' : q ≤ 1)
    (hqi : 99999/100000 ≤ qI) (hqi' : qI ≤ 1)
    (hr : 18 ≤ r) (hb : bX ≤ 0)
    (hx : Z*xI = xX+r*(q-Zs*qI))
    (hi : Z*bI = 2*Z*xI-3*Z*ρ-r*Zs*(a-1+(1-qI)^2))
    (hrho : 3*Z*ρ = 2*xX-bX+r*(1-s-(1-q)^2)) :
    bI < -2 := by
  obtain ⟨⟨h0, h1⟩, h2, h3, h4⟩ := exponential_caps
  have hA' : A ≤ alpha t*(U+2*T)/3 := by
    linarith only [hA, mul_le_mul_of_nonneg_right (alpha_bound ht h0 h1) htop]
  have hA'' := bound_top hm hU hD ha hT ht ht' hA'
  have hC : 0 ≤ C := by
    have hh : 0 ≤ minimum M := by unfold minimum; linarith only [hm']
    exact le_trans (by positivity) hc
  have hdrop := scalar_drop hs hd
    (by linarith [exp_pos (-(106/5)*(u*endP t))]) hC
  have hk := comparison (by linarith only [hm,hU,hD,ha]) hm' ha
    (by linarith only [hm,hU,hD]) ht ht' hA'' hj hj' hu hu' hc hdrop hsl hz h2 h3 h4
  have hfit := shift _ _ _ _ _ _ _ _ _ _ _ _ hx hi hrho
  exact phase_failure hz' hr hb hfit (shift_defect hqx hqx' hqi hqi' hsh) hk

#print axioms determinant_bound
#print axioms shift
#print axioms shift_defect
#print axioms phase_failure
#print axioms alpha_bound
#print axioms bound_top
#print axioms lower_minimum
#print axioms scalar_drop
#print axioms interpolate
#print axioms z_chord
#print axioms fade_chord
#print axioms j_cost
#print axioms end_margin
#print axioms begin_margin
#print axioms both
#print axioms comparison
#print axioms faces
#print axioms scalar_box
#print axioms mean_identity
#print axioms thresholds
#print axioms unified
#print axioms below
#print axioms above
#print axioms telescoping
#print axioms no_joint_point
#print axioms exponential_caps
#print axioms exclusion

end PositiveBranch
