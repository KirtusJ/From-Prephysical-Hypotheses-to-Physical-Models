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


namespace ComplexShift

/-!
For three observed magnitudes with two complex corrections a rank-three
real Gram relaxation gives the exact projection to (Re z, |w|^2).
Here p and q are fixed squared ratios of the measured moduli.
-/
open Real Topology Filter

noncomputable section

/-- The squared modulus of the denominator. -/
def scale (x t : ℝ) := 9-12*x+4*t

/-- Linear terms left after the known squares have been removed. -/
def U (p x t h : ℝ) := p*scale x t-121+110*x/3-25*t/9-h
def V (q x t h : ℝ) := q*scale x t-1+6*x-9*t-h
def a (p q x t h : ℝ) := (9*U p x t h-5*V q x t h)/188
def b (p q x t h : ℝ) := (2*a p q x t h-V q x t h)/6

/-- Gram inequality after eliminating the first coordinate by a Schur complement. -/
def Cone (x t h r s : ℝ) : Prop :=
  ∀ i j : ℝ, 0 ≤ i^2*t+2*i*j*s+j^2*h-(i*x+j*r)^2

def Relax (p q x t h : ℝ) : Prop :=
  Cone x t h (a p q x t h) (b p q x t h)

def Actual (p q D x h : ℝ) : Prop :=
  ∃ y r v : ℝ, x^2+y^2 ≤ D^2 ∧ r^2+v^2=h ∧
    (11-5*x/3+r)^2+(-5*y/3+v)^2 = p*((3-2*x)^2+4*y^2) ∧
    (1-3*x+r)^2+(-3*y+v)^2 = q*((3-2*x)^2+4*y^2)

variable {p q x y r s v t h D : ℝ}

theorem nonzero_scale (hd : D ≤ 1) (hd' : 0 ≤ D) (ht : t ≤ D^2)
    (hx : x^2 ≤ t) : 1 ≤ scale x t := by
  unfold scale
  have : x ≤ 1 := by nlinarith
  nlinarith [sq_nonneg (x-1)]

theorem invert_gram :
    a p q x t h = r ∧ b p q x t h = s ↔
    22*r-10*s/3 = U p x t h ∧ 2*r-6*s = V q x t h := by
  unfold b a
  constructor
  · rintro ⟨hr,hs⟩
    constructor <;> linarith
  · rintro ⟨hu,hv⟩
    constructor <;> linarith

theorem exact_moduli (ht : x^2+y^2=t) (hh : r^2+v^2=h) :
    a p q x t h = r ∧ b p q x t h = x*r+y*v ↔
    (11-5*x/3+r)^2+(-5*y/3+v)^2 = p*((3-2*x)^2+4*y^2) ∧
    (1-3*x+r)^2+(-3*y+v)^2 = q*((3-2*x)^2+4*y^2) := by
  rw [invert_gram]
  unfold U V scale
  rw [← ht, ← hh]
  constructor
  · rintro ⟨he,hf⟩
    exact ⟨by linear_combination he, by linear_combination hf⟩
  · rintro ⟨he,hf⟩
    exact ⟨by linear_combination he, by linear_combination hf⟩

theorem actual_to_relaxed (f : Actual p q D x h) :
    ∃ t ≤ D^2, Relax p q x t h := by
  obtain ⟨y,r,v,hy,hh,he,hf⟩ := f
  refine ⟨x^2+y^2,hy,?_⟩
  obtain ⟨ha,hb⟩ := (exact_moduli rfl hh).mpr ⟨he,hf⟩
  unfold Relax
  rw [ha,hb,← hh]
  intro i j
  nlinarith only [sq_nonneg (i*y+j*v)]

theorem cone_facts (hc : Cone x t h r s) :
    x^2 ≤ t ∧ r^2 ≤ h ∧ (s-x*r)^2 ≤ (t-x^2)*(h-r^2) := by
  have ht : x^2 ≤ t := by nlinarith only [hc 1 0]
  have hh : r^2 ≤ h := by nlinarith only [hc 0 1]
  refine ⟨ht,hh,?_⟩
  rcases lt_or_eq_of_le ht with ha|ha
  · apply le_of_mul_le_mul_left _ (sub_pos.mpr ha)
    have e := hc (x*r-s) (t-x^2)
    nlinarith only [e]
  · rcases lt_or_eq_of_le hh with hb|hb
    · apply le_of_mul_le_mul_left _ (sub_pos.mpr hb)
      have e := hc (h-r^2) (x*r-s)
      nlinarith only [e]
    · rw [ha,hb,sub_self,sub_self,zero_mul]
      have e := hc 1 1
      have e' := hc 1 (-1)
      have eh : s = x*r := by nlinarith only [ha,hb,e,e']
      rw [eh,sub_self,zero_pow (by decide : 2 ≠ 0)]

/-- The signed gap vanishes exactly at the relevant boundary. -/
def gap (d e f : ℝ) := d+e-√((d-e)^2+4*f^2)

theorem below (e f : ℝ) : gap 0 e f ≤ 0 := by
  unfold gap
  have he := Real.sq_sqrt (show 0 ≤ (0-e)^2+4*f^2 by positivity)
  nlinarith only [he,Real.sqrt_nonneg ((0-e)^2+4*f^2),sq_nonneg f]

theorem above (hc : Cone x t h r s) :
    0 ≤ gap (t-x^2) (h-r^2) (s-x*r) := by
  obtain ⟨ht,hh,hd⟩ := cone_facts hc
  rw [gap, sub_nonneg, Real.sqrt_le_iff]
  exact ⟨by linarith, by nlinarith only [hd]⟩

theorem rank_one {d e f : ℝ} (hd : 0 ≤ d) (hg : gap d e f = 0) :
    ∃ y v : ℝ, y^2=d ∧ v^2=e ∧ f=y*v := by
  have hs : d+e = √((d-e)^2+4*f^2) := sub_eq_zero.mp hg
  have hdet : d*e=f^2 := by
    have hh : (d+e)^2=(d-e)^2+4*f^2 := by
      rw [hs, Real.sq_sqrt (by positivity)]
    nlinarith only [hh]
  have he : 0 ≤ e := by
    rcases lt_or_eq_of_le hd with h|h
    · exact nonneg_of_mul_nonneg_right (by rw [hdet]; positivity) h
    · linarith only [h, hs, Real.sqrt_nonneg ((d-e)^2+4*f^2)]
  rcases lt_or_eq_of_le hd with h|h
  · have hr : 0 < √d := Real.sqrt_pos.mpr h
    refine ⟨√d,f / √d, Real.sq_sqrt hd,?_,?_⟩
    · rw [div_pow, Real.sq_sqrt hd, div_eq_iff h.ne', ← hdet, mul_comm]
    · rw [mul_div_cancel₀ _ hr.ne']
  · have hf : f = 0 := by rw [← h,zero_mul] at hdet; nlinarith only [hdet]
    exact ⟨0,√e,by linarith,Real.sq_sqrt he,by simp [hf]⟩

theorem reduce_rank (hc : Relax p q x t h) :
    ∃ t' ≤ t, ∃ y v, x^2+y^2=t' ∧ a p q x t' h^2+v^2=h ∧
      b p q x t' h=x*a p q x t' h+y*v := by
  let F (j : ℝ) := gap (j-x^2) (h-a p q x j h^2)
    (b p q x j h-x*a p q x j h)
  have hf : Continuous F := by
    unfold F gap
    apply Continuous.sub
    · unfold a U V scale
      fun_prop
    · apply Real.continuous_sqrt.comp
      unfold b a U V scale
      fun_prop
  have hl : F (x^2) ≤ 0 := by unfold F; rw [sub_self]; exact below _ _
  have hu : 0 ≤ F t := above hc
  obtain ⟨j,⟨hj,hj'⟩,he⟩ := intermediate_value_Icc
    (cone_facts hc).1 hf.continuousOn (show (0 : ℝ) ∈ Set.Icc (F (x^2)) (F t) from ⟨hl,hu⟩)
  obtain ⟨y,v,hd,hh,hs⟩ := rank_one (sub_nonneg.mpr hj) he
  exact ⟨j,hj',y,v,by linarith only [hd],by linarith only [hh],by linarith only [hs]⟩

theorem exact_relaxation : Actual p q D x h ↔ ∃ t ≤ D^2, Relax p q x t h := by
  refine ⟨actual_to_relaxed,?_⟩
  rintro ⟨t,ht,hc⟩
  obtain ⟨j,hj,y,v,hy,hh,hs⟩ := reduce_rank hc
  exact ⟨y,a p q x j h,v,hy.le.trans (hj.trans ht),hh,
    (exact_moduli hy hh).mp ⟨rfl,hs⟩⟩

def blend (c x y : ℝ) := (1-c)*x+c*y

theorem blend_le {c x y a : ℝ} (hc : 0 ≤ c) (hc' : c ≤ 1)
    (hx : x ≤ a) (hy : y ≤ a) : blend c x y ≤ a := by
  unfold blend
  nlinarith only [mul_nonneg (sub_nonneg.mpr hc') (sub_nonneg.mpr hx),
    mul_nonneg hc (sub_nonneg.mpr hy)]

theorem le_blend {c x y a : ℝ} (hc : 0 ≤ c) (hc' : c ≤ 1)
    (hx : a ≤ x) (hy : a ≤ y) : a ≤ blend c x y := by
  unfold blend
  nlinarith only [mul_nonneg (sub_nonneg.mpr hc') (sub_nonneg.mpr hx),
    mul_nonneg hc (sub_nonneg.mpr hy)]

theorem cone_convex {x' t' h' r' s' c : ℝ}
    (hc : 0 ≤ c) (hc' : c ≤ 1)
    (he : Cone x t h r s) (hf : Cone x' t' h' r' s') :
    Cone (blend c x x') (blend c t t') (blend c h h') (blend c r r') (blend c s s') := by
  intro i j
  have h1 := mul_nonneg (sub_nonneg.mpr hc') (he i j)
  have h2 := mul_nonneg hc (hf i j)
  have h3 := mul_nonneg (mul_nonneg hc (sub_nonneg.mpr hc'))
    (sq_nonneg (i*(x-x')+j*(r-r')))
  unfold blend
  linear_combination h1+h2+h3

theorem relaxed_blend {x' t' h' c : ℝ}
    (hc : 0 ≤ c) (hc' : c ≤ 1)
    (he : Relax p q x t h) (hf : Relax p q x' t' h') :
    Relax p q (blend c x x') (blend c t t') (blend c h h') := by
  have ha : a p q (blend c x x') (blend c t t') (blend c h h') =
      blend c (a p q x t h) (a p q x' t' h') := by
    unfold a U V scale blend
    ring
  have hb : b p q (blend c x x') (blend c t t') (blend c h h') =
      blend c (b p q x t h) (b p q x' t' h') := by
    unfold b
    rw [ha]
    unfold V scale blend
    ring
  unfold Relax
  rw [ha,hb]
  exact cone_convex hc hc' he hf

theorem projected_convex {x' h' c : ℝ} (hc : 0 ≤ c) (hc' : c ≤ 1)
    (he : Actual p q D x h) (hf : Actual p q D x' h') :
    Actual p q D (blend c x x') (blend c h h') := by
  obtain ⟨t,ht,h1⟩ := exact_relaxation.mp he
  obtain ⟨t',ht',h2⟩ := exact_relaxation.mp hf
  exact exact_relaxation.mpr ⟨blend c t t',blend_le hc hc' ht ht',
    relaxed_blend hc hc' h1 h2⟩

def Possible (p q D l u x : ℝ) : Prop :=
  ∃ h, l^2 ≤ h ∧ h ≤ u^2 ∧ Actual p q D x h

theorem interval {l u x' z : ℝ} (h1 : Possible p q D l u x)
    (h2 : Possible p q D l u x') (ha : x ≤ z) (hb : z ≤ x') :
    Possible p q D l u z := by
  rcases eq_or_lt_of_le (ha.trans hb) with hh|hh
  · rwa [show z = x by linarith]
  let c := (z-x)/(x'-x)
  have hc : 0 ≤ c := div_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hh.le)
  have hc' : c ≤ 1 := (div_le_one (sub_pos.mpr hh)).mpr (by linarith)
  have hz : blend c x x'=z := by
    have h3 := div_mul_cancel₀ (z-x) (sub_ne_zero.mpr hh.ne')
    unfold blend c
    nlinarith only [h3]
  obtain ⟨h,hl,hu,he⟩ := h1
  obtain ⟨h',hl',hu',hf⟩ := h2
  rw [← hz]
  exact ⟨blend c h h',le_blend hc hc' hl hl',blend_le hc hc' hu hu',
    projected_convex hc hc' he hf⟩

theorem bridge :
    Actual (1600/81) (4/9) 1 (1/3) (133/108) := by
  have h1 : Actual (1600/81) (4/9) 1 (3/20) (25/16) := by
    refine ⟨0,5/4,0,?_⟩
    norm_num
  have h2 : Actual (1600/81) (4/9) 1 (6/13) 1 := by
    refine ⟨0,-1,0,?_⟩
    norm_num
  have h := projected_convex (c := 143/243) (by norm_num) (by norm_num) h1 h2
  norm_num [blend] at h
  exact h

end

#print axioms nonzero_scale
#print axioms invert_gram
#print axioms exact_moduli
#print axioms actual_to_relaxed
#print axioms cone_facts
#print axioms below
#print axioms above
#print axioms rank_one
#print axioms reduce_rank
#print axioms exact_relaxation
#print axioms blend_le
#print axioms le_blend
#print axioms cone_convex
#print axioms relaxed_blend
#print axioms projected_convex
#print axioms interval
#print axioms bridge

end ComplexShift
