import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr

namespace PulseBound

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem mid_identity (N : E →ₗ[ℝ] E) {p m u : E}
    (hp : p = u + N p) (hm : m = u - N m) :
    (1/2 : ℝ) • (p + m) - u = N (N ((1/2 : ℝ) • (p + m))) := by
  have hp' : N p = p - u := by rw [show p - u = N p from sub_eq_iff_eq_add'.mpr hp]
  have hm' : N m = u - m := by
    have h : m + N m = u := eq_sub_iff_add_eq.mp hm
    exact eq_sub_iff_add_eq.mpr ((add_comm _ _).trans h)
  rw [map_smul, map_add, hp', hm']
  rw [map_smul, map_add, map_sub, map_sub, hp', hm']
  module

theorem central (N : E →ₗ[ℝ] E) {p m u : E}
    (hp : p = u + N p) (hm : m = u - N m)
    {b : ℝ} (pos : 0 ≤ b) (small : b < 1) (hN : ∀ x, ‖N x‖ ≤ b * ‖x‖)
    (unit : ‖u‖ ≤ 1) :
    ‖(1/2 : ℝ) • (p + m) - u‖ ≤ b^2 / (1-b^2) := by
  let v := (1/2 : ℝ) • (p + m)
  have a : ‖v - u‖ ≤ b^2 * ‖v‖ := by
    rw [show v - u = N (N v) from mid_identity N hp hm, pow_two, mul_assoc]
    exact (hN _).trans (mul_le_mul_of_nonneg_left (hN _) pos)
  have c : ‖v‖ ≤ ‖v - u‖ + 1 := by
    calc
      _ = ‖v - u + u‖ := by rw [sub_add_cancel]
      _ ≤ _ := (norm_add_le _ _).trans (by gcongr)
  rw [le_div_iff₀ (show 0 < 1-b^2 by nlinarith)]
  change ‖v - u‖ * _ ≤ _
  nlinarith [mul_le_mul_of_nonneg_left c (sq_nonneg b)]

theorem paired_probe (N : E →ₗ[ℝ] E) (f : E →ₗ[ℝ] ℝ) {p m u : E}
    (hp : p = u + N p) (hm : m = u - N m)
    (hN : ∀ x, ‖N x‖ ≤ 1575/1000000 * ‖x‖)
    (hf : ∀ x, |f x| ≤ 608 * ‖x‖)
    (unit : ‖u‖ ≤ 1) (cal : f u = 5/4)
    {Jp Jm : ℝ} (jp : Jp = f p / 1000000) (jm : Jm = -(f m) / 1000000) :
    |500000*(Jp-Jm) - 5/4| < 151/100000 ∧ 2496/10^9 < Jp-Jm := by
  have h := (hf _).trans (mul_le_mul_of_nonneg_left
    (central N hp hm (by norm_num) (by norm_num) hN unit) (by norm_num : (0:ℝ) ≤ 608))
  rw [map_sub, map_smul, map_add, smul_eq_mul, cal] at h
  rw [jp,jm]
  constructor
  · rw [abs_lt]
    constructor <;> linarith [le_abs_self ((1/2:ℝ)*(f p+f m)-5/4),
      neg_le_abs ((1/2:ℝ)*(f p+f m)-5/4)]
  · linarith [neg_le_abs ((1/2:ℝ)*(f p+f m)-5/4)]

theorem displacement (N : E →ₗ[ℝ] E) {p u : E}
    (hp : p = u + N p) {b d : ℝ} (small : b < 1)
    (hN : ∀ x, ‖N x‖ ≤ b * ‖x‖) (first : ‖N u‖ ≤ d) :
    ‖p - u‖ ≤ d / (1-b) := by
  have e : p - u = N (p-u) + N u := by
    rw [map_sub, sub_add_cancel]
    exact sub_eq_iff_eq_add'.mpr hp
  have z : ‖p - u‖ ≤ b * ‖p-u‖ + d := by
    calc
      _ = ‖N (p-u) + N u‖ := congrArg norm e
      _ ≤ _ := (norm_add_le _ _).trans (add_le_add (hN _) first)
  rw [le_div_iff₀ (by linarith : 0 < 1-b)]
  linarith

theorem channel (N : E →ₗ[ℝ] E) (f : E →ₗ[ℝ] ℝ) {p u : E}
    (hp : p = u + N p)
    (hN : ∀ x, ‖N x‖ ≤ 1575/1000000 * ‖x‖)
    (hf : ∀ x, |f x| ≤ 608 * ‖x‖)
    (first : ‖N u‖ ≤ 38/1000000) (cal : f u = 5/4) :
    12268/10000 < f p ∧ f p < 12732/10000 := by
  have h := (hf _).trans (mul_le_mul_of_nonneg_left
    (displacement N hp (by norm_num) hN first) (by norm_num : (0:ℝ) ≤ 608))
  rw [map_sub, cal] at h
  constructor <;> linarith [le_abs_self (f p - 5/4), neg_le_abs (f p - 5/4)]

theorem tighter_pair (N : E →ₗ[ℝ] E) (f : E →ₗ[ℝ] ℝ) {p m u : E}
    (hp : p = u + N p) (hm : m = u - N m)
    (hN : ∀ x, ‖N x‖ ≤ 1575/1000000 * ‖x‖)
    (hf : ∀ x, |f x| ≤ 608 * ‖x‖)
    (first : ‖N u‖ ≤ 38/1000000) (cal : f u = 5/4) :
    |(f p + f m)/2 - 5/4| < 365/10000000 := by
  let v := (1/2 : ℝ) • (p + m)
  have hv : v = u + (N.comp N) v := sub_eq_iff_eq_add'.mp (mid_identity N hp hm)
  have hNN : ∀ x, ‖(N.comp N) x‖ ≤ (1575/1000000)^2 * ‖x‖ := by
    intro x
    rw [LinearMap.comp_apply,pow_two,mul_assoc]
    exact (hN _).trans (mul_le_mul_of_nonneg_left (hN _) (by norm_num))
  have h := (hf _).trans (mul_le_mul_of_nonneg_left
    (displacement (N.comp N) hv (by norm_num) hNN
      ((hN _).trans (mul_le_mul_of_nonneg_left first (by norm_num)))) (by norm_num : (0:ℝ) ≤ 608))
  unfold v at h
  rw [map_sub, map_smul, map_add, smul_eq_mul, cal] at h
  rw [div_eq_inv_mul, ← one_div]
  exact lt_of_le_of_lt h (by norm_num)

#print axioms displacement
#print axioms channel
#print axioms tighter_pair
#print axioms mid_identity
#print axioms central
#print axioms paired_probe
end PulseBound
