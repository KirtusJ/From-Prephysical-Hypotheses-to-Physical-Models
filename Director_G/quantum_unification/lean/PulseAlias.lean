import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace PulseAlias

theorem filter (T t x P : ℝ) (u : ℝ → ℝ)
    (low : u (x-(T-t)) = -2 * P) (high : u (x+(T-t)) = 0) :
    (u (x+(T-t)) - u (x-(T-t))) / 2 = P := by
  rw [high,low]
  ring

theorem projected (t x : ℝ) :
    (t+x) - t * 1 = x ∧ (t+x)^2 - t * (2*(t+x)) = x^2-t^2 := by
  constructor <;> ring

theorem recover_time {x t t' : ℝ} (ht : 0 < t) (ht' : 0 < t')
    (same : x^2-t^2=x^2-t'^2) : t=t' := by
  nlinarith

theorem fold (v h a b : ℝ) :
    v^2 + h * (2*a*v+2*b) - (v+a*h)^2 = 2*b*h - a^2*h^2 := by
  ring

theorem two_branches (h j a b : ℝ) (ne : h ≠ j) :
    2*b*h-a^2*h^2 = 2*b*j-a^2*j^2 ↔ 2*b = a^2*(h+j) := by
  rw [← sub_eq_zero, show 2*b*h-a^2*h^2-(2*b*j-a^2*j^2) =
       (h-j)*(2*b-a^2*(h+j)) by ring,mul_eq_zero]
  simp [sub_ne_zero.mpr ne,sub_eq_zero,ne]

theorem monotone_branch (h j a b : ℝ) (hh : a^2*h < b) (hj : a^2*j < b)
    (same : 2*b*h-a^2*h^2 = 2*b*j-a^2*j^2) : h=j := by
  by_contra hn
  have hc := (two_branches h j a b hn).mp same
  rw [mul_add] at hc
  linarith

theorem collision (z : ℝ) :
    let a : ℝ := 5/256
    let b : ℝ := 1/4096
    let h : ℝ := 3/5
    let j : ℝ := 17/25
    let v := z - a*h
    let w := z - a*j
    v ≠ w ∧ v+a*h = w+a*j ∧
    v^2 + h*(2*a*v+2*b) = w^2 + j*(2*a*w+2*b) ∧
    0 < 2*b-2*a^2*h ∧ 2*b-2*a^2*j < 0 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_⟩
  · intro h
    linarith
  · ring
  · ring
  · norm_num
  norm_num

theorem tilt :
    let a : ℝ := (1/16)^2 + 1/64
    let b : ℝ := (1/16)^3
    a = 5/256 ∧ b = 1/4096 ∧ b/a^2 = 16/25 ∧
      1 < 1/(3/5:ℝ) - 1/16 ∧ 1/(3/5:ℝ) - 1/16 < 3 ∧
      1 < 1/(17/25:ℝ) - 1/16 ∧ 1/(17/25:ℝ) - 1/16 < 3 := by
  norm_num

theorem normalized_difference (z z' h h' b : ℝ) (hb : 0 < b)
    (ne : z ≠ z' ∨ h ≠ h') :
    let d := |z-z'| + b * |h-h'|
    0 < d ∧ |(z-z')/d| + |(h-h')*b/d| = 1 := by
  intro d
  have hd : 0 < d := by
    unfold d
    rcases ne with hz|hh
    · exact add_pos_of_pos_of_nonneg (abs_pos.mpr (sub_ne_zero.mpr hz))
        (mul_nonneg hb.le (abs_nonneg _))
    exact add_pos_of_nonneg_of_pos (abs_nonneg _) (mul_pos hb (abs_pos.mpr (sub_ne_zero.mpr hh)))
  refine ⟨hd,?_⟩
  rw [abs_div,abs_div,abs_of_pos hd,abs_mul,abs_of_pos hb,← add_div,mul_comm _ b]
  exact div_self hd.ne'

theorem centered_cubic (v h a b g : ℝ) :
    let z := v + a*h
    v^3 + h*(3*a*v^2+6*b*v+6*g) - 3*z*(v^2+h*(2*a*v+2*b)) + 2*z^3 =
      2*a^3*h^3 - 6*a*b*h^2 + 6*g*h := by
  dsimp
  ring

-- One further tilted moment distinguishes the folded pair.
theorem rescue (h j : ℝ) (hj : j ≤ 1)
    (hp : 0 ≤ h) (hq : 0 ≤ j) (lt : h < j) :
    let a : ℝ := 5/256
    let b : ℝ := 1/4096
    let g : ℝ := 1/65536
    2*a^3*h^3 - 6*a*b*h^2 + 6*g*h < 2*a^3*j^3 - 6*a*b*j^2 + 6*g*j := by
  intro a b g
  have he : 0 < 2*a^3*(h^2+h*j+j^2)-6*a*b*(h+j)+6*g := by
    unfold a b g
    nlinarith [mul_nonneg hp hq,sq_nonneg h,sq_nonneg j]
  rw [← sub_pos]
  convert mul_pos (sub_pos.mpr lt) he using 1
  ring

#print axioms centered_cubic
#print axioms rescue
#print axioms filter
#print axioms projected
#print axioms recover_time
#print axioms fold
#print axioms two_branches
#print axioms monotone_branch
#print axioms collision
#print axioms tilt
#print axioms normalized_difference
end PulseAlias
