import Mathlib

/-! Three real amplitudes in blank, plus, minus order. The real orthogonal
map extends complex linearly. The two contacts are conditional swaps. -/
namespace BlankReturn
open Real
noncomputable section
abbrev V := ℝ × ℝ × ℝ

def sqnorm (v : V) := v.1^2 + v.2.1^2 + v.2.2^2
def plus : V := (0,1,0)
def minus : V := (0,0,1)
def cp (v : V) : V := (v.2.1,v.1,v.2.2)
def cm (v : V) : V := (v.2.2,v.2.1,v.1)
def circ (a b c : ℝ) (v : V) : V :=
  (a*v.1 + b*v.2.1 + c*v.2.2, a*v.2.1 + b*v.2.2 + c*v.1,
   a*v.2.2 + b*v.1 + c*v.2.1)

def A (t : ℝ) := (1+2*cos t)/3
def B (t : ℝ) := (1-cos t+√3*sin t)/3
def C (t : ℝ) := (1-cos t-√3*sin t)/3
def W (t : ℝ) := circ (A t) (B t) (C t)

theorem norm (t : ℝ) (v : V) : sqnorm (W t v) = sqnorm v := by
  have h : (√3 : ℝ)^2 = 3 := Real.sq_sqrt (by norm_num)
  have one : A t^2 + B t^2 + C t^2 = 1 := by
    unfold A B C
    linear_combination 2/9 * sin t^2 * h + 2/3 * Real.sin_sq_add_cos_sq t
  have zero : A t*B t + B t*C t + C t*A t = 0 := by
    unfold A B C
    linear_combination -1/9 * sin t^2 * h - 1/3 * Real.sin_sq_add_cos_sq t
  rcases v with ⟨x,y,z⟩
  simp only [sqnorm,W,circ]
  linear_combination (x^2+y^2+z^2) * one + 2*(x*y+y*z+z*x) * zero

theorem add (s t : ℝ) (v : V) : W s (W t v) = W (s+t) v := by
  have h : (√3 : ℝ)^2 = 3 := Real.sq_sqrt (by norm_num)
  have a : A s*A t + B s*C t + C s*B t = A (s+t) := by
    unfold A B C
    rw [cos_add]
    linear_combination -2/9 * sin s * sin t * h
  have b : A s*B t + B s*A t + C s*C t = B (s+t) := by
    unfold A B C
    rw [cos_add, sin_add]
    linear_combination 1/9 * sin s * sin t * h
  have c : A s*C t + B s*B t + C s*A t = C (s+t) := by
    unfold A B C
    rw [cos_add, sin_add]
    linear_combination 1/9 * sin s * sin t * h
  simp only [W,circ,← a,← b,← c]
  ext <;> ring

theorem laps (t : ℝ) (n : ℕ) (v : V) : (W t)^[n] v = W (n*t) v := by
  induction n with
  | zero => norm_num [W,circ,A,B,C]
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih, add, Nat.cast_succ, add_mul, one_mul, add_comm t]

theorem recover (t : ℝ) :
    cp (W t plus) = cm (W t minus) ∧ (W t plus).2.1 = A t ∧
    (W t minus).2.2 = A t ∧ sqnorm (cp (W t plus)) = 1 := by
  have h := norm t plus
  simp [sqnorm, W, circ, cp, cm, plus, minus] at *
  linarith

/-- Final marker states coincide and have unit norm. Each conditional
    probability of reading its original sign before that contact is 1/9. -/
theorem counterexample (n : ℕ) (hn : 0 < n) :
    let U := (W (π/(2*n)))^[n]
    cp (U plus) = cm (U minus) ∧ sqnorm (cp (U plus)) = 1 ∧
      (U plus).2.1^2 = 1/9 ∧ (U minus).2.2^2 = 1/9 := by
  have hn' : (n : ℝ) ≠ 0 := by positivity
  have e : (n : ℝ)*(π/(2*n)) = π/2 := by field_simp; ring
  dsimp only
  rw [laps, laps, e]
  obtain ⟨u,v,w,h⟩ := recover (π/2)
  rw [v,w]
  exact ⟨u,h,by norm_num [A],by norm_num [A]⟩
/-- The cyclic endpoint is a permutation. Even exact zero correctness is possible. -/
def shift (v : V) : V := (v.2.1,v.2.2,v.1)

theorem cyclic (v : V) :
    sqnorm (shift v) = sqnorm v ∧ shift (shift (shift v)) = v ∧
    cp (shift plus) = plus ∧ cm (shift minus) = plus ∧
    (shift plus).2.1 = 0 ∧ (shift minus).2.2 = 0 := by
  refine ⟨?_, rfl, rfl, rfl, rfl, rfl⟩
  simp only [sqnorm,shift]
  ring

end
#print axioms cyclic
#print axioms norm
#print axioms add
#print axioms laps
#print axioms recover
#print axioms counterexample
end BlankReturn
