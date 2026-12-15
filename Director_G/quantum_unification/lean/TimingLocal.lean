import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace TimingLocal

/- If a single consecutive block of increments is resampled, terms
outside this window vanish from the difference of the banded forms. -/

def nearby (a b n i : ℕ) : Prop := a ≤ i+n ∧ i ≤ b+n

theorem band (a b n i j : ℕ)
    (hn : i ≤ j+n ∧ j ≤ i+n)
    (hl : ¬ (i < a ∧ j < a)) (hr : ¬ (b < i ∧ b < j)) :
    nearby a b n i ∧ nearby a b n j := by
  unfold nearby
  omega

theorem outside (a b n i j : ℕ)
    (hn : i ≤ j+n ∧ j ≤ i+n)
    (ho : ¬ (nearby a b n i ∧ nearby a b n j)) :
    (i < a ∧ j < a) ∨ (b < i ∧ b < j) := by
  unfold nearby at ho
  omega

theorem interval (a b n i : ℕ) (h : nearby a b n i) (hw : b ≤ a+n) :
    a - n ≤ i ∧ i ≤ a - n + 3*n := by
  unfold nearby at h
  omega

theorem phase {K : Type*} [CommRing K] (u v x y z : K)
    (h : u*v = 1) : (u*x)*z*(v*y) = x*z*y := by
  calc
    _ = u*v*(x*z*y) := by ring
    _ = _ := by rw [h,one_mul]

theorem term {K : Type*} [CommRing K] (u v x y x' y' z : K)
    (a b n i j : ℕ) (hc : u*v = 1)
    (h₁ : ¬ (i ≤ j+n ∧ j ≤ i+n) → z = 0)
    (h₂ : i < a ∧ j < a → x'=x ∧ y'=y)
    (h₃ : b < i ∧ b < j → x'=u*x ∧ y'=v*y)
    (ho : ¬ (nearby a b n i ∧ nearby a b n j)) :
    x'*z*y' = x*z*y := by
  by_cases hr : i ≤ j+n ∧ j ≤ i+n
  · rcases outside a b n i j hr ho with hl|hh
    · rw [(h₂ hl).1,(h₂ hl).2]
    · rw [(h₃ hh).1,(h₃ hh).2,phase u v x y z hc]
  · simp [h₁ hr]

theorem squares (n d groups reach : ℝ) (hd : 0 < d) (hn : 1 ≤ n)
    (hg : groups*n ≤ 2*d) (hg₀ : 0 ≤ groups)
    (hr : 0 ≤ reach) (hb : reach ≤ 3*n+2) :
    groups * (8*reach/d)^2 ≤ 3200*n/d := by
  have h₁ : reach^2 ≤ (5*n)^2 := by nlinarith
  have h₂ := mul_le_mul_of_nonneg_left h₁ hg₀
  have h₃ := mul_le_mul_of_nonneg_right hg (show 0 ≤ n by linarith)
  rw [div_pow,← mul_div_assoc,div_le_div_iff₀ (sq_pos_of_pos hd) hd]
  linarith only [mul_le_mul_of_nonneg_right h₂ hd.le,
    mul_le_mul_of_nonneg_right h₃ hd.le]

#print axioms band
#print axioms outside
#print axioms interval
#print axioms phase
#print axioms term
#print axioms squares
end TimingLocal
