import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Abel
import Mathlib.Tactic.NormNum

namespace SecondaryCup

/- Tests used in Sharp.md.  d on a product of two odd factors has the
   sign supplied here.  These identities require no commutativity.
   The Dolbeault comparison and existence of the analytic lifts are
   inputs, not formalized consequences. -/
open Module

section Cochains
variable {R : Type} [Ring R]

def triple (b a₁ b₁ u : R) : R := b₁ * u + b * a₁

theorem closed (d : R →+ R) (b a u v w : R)
    (db : d b = 0) (du : d u = 0)
    (dv : d v = -(a*u)) (dw : d w = -(b*a))
    (l : d (w*u) = d w*u - w*d u) (r : d (b*v) = d b*v - b*d v) :
    d (triple b v w u) = 0 := by
  rw [triple,map_add,l,r,db,du,dv,dw]
  noncomm_ring

/-- Replacing a by a+dP in the middle leaves a representative unchanged. -/
theorem change_middle (b u v w P : R) :
    triple b (v-P*u) (w+b*P) u = triple b v w u := by
  unfold triple
  noncomm_ring

theorem change_left (d : R →+ R) (b a u v w Q : R)
    (dv : d v = -(a*u)) (l : d (Q*v) = d Q*v + Q*d v) :
    triple (b+d Q) v (w-Q*a) u - triple b v w u = d (Q*v) := by
  rw [l,dv]
  unfold triple
  noncomm_ring

theorem change_right (d : R →+ R) (b a u v w P : R)
    (dw : d w = -(b*a)) (l : d (w*P) = d w*P - w*d P) :
    triple b (v+a*P) w (u+d P) - triple b v w u = -d (w*P) := by
  rw [l,dw]
  unfold triple
  noncomm_ring

theorem indeterminacy (b u v w g h : R) :
    triple b (v+g) (w+h) u - triple b v w u = h*u + b*g := by
  unfold triple
  noncomm_ring

end Cochains

/-- Given the trace conditions, reversal of z and shifting the constant
    chart produce one term supported on k=r, the ordinary row. -/
theorem charts (n r s k : ℤ) (h : s+k = n+r+1) :
    - ((if 3-s ≤ 2-r then (1:ℤ) else 0) - (if 3-s > 1-n then 1 else 0)) =
      ((if s ≤ r then 1 else 0) - (if s > n then 1 else 0)) +
      (if k=r then 1 else 0) := by
  split_ifs <;> omega

section Rows
variable {R : Type} [CommRing R]

def minor (x y z a b c d e f : R) : R :=
  x*(b*f-c*e)-y*(a*f-c*d)+z*(a*e-b*d)

theorem ambiguity (x y z a b c d e f v w : R) :
    minor x y z (a+v*x) (b+v*y) (c+v*z) (d+w*x) (e+w*y) (f+w*z) =
      minor x y z a b c d e f := by
  unfold minor
  ring

theorem rescaling (x y z a b c d e f t : R) :
    minor x y z (t*a) (t*b) (t*c) (t*d) (t*e) (t*f) = t^2*minor x y z a b c d e f := by
  unfold minor
  ring

end Rows

theorem representative :
    minor (2:ℚ) 0 0 (33/350) (22182/875) (-6) (-2483/175) 2 (-8) =
      -333912/875 := by
  norm_num [minor]

section Bridge
variable {K A B : Type} [Field K] [AddCommGroup A] [Module K A] [AddCommGroup B] [Module K B]

/-- Correct a trial preimage using a right inverse. -/
theorem correction (L : A →ₗ[K] B) (R : B →ₗ[K] A)
    (right : ∀ y, L (R y) = y) (x : A) (y : B) :
    L (x + R (y - L x)) = y ∧ (L x = y → x + R (y - L x) = x) := by
  constructor
  · rw [map_add,right]
    abel
  · intro h
    rw [h,sub_self,map_zero,add_zero]

/-- Apply this to the connecting map with its codomain of dimension three. -/
theorem residual [FiniteDimensional K A] [FiniteDimensional K B]
    (L : A →ₗ[K] B) (onto : Function.Surjective L)
    (h : finrank K A = 4) (k : finrank K B = 3) :
    finrank K (LinearMap.ker L) = 1 := by
  have e := L.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr onto,finrank_top] at e
  omega

end Bridge

/-- A proper nonempty set of full constituents at degree zero cannot
    include the positive top piece when both adjacent pairs are nonsplit. -/
theorem constituents (e m n : ℕ) (s : ℝ) (pos : 0 < s) (ne : 0 < e+m+n)
    (proper : e+m+n < 3) (first : m ≤ e) (last : n ≤ m) :
    -(e:ℝ)*s - (m:ℝ)*s + 2*(n:ℝ)*s < 0 := by
  have hn : n = 0 := by omega
  have hem : (0:ℝ) < (e:ℝ)+m := by
    exact_mod_cast (show 0 < e+m by omega)
  rw [hn,Nat.cast_zero]
  nlinarith [mul_pos hem pos]

/-- The fixed negative gap at the wall dominates the uniform endpoint
    bound for small enough positive interpolation parameter. -/
theorem interpolation (u deg value bound : ℝ) (lo : 0 ≤ u) (hi : u < 1)
    (eps : u*(bound+1) < 1) (neg : deg ≤ -1) (cap : value ≤ bound) :
    (1-u)*deg + u*value < 0 := by
  nlinarith [mul_le_mul_of_nonneg_left neg (sub_nonneg.mpr hi.le),
    mul_le_mul_of_nonneg_left cap lo]

#print axioms closed
#print axioms change_middle
#print axioms change_left
#print axioms change_right
#print axioms indeterminacy
#print axioms charts
#print axioms ambiguity
#print axioms rescaling
#print axioms representative
#print axioms correction
#print axioms residual
#print axioms constituents
#print axioms interpolation

end SecondaryCup
