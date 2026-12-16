import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace BundleCharge

/- Fourfold product charge identities in the common symmetric wall.
   Products and indices here are on the cover. -/
theorem line_index (a b c d : ℤ) (h : a+b+c+d=0) :
    2*(a*b*c+a*b*d+a*c*d+b*c*d) = -2*(a+b)*(a+c)*(b+c) := by
  rw [show d = -a-b-c by omega]
  ring

theorem component (a b c d : ℤ) (h : a+b+c+d=0) :
    -2*(b*c+b*d+c*d) = a^2+b^2+c^2+d^2-2*a^2 := by
  rw [show a = -b-c-d by omega]
  ring

theorem integrated (a b c d s : ℤ) (hs : s=a+b+c+d)
    (h1 : s-2*a=24) (h2 : s-2*b=24) (h3 : s-2*c=24) (h4 : s-2*d=24) :
    s=48 ∧ a=12 ∧ b=12 ∧ c=12 ∧ d=12 := by omega

theorem finite_charge (a r : ℤ) (hr : 0≤r) (h : a^2+r=12) :
    -3≤a ∧ a≤3 := by
  constructor
  · by_contra! e
    have : a≤ -4 := by omega
    nlinarith
  · by_contra! e
    have : 4≤a := by omega
    nlinarith

theorem equal_columns (a b : ℝ) (h1 : a=6 ∨ a= -6) (h2 : b=6 ∨ b= -6)
    (h : 6+a+b=0) : False := by
  rcases h1 with rfl|rfl <;> rcases h2 with rfl|rfl <;> norm_num at h

theorem row_intersection (w d e : ℝ) (he : e≠0)
    (v : w+e*d=0) (u : w-e*d=0) : d=0 := by
  have f : e*d=0 := by linarith
  exact (mul_eq_zero.mp f).resolve_left he

theorem normal_slot (a b t d : ℝ) (h : b≠a)
    (hs : a*t+(b-a)*d=0) (ht : t=0) : d=0 := by
  rw [ht,mul_zero, zero_add] at hs
  exact (mul_eq_zero.mp hs).resolve_left (sub_ne_zero.mpr h)

#print axioms line_index
#print axioms component
#print axioms integrated
#print axioms finite_charge
#print axioms equal_columns
#print axioms row_intersection
#print axioms normal_slot
end BundleCharge
