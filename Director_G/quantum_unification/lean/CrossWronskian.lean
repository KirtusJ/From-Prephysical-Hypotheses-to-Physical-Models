import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CrossWronskian

/- The determinant propagates singular coefficients and commutators.
   Rc, Rp are the regular solution at the initial point. -/
def area (c p v w : ℝ) := c*w-p*v

theorem derivative (c p v w a b : ℝ) :
    (-a*p)*w+c*(b*v)-(b*c)*v-p*(-a*w) = 0 := by ring

theorem residue (c p rc rp : ℝ) (nz : rc ≠ 0) :
    p = (area rc rp c p + rp*c)/rc := by
  unfold area
  field_simp

theorem line (rc rp c p : ℝ) (nz : rc ≠ 0 ∨ rp ≠ 0) :
    area rc rp c p = 0 ↔ ∃ u : ℝ, c = u*rc ∧ p = u*rp := by
  unfold area
  constructor
  · intro h
    rcases nz with h' | h'
    · refine ⟨c/rc, (div_mul_cancel₀ _ h').symm, ?_⟩
      field_simp
      linarith
    · refine ⟨p/rp, ?_, (div_mul_cancel₀ _ h').symm⟩
      field_simp
      linarith
  · rintro ⟨u,rfl,rfl⟩
    ring

theorem conjugate (rc rp : ℝ) (pos : 0 < rc^2+rp^2) :
    area (rc/(rc^2+rp^2)) (rp/(rc^2+rp^2)) (-rp) rc = 1 := by
  unfold area
  have h := pos.ne'
  field_simp
  ring

theorem constant (c p a b x y v w : ℝ) :
    area (c*x+p*y) (a*x+b*y) (c*v+p*w) (a*v+b*w) =
    (c*b-p*a) * area x y v w := by unfold area; ring

def variance (a b d x y : ℝ) := a*x^2+2*b*x*y+d*y^2
def covar (a b d x y v w : ℝ) := a*x*v + b*(x*w+y*v)+d*y*w

theorem gram (a b d x y v w : ℝ) :
    variance a b d x y * variance a b d v w - (covar a b d x y v w)^2 =
      (a*d-b^2) * (area x y v w)^2 := by
  unfold variance covar area
  ring

theorem noZero (a b d x y v w : ℝ) (hd : 1/4 ≤ a*d-b^2)
    (hu : area x y v w = 1) (hn : 0 ≤ variance a b d x y) :
    0 < variance a b d v w := by
  by_contra! he
  have g := gram a b d x y v w
  rw [hu,one_pow,mul_one] at g
  linarith [mul_nonpos_of_nonneg_of_nonpos hn he,sq_nonneg (covar a b d x y v w)]

theorem light (q b : ℝ) (hp : b ≠ 1) :
    (q-b*q)/(1-b^2) = q/(1+b) := by
  rw [show (1:ℝ)-b^2=(1-b)*(1+b) by ring, show q-b*q=(1-b)*q by ring]
  exact mul_div_mul_left _ _ (sub_ne_zero.mpr (Ne.symm hp))

#print axioms derivative
#print axioms residue
#print axioms line
#print axioms conjugate
#print axioms constant
#print axioms gram
#print axioms noZero
#print axioms light
end CrossWronskian
