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


namespace SoftMatching

/-!
All masses in the rescaled coordinates X,Y,Z are real in this section.
The matching coefficients and the signs are hypotheses.
-/
noncomputable section

def triX (m L d U : ℝ) := 33*m/5+3*L/5-d+U
def triY (m L d U : ℝ) := m+L-3*d+U
def triZ (m d U : ℝ) := -3*m+2*d+U
def mass (X Y Z : ℝ) := (5*X-3*Y-2*Z)/36
def residual (X Y Z : ℝ) := 5*X-3*Y+10*Z

theorem reduction (F A B H M L d : ℝ) :
    let m := 2*(A-M)/3-B
    let U := F+6*(A-M)-4*B+H
    let t := L-m-H
    F-10*M+10*(A-B)+2*H/5-d+3*L/5 = triX m t d U ∧
    F-6*M+6*A-4*B-3*d+L = triY m t d U ∧
    F-4*M+4*A-B+H+2*d = triZ m d U := by
  simp only [triX,triY,triZ]
  exact ⟨by ring,by ring,by ring⟩

theorem coordinates (m L d U : ℝ) :
    let X := triX m L d U
    let Y := triY m L d U
    let Z := triZ m d U
    mass X Y Z = m ∧ residual X Y Z = 12*(U+2*d) ∧
      Y-Z-4*m = L-5*d := by
  simp only [mass,residual,triX,triY,triZ]
  exact ⟨by ring,by ring,by ring⟩

theorem equivalence (m L d U t : ℝ) :
    triX m (L+5*t) (d+t) (U-2*t) = triX m L d U ∧
    triY m (L+5*t) (d+t) (U-2*t) = triY m L d U ∧
    triZ m (d+t) (U-2*t) = triZ m d U := by
  unfold triX triY triZ
  exact ⟨by ring,by ring,by ring⟩

theorem coupled_shift (P q A B d : ℝ) (hd : d=8*P*q*(A-B)) :
    (A-B)*(40*P*q) = 5*d := by rw [hd]; ring

theorem exact_coexistence {m L P q d : ℝ}
    (hm : 0 < m) (hp : 0 < P) (hd : d=8*P*q*m)
    (hr : residual (triX m L d 0) (triY m L d 0) (triZ m d 0)=0) :
    q=0 := by
  rw [(coordinates m L d 0).2.1] at hr
  apply mul_left_cancel₀ (show 8*P*m ≠ 0 by positivity)
  rw [mul_zero]
  nlinarith only [hr,hd]

def Allowed (p q l u D E w : ℝ) : Prop :=
  -5*D ≤ w ∧ w ≤ 5*D ∧ l-p ≤ w ∧ w ≤ u-p ∧
    5*(q-E)/2 ≤ w ∧ w ≤ 5*(q+E)/2

theorem interval_sharp (p q l u D E w : ℝ) :
    Allowed p q l u D E w ↔ ∃ e z t : ℝ,
      p=t-5*z ∧ q=e+2*z ∧ w=5*z ∧ l ≤ t ∧ t ≤ u ∧ |z| ≤ D ∧ |e| ≤ E := by
  constructor
  · rintro ⟨a,b,c,d,f,g⟩
    refine ⟨q-2*w/5,w/5,p+w,by ring,by ring,by ring,by linarith,by linarith,?_,?_⟩
    · rw [abs_le]; constructor <;> linarith
    · rw [abs_le]; constructor <;> linarith
  · rintro ⟨e,z,t,h1,h2,h3,h4,h5,h6,h7⟩
    rw [abs_le] at h6 h7
    unfold Allowed
    obtain ⟨h6a,h6b⟩ := h6
    obtain ⟨h7a,h7b⟩ := h7
    refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem centered (l u D E w : ℝ) :
    Allowed ((l+u)/2) 0 l u D E w ↔
    |w| ≤ min (5*D) (min ((u-l)/2) (5*E/2)) := by
  unfold Allowed
  simp only [le_min_iff, abs_le]
  constructor
  · rintro ⟨a,b,c,d,e,f⟩
    refine ⟨⟨?_,?_⟩,⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith
  · rintro ⟨⟨a,b⟩,⟨c,d⟩,⟨e,f⟩⟩
    refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem max_width {l u D E p q w z : ℝ}
    (h1 : Allowed p q l u D E w) (h2 : Allowed p q l u D E z) :
    |w-z| ≤ min (10*D) (min (u-l) (5*E)) := by
  obtain ⟨a,b,c,d,e,f⟩ := h1
  obtain ⟨i,j,k,m,n,o⟩ := h2
  simp only [le_min_iff, abs_le]
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith

/-!
If only t and h may vary at each x, a zero least eigenvalue is an
intermediate-value condition. This abstraction isolates the topology.
-/

section Projection
variable {E : Type} (R : E → Prop) (g : ℝ → E → ℝ)

def OK (x : ℝ) : Prop := ∃ r, R r ∧ 0 ≤ g x r
def Interior (x : ℝ) : Prop := ∀ r, R r → 0 < g x r
def Edge (x : ℝ) : Prop := ∃ r, R r ∧ g x r = 0
def Band (P : ℝ → Prop) : Prop :=
  ∀ {x y z}, x ≤ y → y ≤ z → P x → P z → P y

theorem projection_formula {x : ℝ}
    (h : ∀ a b, R a → R b → g x a ≤ 0 → 0 ≤ g x b → Edge R g x) :
    Edge R g x ↔ OK R g x ∧ ¬Interior R g x := by
  constructor
  · rintro ⟨r,hr,he⟩
    exact ⟨⟨r,hr,he.ge⟩,fun hh => (hh r hr).ne he.symm⟩
  · rintro ⟨⟨b,hb,h2⟩,hi⟩
    unfold Interior at hi
    push_neg at hi
    obtain ⟨a,ha,h1⟩ := hi
    exact h a b ha hb h1 h2

theorem no_three_edges (h1 : Band (OK R g)) (h2 : Band (Interior R g))
    (h : ∀ x a b, R a → R b → g x a ≤ 0 → 0 ≤ g x b → Edge R g x)
    {a b c d e : ℝ} (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e)
    (fa : Edge R g a) (fb : ¬Edge R g b) (fc : Edge R g c)
    (fd : ¬Edge R g d) (fe : Edge R g e) : False := by
  have ha := (projection_formula R g (h a)).mp fa
  have hc := (projection_formula R g (h c)).mp fc
  have he := (projection_formula R g (h e)).mp fe
  have ib : Interior R g b := by
    by_contra f
    exact fb ((projection_formula R g (h b)).mpr ⟨h1 hab hbc ha.1 hc.1,f⟩)
  have id' : Interior R g d := by
    by_contra f
    exact fd ((projection_formula R g (h d)).mpr ⟨h1 hcd hde hc.1 he.1,f⟩)
  exact hc.2 (h2 hbc hcd ib id')
end Projection

/-- For t = 1/9 and squared normalized measurements 578/45, 18/85. -/
def aa (x h : ℝ) := (9*((-12*(578/45)+110/3)*x-h)-
    5*((-12*(18/85)+6)*x-h))/188
def bb (x h : ℝ) := (2*aa x h-((-12*(18/85)+6)*x-h))/6
def det (x h : ℝ) := (1/9-x^2)*(h-aa x h^2)-(bb x h-x*aa x h)^2

theorem radial_gap {h : ℝ} (hl : 0 < h) (hu : h ≤ 4) : 0 < det 0 h := by
  have he : det 0 h = h*(8836-2029*h)/79524 := by
    unfold det bb aa
    ring
  rw [he]
  exact div_pos (mul_pos hl (by linarith)) (by norm_num)

theorem radial_sides :
    det (-1/20) (1/9) < 0 ∧ 0 < det (-1/20) (16/9) ∧
    det (1/20) (1/9) < 0 ∧ 0 < det (1/20) (16/9) := by
  norm_num [det,aa,bb]

theorem radial_zero {x : ℝ} (hx : x = -1/20 ∨ x = 1/20) :
    ∃ h : ℝ, (1:ℝ)/9 < h ∧ h < 16/9 ∧ det x h = 0 := by
  obtain ⟨a,b,c,d⟩ := radial_sides
  have hn : det x (1/9) < 0 ∧ 0 < det x (16/9) := by
    rcases hx with e|e <;> rw [e]
    · exact ⟨a,b⟩
    · exact ⟨c,d⟩
  have hc : Continuous (det x) := by unfold det bb aa; fun_prop
  obtain ⟨h,⟨hl,hu⟩,hz⟩ := intermediate_value_Ioo
    (show (1:ℝ)/9 ≤ 16/9 by norm_num) hc.continuousOn
    (show (0:ℝ) ∈ Set.Ioo (det x (1/9)) (det x (16/9)) from hn)
  exact ⟨h,hl,hu,hz⟩

end

#print axioms reduction
#print axioms coordinates
#print axioms equivalence
#print axioms coupled_shift
#print axioms exact_coexistence
#print axioms interval_sharp
#print axioms centered
#print axioms max_width
#print axioms projection_formula
#print axioms no_three_edges
#print axioms radial_gap
#print axioms radial_sides
#print axioms radial_zero

end SoftMatching
