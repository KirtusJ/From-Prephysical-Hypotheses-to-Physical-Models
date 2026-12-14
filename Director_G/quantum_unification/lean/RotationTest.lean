import GaussMove
import Mathlib.Tactic.LinearCombination

/- Scalar estimates used by the projective rotation test. The inputs
   Taylor1 and Taylor4 are the two conclusions of the integral remainder
   estimate. This file does not assume differentiability of a protocol. -/
namespace RotationTest

theorem loss_scale {y x v h : ℝ}
    (Taylor1 : y+v-h ≤ x) (Taylor4 : 0 ≤ y+4*v+16*h)
    (lost : x < y/2) : y < 20*h := by linarith

theorem rotation_moment {d u v : ℝ} (dim : 1 < d)
    (mean : d*u = 1) (square : d*(d+1)*v = 2) :
    (u-v)/(d-1) = 1/(d*(d+1)) := by
  have pos : 0 < d-1 := by linarith
  have dp : 0 < d := by linarith
  rw [div_eq_div_iff pos.ne' (by positivity)]
  linear_combination (d+1)*mean - square

theorem rounding_error {b bh t δ : ℝ} (hδ : 0 ≤ δ)
    (h : 0 ≤ b) (low : b ≤ bh+2*δ) (cap : 2*b ≤ t) :
    b^2-2*δ*t ≤ bh^2 := by
  nlinarith [mul_le_mul_of_nonneg_left low h, sq_nonneg (b-bh)]

theorem coefficient_limit {m j : ℕ} (hj : 1 ≤ j) (hj' : j < m) :
    2*j*(m-j) = (j-1)*(m-(j-1))+(j+1)*(m-(j+1))+2 := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le hj
  obtain ⟨n,hn⟩ := Nat.exists_eq_add_of_le (Nat.succ_le_of_lt hj')
  have h1 : j-1=k := by omega
  have h2 : m-(j-1)=n+2 := by omega
  have h3 : m-(j+1)=n := by omega
  have h4 : m-j=n+1 := by omega
  rw [h2,h3,h4,h1,hk]
  ring

theorem cap_remainder {A B C W T : ℝ} (c : 1 ≤ C) (t : 1 ≤ T)
    (b : 0 ≤ B) (smooth : A ≤ B+C*W) (trivial : A ≤ (T-1)/2) :
    A ≤ B + C * min W T := by
  rcases le_total W T with h|h
  · rwa [min_eq_left h]
  · rw [min_eq_right h]
    nlinarith

theorem net_witness {τ ε δ C R P I L : ℝ}
    (h : 1 ≤ τ) (zero : P ≤ ε+4*δ^2)
    (high : I ≤ (τ^2-1)*P+C*R)
    (low : L-2*δ*(τ-1)-(τ^2-1)*ε/2 ≤ I) :
    L - 3/2*(τ^2-1)*ε - 4*δ^2*(τ^2-1) - 2*δ*(τ-1) ≤ C*R := by
  have pos : 0 ≤ τ^2-1 := by nlinarith
  linarith [mul_le_mul_of_nonneg_left zero pos]

#print axioms loss_scale
#print axioms rotation_moment
#print axioms rounding_error
#print axioms coefficient_limit
#print axioms cap_remainder
#print axioms net_witness
end RotationTest
