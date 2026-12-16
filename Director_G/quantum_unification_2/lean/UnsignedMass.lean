import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FunProp
import Mathlib.Topology.Order.IntermediateValue


namespace UnsignedMass

/-!
Phase elimination at one matching scale. The inputs p,q are squared
normalized moduli. X and Y stand for real and imaginary coordinates of
the normalized Higgs correction. z is a real adjoint correction.
-/

open Real Topology Filter
noncomputable section

def A (z : ℝ) := 11 - 5*z/3
def B (z : ℝ) := 1 - 3*z
def V (z : ℝ) := 3 - 2*z
def G (z : ℝ) := A z - B z
def X (p q z : ℝ) := ((p-q)*V z^2 - A z^2 + B z^2)/(2*G z)
def W (p q z : ℝ) := p*V z^2 - A z^2 - 2*A z*X p q z
def T (p q u z : ℝ) :=
  (A z*q - B z*p)*V z^2 + G z*(A z*B z-u^2)
def Fit (p q l u z : ℝ) : Prop :=
  ∃ x y : ℝ, (A z+x)^2+y^2 = p*V z^2 ∧ (B z+x)^2+y^2 = q*V z^2 ∧
  l^2 ≤ x^2+y^2 ∧ x^2+y^2 ≤ u^2

variable {p q l u z x y D : ℝ}

theorem domain (h : -1 ≤ z ∧ z ≤ 1) :
    0 < G z ∧ 0 < V z ∧ 4 < A z+B z := by
  unfold G V A B
  constructor
  · linarith [h.1]
  constructor <;> linarith [h.2]

theorem mul_X (p q : ℝ) (hg : 0 < G z) :
    2*G z*X p q z = (p-q)*V z^2-A z^2+B z^2 := by
  unfold X
  exact mul_div_cancel₀ _ (by positivity)

theorem weight (p q u : ℝ) (hg : 0 < G z) :
    T p q u z = G z*(W p q z-u^2) := by
  have h := mul_X p q hg
  unfold W T G at *
  linear_combination A z*h

theorem xs_unique (hg : 0 < G z)
    (ha : (A z+x)^2+y^2 = p*V z^2)
    (hb : (B z+x)^2+y^2 = q*V z^2) :
    X p q z = x ∧ W p q z = x^2+y^2 := by
  have hx : X p q z = x := by
    apply mul_left_cancel₀ (show 2*G z ≠ 0 by positivity)
    rw [mul_X _ _ hg]
    unfold G
    linear_combination -ha+hb
  refine ⟨hx, ?_⟩
  unfold W
  rw [hx, ← ha]
  ring

theorem phase_elimination (hg : 0 < G z) :
    Fit p q l u z ↔ X p q z^2 ≤ W p q z ∧ 0 ≤ T p q l z ∧ T p q u z ≤ 0 := by
  rw [weight _ _ _ hg, weight _ _ _ hg]
  constructor
  · rintro ⟨x,y,ha,hb,hl,hu⟩
    obtain ⟨hx, hw⟩ := xs_unique hg ha hb
    rw [hx, hw]
    exact ⟨le_add_of_nonneg_right (sq_nonneg y),
      mul_nonneg hg.le (sub_nonneg.mpr hl),
      mul_nonpos_of_nonneg_of_nonpos hg.le (sub_nonpos.mpr hu)⟩
  · rintro ⟨hy,hl,hu⟩
    have h1 := nonneg_of_mul_nonneg_right hl hg
    have h2 := nonpos_of_mul_nonpos_right hu hg
    refine ⟨X p q z, √(W p q z - X p q z^2), ?_⟩
    rw [Real.sq_sqrt (sub_nonneg.mpr hy)]
    have h := mul_X p q hg
    refine ⟨?_,?_,by linarith only [h1],by linarith only [h2]⟩
    · unfold W
      ring
    · unfold W
      unfold G at h
      linear_combination -h

theorem necessary_order (hz : -1 ≤ z ∧ z ≤ 1) (hu : u^2 ≤ 4)
    (hf : Fit p q l u z) : q < p := by
  obtain ⟨hg,hv,hs⟩ := domain hz
  obtain ⟨x,y,ha,hb,_,hx⟩ := hf
  have h : 0 < A z+B z+2*x := by
    have : -2 ≤ x := by nlinarith [sq_nonneg y]
    linarith
  have h' := mul_pos hg h
  unfold G at h'
  apply lt_of_mul_lt_mul_right _ (sq_nonneg (V z))
  rw [← ha, ← hb]
  nlinarith only [h']

def R (p q z : ℝ) := p+q-(G z/V z)^2

theorem circle_interval_test (hg : 0 < G z) (hv : 0 < V z) :
    X p q z^2 ≤ W p q z ↔ R p q z^2 ≤ 4*p*q := by
  have h : 4*G z^2*(W p q z-X p q z^2) =
      (V z)^4*(4*p*q-R p q z^2) := by
    unfold W X R G
    have e : A z-B z ≠ 0 := hg.ne'
    field_simp
    ring
  rw [← sub_nonneg, ← sub_nonneg (a := 4*p*q)]
  rw [← mul_nonneg_iff_of_pos_left (show 0 < 4*G z^2 by positivity),
      h, mul_nonneg_iff_of_pos_left (show 0 < V z^4 by positivity)]

theorem R_decreases (p q : ℝ) {a b : ℝ} (h : a ≤ b)
    (ha : -1 ≤ a) (hb : b ≤ 1) : R p q b ≤ R p q a := by
  obtain ⟨ha1,ha2,_⟩ := domain ⟨ha, h.trans hb⟩
  obtain ⟨hb1,hb2,_⟩ := domain ⟨ha.trans h,hb⟩
  unfold R
  apply sub_le_sub_left
  rw [sq_le_sq₀ (by positivity) (by positivity), div_le_div_iff₀ ha2 hb2]
  unfold G A B V
  nlinarith only [h]

theorem circle_between {a b : ℝ} (ha : -1 ≤ a) (hb : b ≤ 1)
    (h1 : a ≤ z) (h2 : z ≤ b) (ca : X p q a^2 ≤ W p q a)
    (cb : X p q b^2 ≤ W p q b) : X p q z^2 ≤ W p q z := by
  obtain ⟨ha1,ha2,_⟩ := domain ⟨ha,h1.trans (h2.trans hb)⟩
  obtain ⟨hb1,hb2,_⟩ := domain ⟨(ha.trans h1).trans h2,hb⟩
  obtain ⟨hz1,hz2,_⟩ := domain ⟨ha.trans h1,h2.trans hb⟩
  rw [circle_interval_test ha1 ha2] at ca
  rw [circle_interval_test hb1 hb2] at cb
  rw [circle_interval_test hz1 hz2]
  have da := R_decreases p q h1 ha (h2.trans hb)
  have db := R_decreases p q h2 (ha.trans h1) hb
  rcases le_total 0 (R p q z) with e|e
  · exact (pow_le_pow_left₀ e da 2).trans ca
  · rw [← neg_sq]
    exact (pow_le_pow_left₀ (neg_nonneg.mpr e) (neg_le_neg db) 2).trans
      (by rwa [neg_sq])

def lead (p q : ℝ) := 5/6-5*q/6+3*p/2
def cost (u : ℝ) := 357+12*u^2
def mid (p q : ℝ) := 76/9+17*q/2+7*p/2
def base (u : ℝ) := 827/6+2*u^2/3
def S (p q u z : ℝ) := -3*lead p q*V z^2+2*mid p q*V z+base u

theorem cubic (p q u z : ℝ) :
    T p q u z = -lead p q*V z^3+mid p q*V z^2+base u*V z-cost u := by
  unfold T lead mid base cost G A B V
  ring

theorem signs (u : ℝ) (hq : 0 ≤ q) (hp : q < p) :
    0 < lead p q ∧ 0 < cost u := by
  unfold lead cost
  exact ⟨by linarith, by positivity⟩

theorem divided_secant (p q u a b z : ℝ) :
    V a*V b*(V a-V b)*T p q u z =
      V z*V b*(V z-V b)*T p q u a + V z*V a*(V a-V z)*T p q u b +
      (V a-V b)*(V a-V z)*(V z-V b)*
        (lead p q*V a*V b*V z+cost u) := by
  rw [cubic, cubic, cubic]
  ring

theorem superlevel {a b : ℝ} (h1 : a < z) (h2 : z < b) (hb : b ≤ 1)
    (hq : 0 ≤ q) (hp : q < p) (t1 : 0 ≤ T p q u a) (t2 : 0 ≤ T p q u b) :
    0 < T p q u z := by
  obtain ⟨hl,hc⟩ := signs u hq hp
  have ha : 0 < V b := by unfold V; linarith
  have hv : V b < V z := by unfold V; linarith
  have hw : V z < V a := by unfold V; linarith
  have hz := ha.trans hv
  have haa := hz.trans hw
  have h3 := sub_pos.mpr hv
  have h4 := sub_pos.mpr hw
  have h5 := sub_pos.mpr (hv.trans hw)
  apply pos_of_mul_pos_right _ (show 0 ≤ V a*V b*(V a-V b) by positivity)
  rw [divided_secant]
  positivity

theorem fit_gap {a b : ℝ} (h1 : a < z) (h2 : z < b)
    (ha : -1 ≤ a) (hb : b ≤ 1) (hq : 0 ≤ q) (hu : u^2 ≤ 4)
    (f1 : Fit p q l u a) (f2 : Fit p q l u b) (f : ¬Fit p q l u z) :
    0 < T p q u z := by
  have hda : -1 ≤ a ∧ a ≤ 1 := ⟨ha, (h1.trans h2).le.trans hb⟩
  have hdb : -1 ≤ b ∧ b ≤ 1 := ⟨ha.trans (h1.trans h2).le, hb⟩
  have hp := necessary_order hda hu f1
  obtain ⟨ca,t1,_⟩ := (phase_elimination (domain hda).1).mp f1
  obtain ⟨cb,t2,_⟩ := (phase_elimination (domain hdb).1).mp f2
  by_contra! h
  apply f
  apply (phase_elimination (domain ⟨ha.trans h1.le,h2.le.trans hb⟩).1).mpr
  exact ⟨circle_between ha hb h1.le h2.le ca cb,
    (superlevel h1 h2 hb hq hp t1 t2).le,h⟩

theorem no_three {a b c d e : ℝ}
    (h1 : a < b) (h2 : b < c) (h3 : c < d) (h4 : d < e)
    (ha : -1 ≤ a) (he : e ≤ 1) (hq : 0 ≤ q) (hu : u^2 ≤ 4)
    (fa : Fit p q l u a) (fb : ¬Fit p q l u b) (fc : Fit p q l u c)
    (fd : ¬Fit p q l u d) (fe : Fit p q l u e) : False := by
  have hp := necessary_order ⟨ha,by linarith⟩ hu fa
  have tb := fit_gap h1 h2 ha (by linarith) hq hu fa fc fb
  have td := fit_gap h3 h4 (by linarith) he hq hu fc fe fd
  have tc := superlevel h2 h3 (by linarith) hq hp tb.le td.le
  exact not_le_of_gt tc ((phase_elimination (domain (z := c)
    ⟨by linarith,by linarith⟩).1).mp fc).2.2

def N (u z x : ℝ) :=
  -180*z^2+4*z*u^2+94*z*x+1248*z+30*u^2-141*x-396

theorem slope (ha : p*V z^2 = A z^2+2*A z*x+u^2)
    (hb : q*V z^2 = B z^2+2*B z*x+u^2) :
    3*V z*S p q u z = 2*N u z x := by
  unfold S lead mid base N V A B at *
  linear_combination (21-27*(3-2*z)/2)*ha+(51+15*(3-2*z)/2)*hb

theorem both_circles (hg : 0 < G z) (ht : T p q u z = 0) :
    p*V z^2 = A z^2+2*A z*X p q z+u^2 ∧
    q*V z^2 = B z^2+2*B z*X p q z+u^2 := by
  rw [weight _ _ _ hg] at ht
  have h := (mul_eq_zero.mp ht).resolve_left hg.ne'
  have h' := mul_X p q hg
  unfold W at h
  unfold G at h'
  exact ⟨by linear_combination h, by linear_combination h+h'⟩

theorem tangent (p q u a z : ℝ) :
    V z^2*T p q u a - V a*V z*T p q u z -
      (V a-V z)*V a*(V z*S p q u z-T p q u z) =
    -(V a-V z)^2*(lead p q*V a*V z^2+cost u) := by
  rw [cubic, cubic]
  unfold S
  ring

theorem descending_crossing {a : ℝ} (ha : a < z) (hz : z ≤ 1)
    (hq : 0 ≤ q) (hp : q < p) (ht : T p q u z = 0) (ha' : 0 < T p q u a) :
    0 < S p q u z := by
  obtain ⟨hl,hc⟩ := signs u hq hp
  have hv : 0 < V z := by unfold V; linarith
  have hw : V z < V a := by unfold V; linarith
  have hw' := sub_pos.mpr hw
  have hv' := hv.trans hw
  have ht' := tangent p q u a z
  rw [ht, mul_zero, sub_zero, sub_zero] at ht'
  have hh : 0 < (V a-V z)*V a*(V z*S p q u z) := by
    have h : 0 ≤ (V a-V z)^2*(lead p q*V a*V z^2+cost u) := by positivity
    have h' := mul_pos (sq_pos_of_pos hv) ha'
    rw [neg_mul] at ht'
    linarith only [ht',h,h']
  exact pos_of_mul_pos_right (pos_of_mul_pos_right hh (by positivity)) hv.le

theorem single_contact {a : ℝ} (ha : a ≤ 1) (hz : z ≤ 1) (hn : a ≠ z)
    (hq : 0 ≤ q) (hp : q < p) (ht : T p q u z = 0) (hs : S p q u z = 0) :
    T p q u a < 0 := by
  obtain ⟨hl,hc⟩ := signs u hq hp
  have hv : 0 < V z := by unfold V; linarith
  have hw : 0 < V a := by unfold V; linarith
  have hn' : V a-V z ≠ 0 := by
    unfold V
    exact fun e => hn (by linarith)
  have ht' := tangent p q u a z
  simp only [ht, hs, mul_zero, sub_zero, neg_mul] at ht'
  apply neg_of_mul_neg_right _ (sq_nonneg (V z))
  rw [ht']
  exact neg_neg_of_pos (by positivity)

def Split (p q l u D : ℝ) : Prop :=
  ∃ a b c : ℝ, -D ≤ a ∧ a < b ∧ b < c ∧ c ≤ D ∧
    Fit p q l u a ∧ ¬Fit p q l u b ∧ Fit p q l u c

theorem boundary_envelope (hz : z ≤ D) (hd : D ≤ 1)
    (hu : u ≤ 2) (hx : -u ≤ x) :
    N u z x ≤ N u D (-u) := by
  have h : 0 < -180*(z+D)+4*u^2-94*u+1248 := by
    linarith [sq_nonneg u]
  have h1 := mul_nonneg (sub_nonneg.mpr hz) h.le
  have h2 := mul_nonneg (show 0 ≤ 141-94*z by linarith)
    (show 0 ≤ x+u by linarith)
  unfold N
  nlinarith only [h1,h2]

theorem must_exceed (hd : D ≤ 1) (hq : 0 ≤ q)
    (hu : 0 < u) (hu' : u ≤ 2) (hs : Split p q l u D) :
    0 < D ∧ 0 < N u D (-u) := by
  obtain ⟨a,b,c,ha,hab,hbc,hc,fa,fb,fc⟩ := hs
  have h4 : u^2 ≤ 4 := by nlinarith
  have hp := necessary_order ⟨by linarith,by linarith⟩ h4 fa
  have tb := fit_gap hab hbc (by linarith) (by linarith) hq h4 fa fc fb
  obtain ⟨cc,_,tc⟩ := (phase_elimination (domain (z := c)
    ⟨by linarith,by linarith⟩).1).mp fc
  have cT : Continuous (T p q u) := by
    unfold T G A B V
    fun_prop
  obtain ⟨z,⟨hz1,hz2⟩,tz⟩ := intermediate_value_Icc' hbc.le
    cT.continuousOn (show (0 : ℝ) ∈ Set.Icc (T p q u c) (T p q u b) from ⟨tc,tb.le⟩)
  have hlt : b < z := lt_of_le_of_ne hz1 (by
    intro e
    rw [e,tz] at tb
    exact lt_irrefl _ tb)
  have hz := hz2.trans hc
  obtain ⟨hg,hv,_⟩ := domain (z := z) ⟨by linarith,hz.trans hd⟩
  obtain ⟨ca,_,_⟩ := (phase_elimination (domain (z := a)
    ⟨by linarith,by linarith⟩).1).mp fa
  have cZ := circle_between (by linarith : -1 ≤ a) (hc.trans hd)
    (hab.le.trans hz1) hz2 ca cc
  have hx : -u ≤ X p q z := by
    have htu := tz
    rw [weight _ _ _ hg] at htu
    have h := (mul_eq_zero.mp htu).resolve_left hg.ne'
    nlinarith only [cZ,h,hu]
  have hs' := descending_crossing hlt (hz.trans hd) hq hp tz tb
  obtain ⟨ha',hb'⟩ := both_circles hg tz
  have hn : 0 < N u z (X p q z) := by
    have hv' : 0 < 3*V z*S p q u z := by positivity
    rw [slope ha' hb'] at hv'
    exact pos_of_mul_pos_right hv' (by norm_num)
  exact ⟨by linarith, hn.trans_le (boundary_envelope hz hd hu' hx)⟩

theorem contact_location (hd : 0 < D) (hu : 0 < u)
    (hu' : u ≤ 2) (hn : 0 < N u D (-u)) :
    ∃ z x : ℝ, 0 < z ∧ z < D ∧ -u < x ∧ x < 0 ∧ N u z x = 0 := by
  let f (r : ℝ) := N u (D*r) (-u*r)
  have hf : Continuous f := by unfold f N; fun_prop
  have h0 : f 0 < 0 := by unfold f N; nlinarith
  have h1 : 0 < f 1 := by simpa [f] using hn
  obtain ⟨r,⟨hr0,hr1⟩,hr⟩ := intermediate_value_Ioo
    (show (0:ℝ) ≤ 1 by norm_num) hf.continuousOn
    (show (0 : ℝ) ∈ Set.Ioo (f 0) (f 1) from ⟨h0,h1⟩)
  exact ⟨D*r,-u*r,mul_pos hd hr0, by nlinarith,by nlinarith, by nlinarith,hr⟩

def encode (a z u x : ℝ) := (a^2+2*a*x+u^2)/V z^2

theorem encode_positive (a : ℝ) (hx : -u < x) (hx' : x < 0)
    (hv : 0 < V z) : 0 < encode a z u x := by
  unfold encode
  apply div_pos _ (sq_pos_of_pos hv)
  nlinarith [sq_nonneg (a+x)]

theorem encode_data (hz : -1 ≤ z ∧ z ≤ 1) (hn : N u z x = 0)
    (ha : p = encode (A z) z u x) (hb : q = encode (B z) z u x) :
    X p q z = x ∧ W p q z = u^2 ∧ T p q u z = 0 ∧ S p q u z = 0 := by
  obtain ⟨hg,hv,_⟩ := domain hz
  have hx : p*V z^2 = A z^2+2*A z*x+u^2 := by
    rw [ha,encode,div_mul_cancel₀ _ (by positivity)]
  have hy : q*V z^2 = B z^2+2*B z*x+u^2 := by
    rw [hb,encode,div_mul_cancel₀ _ (by positivity)]
  have hX : X p q z = x := by
    apply mul_left_cancel₀ (show 2*G z ≠ 0 by positivity)
    rw [mul_X _ _ hg]
    unfold G
    linear_combination hx-hy
  have hW : W p q z = u^2 := by
    rw [W,hX,hx]
    ring
  have hs := slope hx hy
  rw [hn,mul_zero] at hs
  exact ⟨hX,hW,by rw [weight _ _ _ hg,hW,sub_self,mul_zero],
    (mul_eq_zero.mp hs).resolve_left (by positivity)⟩

theorem choose_sides {P : ℝ → Prop} (h : ∀ᶠ a in 𝓝 z, P a) :
    (∃ a < z, P a) ∧ (∃ b > z, P b) := by
  obtain ⟨a,ha⟩ := ((show ∀ᶠ a in 𝓝[<] z, a < z from
     self_mem_nhdsWithin).and (h.filter_mono nhdsWithin_le_nhds)).exists
  obtain ⟨b,hb⟩ := ((show ∀ᶠ b in 𝓝[>] z, z < b from
     self_mem_nhdsWithin).and (h.filter_mono nhdsWithin_le_nhds)).exists
  exact ⟨⟨a,ha⟩,⟨b,hb⟩⟩

theorem XWcont (p q : ℝ) (hg : 0 < G z) :
    ContinuousAt (X p q) z ∧ ContinuousAt (W p q) z := by
  have n : 2*G z ≠ 0 := by positivity
  unfold G A B at n
  unfold W X V G A B
  constructor <;> fun_prop (disch := assumption)

def Inside (p q l u z : ℝ) : Prop :=
  X p q z^2 < W p q z ∧ 0 < T p q l z ∧ T p q u z < 0

theorem inside_fit (hg : 0 < G z) (hf : Inside p q l u z) : Fit p q l u z :=
  (phase_elimination hg).mpr ⟨hf.1.le,hf.2.1.le,hf.2.2.le⟩

theorem strict_sides (hd : D ≤ 1) (hz : 0 < z) (hz' : z < D)
    (hl : 0 ≤ l) (hlu : l < u) (hu : u ≤ 2)
    (hx : X p q z^2 < W p q z) (hw : W p q z = u^2)
    (ht : T p q u z = 0) (hs : S p q u z = 0) (hq : 0 ≤ q) :
    (∃ a < z, -D < a ∧ Inside p q l u a) ∧
    (∃ b > z, b < D ∧ Inside p q l u b) := by
  have hdz : -1 ≤ z ∧ z ≤ 1 := ⟨by linarith, hz'.le.trans hd⟩
  have hg := (domain hdz).1
  have htl : 0 < T p q l z := by
    rw [weight _ _ _ hg,hw]
    exact mul_pos hg (sub_pos.mpr ((sq_lt_sq₀ hl (hl.trans hlu.le)).mpr hlu))
  have hp := necessary_order hdz (by nlinarith) ((phase_elimination hg).mpr
    ⟨hx.le,htl.le,ht.le⟩)
  obtain ⟨cx,cw⟩ := XWcont p q hg
  have h1 : ∀ᶠ a in 𝓝 z, X p q a^2 < W p q a :=
    (cx.pow 2).eventually_lt cw hx
  have h2 : ∀ᶠ a in 𝓝 z, 0 < T p q l a :=
    continuousAt_const.eventually_lt
      (show ContinuousAt (T p q l) z by unfold T G A B V; fun_prop) htl
  obtain ⟨⟨a,ha,ea,_,ca,ta⟩,⟨b,hb,_,eb,cb,tb⟩⟩ := choose_sides
    ((eventually_gt_nhds (show -D < z by linarith)).and
    ((eventually_lt_nhds hz').and (h1.and h2)))
  exact ⟨⟨a,ha,ea,ca,ta,single_contact (by linarith) hdz.2 ha.ne hq hp ht hs⟩,
    ⟨b,hb,eb,cb,tb,single_contact (by linarith) hdz.2 hb.ne' hq hp ht hs⟩⟩

theorem open_at_data (hf : Inside p q l u z) :
    ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), Inside r.1 r.2 l u z := by
  have cx : ContinuousAt (fun r : ℝ × ℝ => X r.1 r.2 z) (p,q) := by
    unfold X
    fun_prop
  have cw : ContinuousAt (fun r : ℝ × ℝ => W r.1 r.2 z) (p,q) := by
    unfold W X
    fun_prop
  have ct : ∀ v : ℝ, ContinuousAt (fun r : ℝ × ℝ => T r.1 r.2 v z) (p,q) := by
    intro v
    unfold T
    fun_prop
  have h1 : ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), X r.1 r.2 z^2 < W r.1 r.2 z :=
    (cx.pow 2).eventually_lt cw hf.1
  have h2 : ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), 0 < T r.1 r.2 l z :=
    continuousAt_const.eventually_lt (ct l) hf.2.1
  have h3 : ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), T r.1 r.2 u z < 0 :=
    (ct u).eventually_lt continuousAt_const hf.2.2
  exact h1.and (h2.and h3)

theorem open_at_shift (hg : 0 < G z) (hf : Inside p q l u z) :
    ∀ᶠ a in 𝓝 z, Inside p q l u a := by
  obtain ⟨cx,cw⟩ := XWcont p q hg
  have ct : ∀ v, Continuous (T p q v) := by
    intro v
    unfold T G A B V
    fun_prop
  exact ((cx.pow 2).eventually_lt cw hf.1).and
    ((continuousAt_const.eventually_lt (ct l).continuousAt hf.2.1).and
      ((ct u).continuousAt.eventually_lt continuousAt_const hf.2.2))

def Robust (p q l u D : ℝ) : Prop :=
  0 < p ∧ 0 < q ∧ ∃ a z b : ℝ, -D < a ∧ a < z ∧ z < b ∧ b < D ∧
    Inside p q l u a ∧ 0 < T p q u z ∧ Inside p q l u b

theorem robust_split (hd : D ≤ 1) (hr : Robust p q l u D) :
    Split p q l u D := by
  obtain ⟨_,_,a,z,b,ha,haz,hzb,hb,ia,tz,ib⟩ := hr
  refine ⟨a,z,b,ha.le,haz,hzb,hb.le,
    inside_fit (domain (z := a) ⟨by linarith,by linarith⟩).1 ia,?_,
    inside_fit (domain (z := b) ⟨by linarith,by linarith⟩).1 ib⟩
  intro fz
  exact not_le_of_gt tz ((phase_elimination (domain (z := z)
    ⟨by linarith,by linarith⟩).1).mp fz).2.2

theorem split_open (hr : Robust p q l u D) :
    ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), Robust r.1 r.2 l u D := by
  obtain ⟨hp,hq,a,z,b,ha,haz,hzb,hb,ia,tz,ib⟩ := hr
  have hp' : ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), 0 < r.1 :=
    continuousAt_const.eventually_lt continuous_fst.continuousAt hp
  have hq' : ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), 0 < r.2 :=
    continuousAt_const.eventually_lt continuous_snd.continuousAt hq
  have ht : ∀ᶠ r : ℝ × ℝ in 𝓝 (p,q), 0 < T r.1 r.2 u z :=
    continuousAt_const.eventually_lt
      (show ContinuousAt (fun r : ℝ × ℝ => T r.1 r.2 u z) (p,q) by unfold T; fun_prop) tz
  filter_upwards [hp',hq',open_at_data ia,ht,open_at_data ib] with r ep eq ea et eb
  exact ⟨ep,eq,a,z,b,ha,haz,hzb,hb,ea,et,eb⟩

theorem tilt (p q u z e : ℝ) :
    T (p+e) (q+e) u z = T p q u z+G z*V z^2*e := by
  unfold T G
  ring

theorem split_exists (hd : 0 < D) (hd' : D ≤ 1)
    (hl : 0 ≤ l) (hlu : l < u) (hu : u ≤ 2) (hn : 0 < N u D (-u)) :
    ∃ p q : ℝ, Robust p q l u D := by
  obtain ⟨z,x,hz,hz',hx,hx',hn'⟩ := contact_location hd (hl.trans_lt hlu) hu hn
  let r := encode (A z) z u x
  let s := encode (B z) z u x
  have dz : -1 ≤ z ∧ z ≤ 1 := ⟨by linarith,by linarith⟩
  obtain ⟨hg,hv,_⟩ := domain dz
  have hr : 0 < r := encode_positive _ hx hx' hv
  have hs : 0 < s := encode_positive _ hx hx' hv
  obtain ⟨hX,hw,ht,hS⟩ := encode_data (p := r) (q := s) dz hn' rfl rfl
  have hi : X r s z^2 < W r s z := by rw [hX,hw]; nlinarith
  obtain ⟨⟨a,ha,ha',ia⟩,⟨b,hb,hb',ib⟩⟩ :=
    strict_sides hd' hz hz' hl hlu hu hi hw ht hS hs.le
  have hc : ContinuousAt (fun e : ℝ => (r+e,s+e)) 0 := by fun_prop
  have hh : Tendsto (fun e : ℝ => (r+e,s+e)) (𝓝 0) (𝓝 (r,s)) := by
    simpa using hc.tendsto
  obtain ⟨_,⟨e,he,ia',ib'⟩⟩ := choose_sides (hh.eventually
    ((open_at_data ia).and (open_at_data ib)))
  refine ⟨r+e,s+e,add_pos hr he,add_pos hs he,a,z,b,ha',ha,hb,hb',ia',?_,ib'⟩
  rw [tilt,ht,zero_add]
  positivity

theorem sharp_test (hd : D ≤ 1) (hl : 0 ≤ l) (hlu : l < u) (hu : u ≤ 2) :
    (∃ p q, 0 < p ∧ 0 < q ∧ Split p q l u D) ↔ 0 < D ∧ 0 < N u D (-u) := by
  constructor
  · rintro ⟨p,q,_,hq,hs⟩
    exact must_exceed hd hq.le (hl.trans_lt hlu) hu hs
  · rintro ⟨hd',hn⟩
    obtain ⟨p,q,h⟩ := split_exists hd' hd hl hlu hu hn
    exact ⟨p,q,h.1,h.2.1,robust_split hd h⟩

theorem calibrated_boundary :
    N (110/73) (1052597/10^7) (-(110/73)) < 0 ∧
    0 < N (110/73) (1052598/10^7) (-(110/73)) := by
  norm_num [N]

end

#print axioms domain
#print axioms mul_X
#print axioms weight
#print axioms xs_unique
#print axioms phase_elimination
#print axioms necessary_order
#print axioms circle_interval_test
#print axioms R_decreases
#print axioms circle_between
#print axioms cubic
#print axioms signs
#print axioms divided_secant
#print axioms superlevel
#print axioms fit_gap
#print axioms no_three
#print axioms slope
#print axioms both_circles
#print axioms tangent
#print axioms descending_crossing
#print axioms single_contact
#print axioms boundary_envelope
#print axioms must_exceed
#print axioms contact_location
#print axioms encode_positive
#print axioms encode_data
#print axioms choose_sides
#print axioms XWcont
#print axioms inside_fit
#print axioms strict_sides
#print axioms open_at_data
#print axioms open_at_shift
#print axioms robust_split
#print axioms split_open
#print axioms tilt
#print axioms split_exists
#print axioms sharp_test
#print axioms calibrated_boundary

end UnsignedMass
