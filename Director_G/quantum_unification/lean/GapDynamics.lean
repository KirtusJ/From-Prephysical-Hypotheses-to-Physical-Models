import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GapDynamics

/- w is omega squared. Each quadrature has entries F, G and C. -/
def move (w c s F G C : ℝ) :=
  (c^2*F+2*c*s*C+s^2*G,
   w^2*s^2*F-2*w*c*s*C+c^2*G,
   -w*c*s*F+(c^2-w*s^2)*C+c*s*G)

def det (F G C : ℝ) := F*G-C^2

theorem preserve (w c s F G C : ℝ) (h : c^2+w*s^2=1) :
    let r := move w c s F G C
    det r.1 r.2.1 r.2.2 = det F G C := by
  change det _ _ _ = _
  unfold det move
  dsimp only
  calc
    _ = (c^2+w*s^2)^2*(F*G-C^2) := by ring
    _ = _ := by rw [h]; ring

theorem cost (w c s F G C : ℝ) (h : c^2+w*s^2=1) :
    let r := move w c s F G C
    w*r.1+r.2.1 = w*F+G := by
  simp only [move]
  calc
    _ = (c^2+w*s^2)*(w*F+G) := by ring
    _ = _ := by rw [h, one_mul]

theorem sym (w c s F G C : ℝ) :
    let a := move w c s F G C
    let b := move w c (-s) F G C
    (a.2.1-w*a.1)+(b.2.1-w*b.1) = 2*(c^2-w*s^2)*(G-w*F) := by
  simp only [move]
  ring

theorem kernel (c c' s s' w F G : ℝ) :
    c*c'*F + s*s'*G = (c*c'+w*s*s')*F+s*s'*(G-w*F) := by ring

theorem difference (F G C w : ℝ) :
    (w*F+G)^2 - (G-w*F)^2 = 4*w*(det F G C+C^2) := by
  unfold det
  ring

theorem floorEnergy (F G C w R : ℝ)
    (hw : 0 ≤ w) (hF : 0 ≤ F) (hG : 0 ≤ G) (h : 1/4 ≤ det F G C)
    (hr : R^2=w+(G-w*F)^2) : R ≤ w*F+G := by
  have a : 1/4 ≤ det F G C + C^2 := by nlinarith
  have hb := mul_le_mul_of_nonneg_left a hw
  have hc : R^2 ≤ (w*F+G)^2 := by
    nlinarith only [difference F G C w, hr, hb]
  have he := add_nonneg (mul_nonneg hw hF) hG
  nlinarith

theorem rootTest (w r d f : ℝ) (hw : 0 < w) (hr : 0 ≤ r)
    (hr2 : r^2=w+d^2) (hp : 0 ≤ f) :
    1/4 ≤ f*(w*f+d) ↔ r ≤ 2*w*f+d := by
  have hh : 0 < r+d := by nlinarith
  have factor : (2*w*f+d-r)*(2*w*f+d+r)=4*w*(f*(w*f+d)-1/4) := by
    rw [show (2*w*f+d-r)*(2*w*f+d+r)=(2*w*f+d)^2-r^2 from by ring, hr2]
    ring
  have x : 0 < 2*w*f+d+r := by nlinarith [mul_nonneg hw.le hp]
  constructor
  · intro h
    have y := mul_nonneg hw.le (sub_nonneg.mpr h)
    by_contra! bad
    have a := mul_neg_of_neg_of_pos (sub_neg.mpr bad) x
    linarith
  intro h
  have a := mul_nonneg (sub_nonneg.mpr h) x.le
  by_contra! bad
  have b := mul_neg_of_pos_of_neg hw (sub_neg.mpr bad)
  linarith

theorem coefficient (w r d : ℝ) (hr : r^2=w+d^2) (hw : w≠0) :
    (r-d)/(2*w)=1/(2*(r+d)) := by
  have a : r+d≠0 := by
    intro e
    have b : r= -d := by linarith
    apply hw
    rw [b] at hr
    nlinarith
  field_simp
  nlinarith

#print axioms preserve
#print axioms cost
#print axioms sym
#print axioms kernel
#print axioms difference
#print axioms floorEnergy
#print axioms rootTest
#print axioms coefficient
end GapDynamics
