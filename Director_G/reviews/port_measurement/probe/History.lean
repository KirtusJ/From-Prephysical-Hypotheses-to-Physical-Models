import Mathlib
/- A,B,C are reported pair agreement probabilities. The comparison class is
   a single context-independent joint distribution of three binary variables. -/
namespace SignHistory
open Finset

def same (x y : Bool) : ℝ := if x = y then 1 else 0

theorem atLeastOne (x y z : Bool) : 1 ≤ same x y + same y z + same x z := by
  cases x <;> cases y <;> cases z <;> norm_num [same]

theorem passive {ι : Type*} [Fintype ι] (p : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (norm : ∑ i, p i = 1) (x y z : ι → Bool) :
    1 ≤ (∑ i, p i * same (x i) (y i)) + (∑ i, p i * same (y i) (z i)) +
      (∑ i, p i * same (x i) (z i)) := by
  rw [← sum_add_distrib, ← sum_add_distrib, ← norm]
  apply sum_le_sum
  intro i _
  simpa [mul_add] using mul_le_mul_of_nonneg_left (atLeastOne (x i) (y i) (z i)) (hp i)

-- Total variation dominates disagreement on the event "equal signs".
theorem radius (a b c a' b' c' r : ℝ) (h : 1 ≤ a'+b'+c')
    (ha : |a'-a| ≤ r) (hb : |b'-b| ≤ r) (hc : |c'-c| ≤ r) :
    (1-a-b-c)/3 ≤ r := by
  linarith [(abs_le.mp ha).2, (abs_le.mp hb).2, (abs_le.mp hc).2]

-- For each of three possible lone equal pairs, distribute its mass over
-- a triple and its global sign reversal. Every one-time law is then fair.
theorem attain (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hs : a+b+c ≤ 1) :
    let r := (1-a-b-c)/3
    0 ≤ r ∧ 0 ≤ a+r ∧ 0 ≤ b+r ∧ 0 ≤ c+r ∧ (a+r)+(b+r)+(c+r)=1 := by
  dsimp
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem fairTV (p r : ℝ) (hr : 0 ≤ r) :
    (2*|(p+r)/2-p/2| + 2*|(1-(p+r))/2-(1-p)/2|)/2 = r := by
  rw [show (p+r)/2-p/2=r/2 by ring,
      show (1-(p+r))/2-(1-p)/2= -(r/2) by ring, abs_neg,
      abs_of_nonneg (by positivity : 0 ≤ r/2)]
  ring

-- The middle read must change the endpoint law by at least the deficit
-- if it preserves the two adjacent pair marginals.
theorem inserted (a b c a' b' c' : ℝ) (h : 1 ≤ a'+b'+c') :
    1-a-b-c ≤ |a'-a|+|b'-b|+|c'-c| := by
  linarith [le_abs_self (a'-a),le_abs_self (b'-b),le_abs_self (c'-c)]

-- Model-level margin for an odd detector. Adjacent-pair expectation
-- is c*A + s*B. A measures zero-delay agreement in correlation units.
-- The distant-pair free gap differs from twice the adjacent gap by d.
theorem margin (A B c s C₁ C₂ err : ℝ)
    (ha : 999/1000 ≤ A) (hab : A^2+B^2 ≤ 1) (hc : -267/1000 ≤ c)
    (hc' : c ≤ -266/1000) (hs : s^2 ≤ 1)
    (adj : C₁ = c*A+s*B) (far : C₂ = 2*c*C₁-A+err) (he : err ≤ 35/1000) :
    1 + 2*C₁ + C₂ ≤ -(28/100 : ℝ) := by
  have hb : B^2 ≤ (45/1000:ℝ)^2 := by nlinarith
  have hh : s*B ≤ 45/1000 := by
    have hsq : (s*B)^2 ≤ (45/1000:ℝ)^2 := by
      rw [mul_pow]
      nlinarith [mul_le_mul_of_nonneg_right hs (sq_nonneg B)]
    nlinarith
  have hadj : C₁ ≤ -(22/100:ℝ) := by
    nlinarith [mul_le_mul_of_nonneg_right hc' (by linarith : 0 ≤ A)]
  nlinarith [mul_le_mul_of_nonneg_left hadj (by linarith : 0 ≤ 1+c),
    mul_le_mul_of_nonpos_right hc (by linarith : -(22/100:ℝ) ≤ 0)]

#print axioms atLeastOne
#print axioms passive
#print axioms radius
#print axioms attain
#print axioms fairTV
#print axioms inserted
#print axioms margin
end SignHistory
