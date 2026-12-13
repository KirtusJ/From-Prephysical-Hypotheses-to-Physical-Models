import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Quantitative return visibility on the 42 five-lag coefficient sequences.
The separate carrier enumeration produces this ordered table. The universal
inequality on its entries and attainment of its constant are proved below. -/

namespace FiveTickReturn

abbrev Pattern := List (ℤ × ℤ)

/-- Index 0 is free lag 1. Dividing these weighted coefficients by 32
restores the physical denominator `2 ^ (lag.val + 1)`. -/
def scaled (p : Pattern) (lag : Fin 5) : ℤ × ℤ :=
  let z := p.getD lag.val (0, 0)
  let w : ℤ := 2 ^ (4 - lag.val)
  (w * z.1, w * z.2)

/-- Untagged minus tagged return probability for `h = 1 − Re g`, `y = Im g`. -/
noncomputable def change (p : Pattern) (lag : Fin 5) (h y : ℝ) : ℝ :=
  ((scaled p lag).1 * h + (scaled p lag).2 * y) / 32

structure Certificate where
  first : Fin 5
  second : Fin 5
  u : ℤ
  v : ℤ
  deriving DecidableEq

def Valid (p : Pattern) (c : Certificate) : Prop :=
  let a := scaled p c.first
  let b := scaled p c.second
  0 < |c.u| + |c.v| ∧ c.u * a.2 + c.v * b.2 = 0 ∧
    32 * (|c.u| + |c.v|) ≤ 12 * (c.u * a.1 + c.v * b.1)

instance (p : Pattern) (c : Certificate) : Decidable (Valid p c) := by
  unfold Valid
  infer_instance

/-- Raw Gaussian integer coefficients at lags one through five, paired with
two signed integer weights that cancel the imaginary overlap component. -/
def table : List (Pattern × Certificate) := [
  ([(-1, 0), (0, 0), (4, 0), (0, 0), (-16, 0)], ⟨0, 0, -1, 0⟩),
  ([(0, -1), (0, 0), (-4, 0), (0, 0), (0, 16)], ⟨2, 0, -1, 0⟩),
  ([(0, -1), (0, 0), (0, 0), (0, 0), (16, 0)], ⟨4, 0, 1, 0⟩),
  ([(0, -1), (0, 0), (4, 0), (0, 0), (0, -16)], ⟨2, 0, 1, 0⟩),
  ([(0, -1), (2, 0), (0, 0), (0, -8), (16, 0)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (-1, 0), (0, 0), (-4, 0), (16, 0)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (0, 0), (0, 0), (0, 0)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (0, 0), (4, -2), (12, 4)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (0, 0), (4, 0), (16, 0)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (0, 0), (4, 2), (12, -4)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (2, -2), (-2, 0), (12, 4)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (2, 2), (-2, 0), (12, -4)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (-1, 0), (4, 0), (0, 0), (0, 0)], ⟨1, 0, -1, 0⟩),
  ([(0, 0), (0, -1), (-2, 0), (8, 0), (0, 0)], ⟨2, 0, -1, 0⟩),
  ([(0, 0), (0, -1), (-2, 2), (2, -4), (4, 4)], ⟨1, 2, -1, -1⟩),
  ([(0, 0), (0, -1), (0, -2), (4, 0), (16, 0)], ⟨3, 0, 1, 0⟩),
  ([(0, 0), (0, -1), (0, 0), (0, 2), (-4, 4)], ⟨1, 4, -1, -2⟩),
  ([(0, 0), (0, -1), (0, 0), (2, 4), (4, -4)], ⟨1, 4, -1, 2⟩),
  ([(0, 0), (0, -1), (0, 2), (-4, 0), (16, 0)], ⟨3, 0, -1, 0⟩),
  ([(0, 0), (0, -1), (2, -2), (4, 2), (12, 4)], ⟨1, 2, -1, 1⟩),
  ([(0, 0), (0, -1), (2, 0), (8, 0), (0, 0)], ⟨2, 0, 1, 0⟩),
  ([(0, 0), (0, 1), (-2, -2), (2, 4), (4, -4)], ⟨1, 2, -1, -1⟩),
  ([(0, 0), (0, 1), (-2, 0), (8, 0), (0, 0)], ⟨2, 0, -1, 0⟩),
  ([(0, 0), (0, 1), (0, -2), (-4, 0), (16, 0)], ⟨3, 0, -1, 0⟩),
  ([(0, 0), (0, 1), (0, 0), (0, -2), (-4, -4)], ⟨1, 4, -1, -2⟩),
  ([(0, 0), (0, 1), (0, 0), (2, -4), (4, 4)], ⟨1, 4, -1, 2⟩),
  ([(0, 0), (0, 1), (0, 2), (4, 0), (16, 0)], ⟨3, 0, 1, 0⟩),
  ([(0, 0), (0, 1), (2, 0), (8, 0), (0, 0)], ⟨2, 0, 1, 0⟩),
  ([(0, 0), (0, 1), (2, 2), (4, -2), (12, -4)], ⟨1, 2, -1, 1⟩),
  ([(0, 0), (1, 0), (0, 0), (-4, 0), (0, 0)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (0, 0), (0, 0), (0, 0)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (0, 0), (2, -4), (-4, 4)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (0, 0), (2, 4), (-4, -4)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (0, 0), (4, 0), (0, 0)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (2, -2), (4, -2), (4, 12)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (2, 2), (4, 2), (4, -12)], ⟨1, 0, 1, 0⟩),
  ([(0, 0), (1, 0), (4, 0), (0, 0), (0, 0)], ⟨1, 0, 1, 0⟩),
  ([(0, 1), (0, 0), (-4, 0), (0, 0), (0, -16)], ⟨2, 0, -1, 0⟩),
  ([(0, 1), (0, 0), (0, 0), (0, 0), (16, 0)], ⟨4, 0, 1, 0⟩),
  ([(0, 1), (0, 0), (4, 0), (0, 0), (0, 16)], ⟨2, 0, 1, 0⟩),
  ([(0, 1), (2, 0), (0, 0), (0, 8), (16, 0)], ⟨1, 0, 1, 0⟩),
  ([(1, 0), (0, 0), (4, 0), (0, 0), (16, 0)], ⟨0, 0, 1, 0⟩)]

theorem table_shape : table.length = 42 ∧ (table.map Prod.fst).Nodup ∧
    ∀ e ∈ table, e.1.length = 5 := by decide

theorem table_valid : ∀ e ∈ table, Valid e.1 e.2 := by decide

/-- A dual certificate removes the nuisance variable y for every real y. -/
private theorem pair_bound {a b c d u v : ℝ}
    (nonzero : 0 < |u| + |v|) (kills : u*b + v*d = 0)
    (bound : 32*(|u| + |v|) ≤ 12*(u*a + v*c)) {h : ℝ} (hh : 0 ≤ h) (y : ℝ) :
    h/12 ≤ |(a*h + b*y)/32| ∨ h/12 ≤ |(c*h + d*y)/32| := by
  let z := max |a*h + b*y| |c*h + d*y|
  have combine : (u*a + v*c)*h = u*(a*h + b*y) + v*(c*h + d*y) := by
    calc
      _ = u*(a*h + b*y) + v*(c*h + d*y) - (u*b + v*d)*y := by ring
      _ = _ := by rw [kills, zero_mul, sub_zero]
  have upper : (u*a + v*c)*h ≤ (|u| + |v|)*z := by
    calc
      _ = _ := combine
      _ ≤ |u*(a*h + b*y)| + |v*(c*h + d*y)| :=
        add_le_add (le_abs_self _) (le_abs_self _)
      _ = |u| * |a*h + b*y| + |v| * |c*h + d*y| := by rw [abs_mul, abs_mul]
      _ ≤ |u| * z + |v| * z :=
        add_le_add (mul_le_mul_of_nonneg_left (le_max_left _ _) (abs_nonneg _))
          (mul_le_mul_of_nonneg_left (le_max_right _ _) (abs_nonneg _))
      _ = _ := by ring
  have scaled_bound := mul_le_mul_of_nonneg_right bound hh
  by_contra! small
  obtain ⟨s₁,s₂⟩ := small
  rw [abs_div, abs_of_pos (by norm_num : (0:ℝ)<32)] at s₁ s₂
  have small_peak : z < 32*h/12 := max_lt (by linarith) (by linarith)
  have impossible := mul_lt_mul_of_pos_left small_peak nonzero
  nlinarith only [scaled_bound, upper, impossible]

theorem certified_margin {p : Pattern} {c : Certificate} (cert : Valid p c)
    {h : ℝ} (hh : 0 ≤ h) (y : ℝ) :
    ∃ lag : Fin 5, h / 12 ≤ |change p lag h y| := by
  obtain ⟨pos,zero,scale⟩ := cert
  have bound := pair_bound (a := ((scaled p c.first).1 : ℝ))
    (b := ((scaled p c.first).2 : ℝ)) (c := ((scaled p c.second).1 : ℝ))
    (d := ((scaled p c.second).2 : ℝ)) (u := (c.u : ℝ)) (v := (c.v : ℝ))
    (by exact_mod_cast pos) (by exact_mod_cast zero) (by exact_mod_cast scale) hh y
  rcases bound with first | second
  · exact ⟨c.first, first⟩
  · exact ⟨c.second, second⟩

theorem five_tick_visibility {p : Pattern} (member : p ∈ table.map Prod.fst)
    (g : ℂ) (disk : g.re ^ 2 + g.im ^ 2 ≤ 1) :
    ∃ lag : Fin 5, (1 - g.re)/12 ≤ |change p lag (1-g.re) g.im| := by
  obtain ⟨⟨p',c⟩, belongs, rfl⟩ := List.mem_map.mp member
  have hh : 0 ≤ 1 - g.re := by nlinarith only [disk, sq_nonneg g.im, sq_nonneg (g.re-1)]
  exact certified_margin (table_valid _ belongs) hh g.im

/-- Orthogonal pointer states give g=0. The sharp bound in this case is 1/8. -/
theorem orthogonal_tags {p : Pattern} (member : p ∈ table.map Prod.fst) :
    ∃ lag : Fin 5, 1/8 ≤ |change p lag 1 0| := by
  have checked : ∀ e ∈ table, ∃ lag : Fin 5, (4 : ℤ) ≤ |(scaled e.1 lag).1| := by decide
  obtain ⟨⟨p',c⟩, belongs, rfl⟩ := List.mem_map.mp member
  obtain ⟨lag, mark⟩ := checked _ belongs
  have markR : (4 : ℝ) ≤ |((scaled p' lag).1 : ℝ)| := by exact_mod_cast mark
  refine ⟨lag, ?_⟩
  simp only [change, mul_one, mul_zero, add_zero, abs_div,
    abs_of_pos (by norm_num : (0 : ℝ) < 32)]
  linarith

def worstPattern : Pattern := [(0,0),(0,-1),(0,0),(0,2),(-4,4)]

/-- Sharp attained bound. At g=(1+3i)/10 the two lags attaining the
maximum are 2 and 5. At g=0 only lag 5 distinguishes the reads. -/
theorem sharpness :
    worstPattern ∈ table.map Prod.fst ∧
    (1/10:ℝ)^2 + (3/10)^2 ≤ 1 ∧
    (∀ t : Fin 5, |change worstPattern t (9/10) (3/10)| ≤ (9/10)/12) ∧
    |change worstPattern 1 (9/10) (3/10)| = (9/10)/12 ∧
    |change worstPattern 4 (9/10) (3/10)| = (9/10)/12 ∧
    (∀ t : Fin 5, t.val < 4 → change worstPattern t 1 0 = 0) ∧
    |change worstPattern 4 1 0| = 1/8 := by
  refine ⟨by decide, by norm_num, ?_, ?_, ?_, ?_, ?_⟩
  · intro t
    fin_cases t <;> norm_num [abs_le, change, scaled, worstPattern, List.getD]
  · norm_num [change, scaled, worstPattern, List.getD]
  · change |change worstPattern ⟨4, by decide⟩ (9/10) (3/10)| = (9/10)/12
    norm_num [change, scaled, worstPattern, List.getD, abs_div]
  · intro t ht
    fin_cases t <;> norm_num [change, scaled, worstPattern, List.getD] at *
  · change |change worstPattern ⟨4, by decide⟩ 1 0| = 1/8
    norm_num [change, scaled, worstPattern, List.getD, abs_div]

#print axioms five_tick_visibility
#print axioms orthogonal_tags
#print axioms sharpness

end FiveTickReturn
