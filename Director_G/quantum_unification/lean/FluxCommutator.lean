import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

namespace FluxCommutator

/- Algebraic recovery before smearing. Central coefficients can include
a scalar imaginary unit. The distributional step is separate. -/
variable {R : Type*} [Ring R]
def bracket (x y : R) := x*y-y*x
def central (x : R) := ∀ y, y*x=x*y

theorem right (x y z : R) :
    bracket x (y*z) = bracket x y*z+y*bracket x z := by
  unfold bracket
  noncomm_ring

theorem left (x y z : R) :
    bracket (x*y) z = x*bracket y z+bracket x z*y := by
  unfold bracket
  noncomm_ring

theorem square {x y a : R} (h : bracket x y=a) (ha : central a) :
    bracket x (y*y) = 2*a*y := by
  rw [right, h, ha y]
  noncomm_ring

theorem two_squares {x y a : R} (h : bracket x y=a) (ha : central a) :
    bracket (x*x) (y*y) = 2*a*(x*y+y*x) := by
  rw [left, square h ha]
  have h1 : x*(2*a*y) = 2*(x*a)*y := by noncomm_ring
  rw [h1, ha x]
  noncomm_ring

theorem nested {x y z a b : R} (hx : bracket x y=a) (hy : bracket y z=b)
    (ha : central a) (hb : central b) (hz : x*z=z*x) :
    bracket (bracket (x*x) (y*y)) (z*z) = 8*a*b*(x*z) := by
  have c0 : bracket x (z*z)=0 := by
    have h : bracket x z=0 := sub_eq_zero.mpr hz
    rw [right,h,zero_mul,mul_zero,zero_add]
  have c1 : bracket (2*a) (z*z)=0 := by
    unfold bracket
    have h : z*z*(2*a) = 2*(z*z*a) := by noncomm_ring
    rw [h,ha (z*z)]
    noncomm_ring
  have c2 : bracket (x*y+y*x) (z*z)=bracket (x*y) (z*z)+bracket (y*x) (z*z) := by
    unfold bracket
    noncomm_ring
  have h1 : x*(2*b*z) = 2*(x*b)*z := by noncomm_ring
  have h2 : 2*b*z*x = 2*b*(z*x) := by noncomm_ring
  rw [two_squares hx ha,left,c1,c2,left x y,left y x,c0,square hy hb]
  rw [h1,hb x,h2,← hz]
  noncomm_ring

theorem recover {x g k b : R} (hg : bracket x g=0) (hk : bracket x k=0)
    (hb : bracket g k=b) (hc : central b) :
    bracket (x*g) (x*k)=b*(x*x) := by
  have gh : bracket g x=0 := sub_eq_zero.mpr (sub_eq_zero.mp hg).symm
  have xx : bracket x x=0 := sub_self _
  rw [left,right g,right x,gh,hb,xx,hk]
  simp only [zero_mul,mul_zero,zero_add,add_zero]
  rw [hc x,← mul_assoc,hc x,mul_assoc]

#print axioms right
#print axioms left
#print axioms square
#print axioms two_squares
#print axioms nested
#print axioms recover
end FluxCommutator
