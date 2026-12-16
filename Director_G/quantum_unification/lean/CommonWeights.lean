import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace CommonWeights

/- The source degrees and two oriented trees. v and h are
   normalized coefficients of the one-loop displacement. -/
theorem visible (t : ℝ) :
    -3*(-15-4*t)-(-12+12*t)+2*(-28+8*t)=1+16*t ∧
    (-15-4*t)+(-12+12*t)= -27+8*t ∧
    (-15-4*t)-(-12+12*t)-(-28+8*t)=25-24*t ∧
    (-15-4*t)+(-12+12*t)-(-28+8*t)=1 := by
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem hidden (t : ℝ) :
    -2*(-12-12*t)+(-28-8*t)= -4+16*t ∧
    (-28-8*t)= -28-8*t ∧
    2*(-12-12*t)-2*(-28-8*t)=32-8*t := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem balance (t a b c d u v w : ℝ) (r : a+b+c+d=0) (s : u+v+w=0) :
    (-27+8*t+b)+(1+16*t+a)+(26-24*t+c+d)=0 ∧
    (25-24*t+c)+(1+d)-(26-24*t+c+d)=0 ∧
    (-4+16*t+u)+(32-8*t+w)-(28+8*t-v)=0 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem slack (t a c d v w : ℝ) (p : 0≤t) (q : t≤1)
    (ra : -1/4≤a) (rc : -1/4≤c) (rd : -1/4≤d) (rv : v≤1/4) (rw : -1/4≤w) :
    3/4≤1+16*t+a ∧ 3/2≤26-24*t+c+d ∧ 3/4≤1+d ∧
    95/4≤32-8*t+w ∧ 111/4≤28+8*t-v := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem guard (a d : ℝ) (hd : 0<d) (e : 36*d≤a^2) : 32*d<3*a^2 := by linarith

theorem fibre_wall (s d a b : ℝ) (h : s*(a+b)=4*d) :
    -32*d+8*s*(a+b)=0 := by linear_combination 8*h

#print axioms visible
#print axioms hidden
#print axioms balance
#print axioms slack
#print axioms guard
#print axioms fibre_wall
end CommonWeights
