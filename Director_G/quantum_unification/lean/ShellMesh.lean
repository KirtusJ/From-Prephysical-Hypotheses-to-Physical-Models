import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Discrete steps of the adaptive argument. Costs may be expectations.
Packing and projection probabilities are hypotheses, proved geometrically
in the text. No distribution on a continuous space is encoded here. -/
namespace ShellMesh
open Finset

/-- The weighted number estimate after the two frequency sums.
Choose u²=bE/w and a=E/w. -/
theorem absorb {a b u C : ℝ} (hC : 0 ≤ C) (h : b ≤ C*(a+u))
    (hu : u^2 ≤ b*a) (hb : 0 ≤ b) :
    b ≤ (2*C + C^2)*a := by
  rcases hb.eq_or_lt with z | p
  · have v : u^2 ≤ 0 := by simpa [← z] using hu
    have w : u = 0 := by nlinarith
    rw [← z,w,add_zero] at h
    rw [← z]
    nlinarith [mul_nonneg hC h]
  have g := mul_le_mul_of_nonneg_left hu (sq_nonneg C)
  have y := mul_le_mul_of_nonneg_left h hb
  apply le_of_mul_le_mul_left _ p
  nlinarith only [y,g,sq_nonneg (b-C*u)]

theorem annuli (c : ℕ → ℝ) (B : ℝ) (h : ∀ j, c j ≤ B*2^j) (k : ℕ) :
    ∑ j ∈ range k, c j ≤ B*(2^k-1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ,pow_succ]
    linarith only [ih,h k]

theorem packed {r C D count hit : ℝ} (hr : 0 < r) (hD : 0 ≤ D)
    (packing : count ≤ C*r^3) (angle : hit ≤ count * (D / r^2)) :
    hit ≤ (C*D)*r := by
  apply angle.trans
  apply (mul_le_mul_of_nonneg_right packing (div_nonneg hD (sq_nonneg r))).trans
  exact le_of_eq (by field_simp; ring)

theorem split {s b D far : ℝ} (hs : 0 < s) (hd : 0 ≤ D)
    (cap : b ≤ s^3) (h : far ≤ b * (D/s^2)) : far ≤ D*s := by
  apply h.trans
  apply (mul_le_mul_of_nonneg_right cap (div_nonneg hd (sq_nonneg s))).trans
  exact le_of_eq (by field_simp; ring)

/-- The near annuli and the far tail are optimized at one dyadic split. -/
theorem solidAngle (c count : ℕ → ℝ) {C D b far v : ℝ} {k : ℕ}
    (hc : 0 ≤ C) (hd : 0 ≤ D) (cap : b ≤ (2^k)^3) (bound : (2:ℝ)^k ≤ 2*v)
    (packing : ∀ j, count j ≤ C*(2^j)^3)
    (angle : ∀ j, c j ≤ count j*(D/(2^j)^2))
    (outside : far ≤ b*(D/(2^k)^2)) :
    (∑ j ∈ range k, c j) + far ≤ 2*(C*D+D)*v := by
  have inside := annuli c (C*D)
    (fun j => packed (by positivity) hd (packing j) (angle j)) k
  have tail := split (by positivity) hd cap outside
  have p : 0 ≤ C*D + D := by positivity
  linarith only [inside,tail,mul_nonneg hc hd,mul_le_mul_of_nonneg_left bound p]

/-- A propagated split within six side lengths of a marked descendant
cannot leave an incident cube of twice the size unsplit. -/
theorem balance {d d' r : ℝ} (hr : 0 < r) (h : d ≤ 6*r)
    (incident : d' ≤ d + 2*r) : d' < 6*(2*r) := by linarith

theorem chain (f : ℕ → ℤ) {k : ℤ} (h : ∀ i, f (i+1) ≤ f i + k) (n : ℕ) :
    f n ≤ f 0 + n*k := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ]
    linarith [h n]

#print axioms absorb
#print axioms annuli
#print axioms packed
#print axioms split
#print axioms solidAngle
#print axioms balance
#print axioms chain
end ShellMesh
