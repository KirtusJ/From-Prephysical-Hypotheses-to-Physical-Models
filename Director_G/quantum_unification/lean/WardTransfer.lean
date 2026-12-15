import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace WardTransfer

/- Free pair creation and scattering. Squared mass s, spatial dot
products d, and three-dimensional or higher Euclidean lengths. -/

noncomputable def traceWeight (s : ℝ) := s/2

theorem square_to_trace (p N s : ℝ) (hp : 0 < p) :
    N * (traceWeight s)^2 * (1/(8*p^2)) = N*s^2/(32*p^2) := by
  unfold traceWeight
  field_simp
  ring_nf
  exact Or.inl trivial

theorem channel_normalization (p N s : ℝ) (hp : 0 < p) :
    3*10*(N/(960*p^2))*s^2 = N*s^2/(32*p^2) := by
  field_simp
  ring

theorem packet_sign (h b : ℝ) (hs : h < 0) (ht : 0 < b) :
    traceWeight h * traceWeight b < 0 :=
  mul_neg_of_neg_of_pos (div_neg_of_neg_of_pos hs (by norm_num))
    (div_pos ht (by norm_num))

theorem concrete_packets :
    (0:ℤ)^2-2^2 = -4 ∧ (2:ℤ)^2-1^2-1^2 = 2 ∧
    ((0:ℤ)^2-2^2)^2*((2:ℤ)^2-1^2-1^2)^2 = 64 := by norm_num

theorem energy_identity (p k x y z m : ℝ)
    (hp : p^2 = x + m^2) (hk : k^2 = y + m^2) :
    2*(p*k+z-m^2)= x+y+2*z-(p-k)^2 := by linarith

theorem strict_pair (p k x y z m : ℝ)
    (hp : p^2 = x + m^2) (hk : k^2 = y + m^2)
    (hg : (p-k)^2 < x+y+2*z) : 0 < p*k+z-m^2 := by
  linarith [energy_identity p k x y z m hp hk]

theorem radial_pair (p k x y z m : ℝ)
    (hp : p^2 = x + m^2) (hk : k^2 = y + m^2) :
    p^2*k^2-(m^2-z)^2 = (x*y-z^2) + m^2*(x+y+2*z) := by
  rw [hp, hk]
  ring

theorem scaling (R y : ℝ) (hr : 0 < R) :
    R^2*(y/R)=R*y := by field_simp; ring

#print axioms square_to_trace
#print axioms channel_normalization
#print axioms packet_sign
#print axioms concrete_packets
#print axioms energy_identity
#print axioms strict_pair
#print axioms radial_pair
#print axioms scaling
end WardTransfer
