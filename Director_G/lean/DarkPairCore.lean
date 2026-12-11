import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar identities for a Hermitian pair block. The reference triple event
is {001, 110}. The two candidate copies are probed on the antisymmetric
combination of two real vectors. Event availability is an external premise. -/
namespace DarkPairCore

def tripleEvent (s t x y : ℝ) : ℝ :=
  s^2*t + s*t^2 + 2*x*(x^2+y^2)

theorem calibrate (s t x y : ℝ) (weight : 0 < s+t)
    (dark : s+t+2*x = 0) (triple : 0 ≤ tripleEvent s t x y) :
    s = t ∧ x = -s ∧ y = 0 := by
  have hx : x = -(s+t)/2 := by linarith
  have hfactor : tripleEvent s t x y = (s+t)*(s*t-(x^2+y^2)) := by
    unfold tripleEvent
    rw [hx]
    ring
  rw [hfactor] at triple
  have det : 0 ≤ s*t-(x^2+y^2) := by
    by_contra! hn
    exact (not_lt_of_ge triple) (mul_neg_of_pos_of_neg weight hn)
  rw [hx] at det
  have hd : (s-t)*(s-t) = 0 := by nlinarith [sq_nonneg (s-t), sq_nonneg y]
  have heq : s=t := by rcases mul_eq_zero.mp hd with h | h <;> linarith
  subst t
  have hy : y*y = 0 := by nlinarith [sq_nonneg y]
  refine ⟨rfl, by linarith, ?_⟩
  rcases mul_eq_zero.mp hy with h | h <;> exact h

/-- a,b are the two real quadratic forms and r+i y is their matrix element.
Expanding the four tensor terms in (u⊗v−v⊗u) gives twice this determinant. -/
theorem wedge_weight (a b r y : ℝ) :
    a*b - (r^2+y^2) - (r^2+y^2) + b*a = 2*(a*b-r^2-y^2) := by ring

/-- A negative quadratic form at u+i v forces a negative exterior-square
test whenever the real quadratic forms of u and v are nonnegative. -/
theorem complex_violation (a b r y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (violation : a+b-2*y < 0) : a*b-r^2-y^2 < 0 := by
  have hpos : 0 < a+b+2*y := by linarith
  have hp := mul_neg_of_neg_of_pos violation hpos
  nlinarith [sq_nonneg (a-b), sq_nonneg r]

/-- For a real negative direction, pair with a vector whose form is positive.
The all-ones vector has form one in a normalized history kernel. -/
theorem real_violation (a b r y : ℝ) (ha : a < 0) (hb : 0 < b) :
    a*b-r^2-y^2 < 0 := by
  nlinarith [mul_neg_of_neg_of_pos ha hb, sq_nonneg r, sq_nonneg y]

/-- P and J give real and imaginary parts of the compression to any pair
of real test vectors. If every exterior-square test is nonnegative and there
is a normalized real direction, the quadratic form on every u+i v is
nonnegative. No dimension bound or choice of a basis enters this implication. -/
theorem normalized_plane_criterion {V : Type*} (P J : V → V → ℝ)
    (one : V) (norm : P one one = 1)
    (tests : ∀ u v, 0 ≤ P u u * P v v - (P u v)^2 - (J u v)^2) :
    ∀ u v, 0 ≤ P u u + P v v - 2 * J u v := by
  have pos : 0 < P one one := by linarith
  have real_nonneg : ∀ u, 0 ≤ P u u := by
    intro u
    by_contra! hn
    exact (not_lt_of_ge (tests u one))
      (real_violation _ _ _ _ hn pos)
  intro u v
  by_contra! hn
  exact (not_lt_of_ge (tests u v))
    (complex_violation _ _ _ _ (real_nonneg u) (real_nonneg v) hn)

end DarkPairCore
#print axioms DarkPairCore.normalized_plane_criterion
#print axioms DarkPairCore.calibrate
