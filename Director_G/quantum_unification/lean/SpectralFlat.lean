import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace SpectralFlat

open Filter Real
open scoped Topology
noncomputable section

def num (a t : ℝ) := 1 + 2*a*t + t^2
def den (t : ℝ) := 1-t^2
def rem (a x : ℝ) := Real.log (num a (exp (-x)) / den (exp (-x)))

theorem sandwich {a t : ℝ} (ha : |a| ≤ 1) (ht : 0 ≤ t) :
    (1-t)^2 ≤ num a t ∧ num a t ≤ (1+t)^2 := by
  obtain ⟨l,h⟩ := abs_le.mp ha
  unfold num
  constructor <;> nlinarith

theorem upper {a t : ℝ} (ha : |a| ≤ 1) (ht : 0 ≤ t) (hs : t ≤ 1/2) :
    num a t ≤ (1+4*t) * den t ∧ den t ≤ (1+4*t) * num a t := by
  obtain ⟨l,h⟩ := sandwich ha ht
  have h0 : 0 ≤ 1+t := by linarith
  have h1 : 0 ≤ 1-t := by linarith
  have h2 : 0 ≤ 1-2*t := by linarith
  have h3 : 0 ≤ 1+4*t := by linarith
  unfold den
  constructor
  · exact le_trans h (by linarith [mul_nonneg (mul_nonneg ht h2) h0])
  · refine le_trans ?_ (mul_le_mul_of_nonneg_left l h3)
    linarith [mul_nonneg (mul_nonneg ht h2) h1]

theorem err {a t : ℝ} (ha : |a| ≤ 1) (ht : 0 ≤ t) (hs : t ≤ 1/2) :
    |Real.log (num a t / den t)| ≤ 4*t := by
  have hl := (sandwich ha ht).1
  have hn : 0 < num a t := lt_of_lt_of_le (sq_pos_of_pos (by linarith : 0 < 1-t)) hl
  have hd : 0 < den t := by unfold den; nlinarith
  have ⟨u,v⟩ := upper ha ht hs
  apply abs_le.mpr
  constructor
  · have b : den t / num a t ≤ 1+4*t := (div_le_iff₀ hn).mpr v
    have c := Real.log_le_sub_one_of_pos (div_pos hd hn)
    rw [← inv_div, Real.log_inv] at c
    rw [← inv_div] at b
    linarith
  · have b : num a t / den t ≤ 1+4*t := (div_le_iff₀ hd).mpr u
    linarith [Real.log_le_sub_one_of_pos (div_pos hn hd)]

theorem bound {a x : ℝ} (ha : |a| ≤ 1) (hx : 1 ≤ x) :
    |rem a x| ≤ 4*exp (-x) := by
  apply err ha (exp_pos _).le
  rw [Real.exp_neg, inv_eq_one_div, div_le_div_iff₀ (exp_pos x) (by norm_num : (0:ℝ) < 2)]
  linarith [Real.add_one_le_exp x]

/- x is proportional to inverse Euclidean momentum. The power is arbitrary. -/
theorem flat {a : ℝ} (ha : |a| ≤ 1) (n : ℕ) :
    Tendsto (fun x : ℝ => x^n * rem a x) atTop (𝓝 0) := by
  have h : Tendsto (fun x : ℝ => x^n * exp (-x)*4) atTop (𝓝 0) := by
    simpa using (tendsto_pow_mul_exp_neg_atTop_nhds_zero n).mul_const (4:ℝ)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' (by simpa using h.neg) h
  · filter_upwards [eventually_ge_atTop (1:ℝ)] with x hx
    have hp := pow_nonneg (show 0 ≤ x by linarith) n
    have low := mul_le_mul_of_nonneg_left (abs_le.mp (bound ha hx)).1 hp
    linarith
  · filter_upwards [eventually_ge_atTop (1:ℝ)] with x hx
    have hp := pow_nonneg (show 0 ≤ x by linarith) n
    have high := mul_le_mul_of_nonneg_left (abs_le.mp (bound ha hx)).2 hp
    linarith
end

#print axioms sandwich
#print axioms upper
#print axioms err
#print axioms bound
#print axioms flat
end SpectralFlat
