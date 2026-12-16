import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace DeformMoments

/- Coefficients of the hidden cone after projecting the two moment
   vectors along their common polarization displacement. -/
theorem inverse (a b c w h r : ℝ) (p : w=a-b) (q : h=b+c) (s : r=a-2*c) :
    3*a=2*w+2*h+r ∧ 3*b= -w+2*h+r ∧ 3*c=w+h-r := by
  subst w h r
  constructor
  · ring
  constructor <;> ring

theorem jump_pair (a b c j k e : ℝ) (eb : 0<e) (bb : 0≤b) (cc : 0≤c)
    (w : a-b-k=0) (h : b+c-j-k= -48*e) (r : a-2*c-j+k=0) :
    32*e≤j ∧ 16*e≤k ∧ 0<j ∧ 0<k := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem generic_cone (h r : ℝ) :
    (0≤h ∧ 0≤2*h+r) ↔ ∃ a c : ℝ, 0≤a ∧ 0≤c ∧ h=c ∧ r=a-2*c := by
  constructor
  · intro e
    exact ⟨2*h+r,h,e.2,e.1,rfl,by ring⟩
  · rintro ⟨a,c,ha,hc,e,f⟩
    exact ⟨by linarith,by linarith⟩

theorem tree_weights (a b c e : ℝ) :
    (32*e+a-b-c=0 ∧ -32*e+b=0 ∧ 16*e-a=0 ∧ -16*e+c=0) ↔
    (a=16*e ∧ b=32*e ∧ c=16*e) := by
  constructor
  · rintro ⟨_,p,q,r⟩
    exact ⟨by linarith,by linarith,by linarith⟩
  · rintro ⟨rfl,rfl,rfl⟩
    refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem divisor_bound (a e : ℝ) (h : 24*e<a^2) (p : 0<e) :
    0<16*e ∧ 0<8*e ∧ 24*e-a^2<0 := by
  exact ⟨by linarith,by linarith,by linarith⟩

#print axioms inverse
#print axioms jump_pair
#print axioms generic_cone
#print axioms tree_weights
#print axioms divisor_bound
end DeformMoments
