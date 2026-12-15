import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- Pure short-range Cauchy profiles. The filtration axioms encode
support in multiples of one time unit. The analytic proof that the
wave multipliers carry this filtration is separate. -/
namespace ShellRange
variable {R : Type*} [CommRing R]

def gap (a b : R) := a*b - 1
def last (a b : R) := b*(1-gap a b)
def q (a b : R) := a^2 + gap a b ^2
def p (a b : R) := gap a b ^2 + last a b ^2
def mix (a b : R) := gap a b * (last a b - a)

theorem completion (a b : R) : a*last a b + gap a b ^2 = 1 := by
  unfold last gap
  ring

theorem symplectic (a b x y X Y : R) :
    (a*x + gap a b*y)*(-gap a b*X + last a b*Y)
    - (-gap a b*x + last a b*y)*(a*X + gap a b*Y) = x*Y-y*X := by
  calc
    _ = (a*last a b + gap a b ^2)*(x*Y-y*X) := by ring
    _ = _ := by rw [completion,one_mul]

theorem gram (a b : R) : q a b*p a b - mix a b ^2 = 1 := by
  calc
    _ = (a*last a b + gap a b ^2)^2 := by unfold q p mix; ring
    _ = _ := by rw [completion,one_pow]

structure RangeRule (R : Type*) [CommRing R] where
  r : R → ℕ → Prop
  unit : r 1 0
  grow : ∀ {x i j}, r x i → i ≤ j → r x j
  add : ∀ {x y i}, r x i → r y i → r (x+y) i
  sub : ∀ {x y i}, r x i → r y i → r (x-y) i
  mul : ∀ {x y i j}, r x i → r y j → r (x*y) (i+j)

theorem support (h : RangeRule R) {a b : R} (ha : h.r a 1) (hb : h.r b 1) :
    h.r (q a b) 4 ∧ h.r (mix a b) 5 ∧ h.r (p a b) 6 := by
  have hd : h.r (gap a b) 2 := h.sub (h.mul ha hb) (h.grow h.unit (by decide))
  have hc : h.r (last a b) 3 := h.mul hb (h.sub (h.grow h.unit (by decide)) hd)
  have hdd : h.r (gap a b ^2) 4 := by rw [sq]; exact h.mul hd hd
  refine ⟨?_,h.mul hd (h.sub hc (h.grow ha (by decide))),?_⟩
  · unfold q
    rw [sq a]
    exact h.add (h.grow (h.mul ha ha) (by decide)) hdd
  · unfold p
    rw [sq (last a b)]
    exact h.add (h.grow hdd (by decide)) (h.mul hc hc)

theorem occupancy (a b u : R) :
    u^2*q a b+p a b-2*u = (u*a-last a b)^2 + ((u-1)*gap a b)^2 := by
  calc
    _ = u^2*q a b + p a b - 2*u*(a*last a b+gap a b ^2) := by
      rw [completion,mul_one]
    _ = _ := by unfold q p; ring

theorem positive (a b u n : ℝ) (hu : 0 < u)
    (h : 4*u*n = u^2*q a b+p a b-2*u) : 0 ≤ n := by
  rw [occupancy] at h
  exact nonneg_of_mul_nonneg_right (h.symm ▸ add_nonneg (sq_nonneg _) (sq_nonneg _))
    (by positivity : 0 < 4*u)

theorem excited (a b u n : ℝ) (hu : 0 < u) (h1 : u ≠ 1) (hg : gap a b ≠ 0)
    (h : 4*u*n = u^2*q a b+p a b-2*u) : 0 < n := by
  rw [occupancy] at h
  have t := sq_pos_of_ne_zero (mul_ne_zero (sub_ne_zero.mpr h1) hg)
  have z : 0 < 4*u*n := h.symm ▸ add_pos_of_nonneg_of_pos (sq_nonneg _) t
  exact pos_of_mul_pos_right z (by positivity)

#print axioms completion
#print axioms symplectic
#print axioms gram
#print axioms support
#print axioms occupancy
#print axioms positive
#print axioms excited
end ShellRange
