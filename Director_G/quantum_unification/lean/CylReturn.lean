import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic.Abel

namespace CylReturn

/- Exact endpoint identities. Scalar multiples of the two local
   operations are written as I ± J, with J skew-adjoint. -/
variable {R : Type*} [Ring R] [StarRing R]

theorem left (J r2 : R) (hs : star J = -J) (hq : J*J = -r2) :
    star (1+J)*(1+J)=1+r2 := by
  rw [star_add, star_one,hs,← sub_eq_add_neg]
  rw [sub_mul,one_mul,mul_add,mul_one,hq]
  abel

theorem right (J r2 : R) (hs : star J = -J) (hq : J*J = -r2) :
    (1+J)*star (1+J)=1+r2 := by
  rw [star_add,star_one,hs,← sub_eq_add_neg]
  rw [mul_sub,mul_one,add_mul,one_mul,hq]
  abel

theorem negative (J r2 : R) (hs : star J = -J) (hq : J*J = -r2) :
    star (1-J)*(1-J)=1+r2 ∧ (1-J)*star (1-J)=1+r2 := by
  rw [sub_eq_add_neg]
  have e : star (-J) = - -J := by rw [star_neg,hs]
  have d : (-J)*(-J) = -r2 := by rw [neg_mul_neg,hq]
  exact ⟨left _ _ e d,right _ _ e d⟩

variable {V : Type*} [AddCommGroup V]

theorem spectral (U : V →+ V) (x j : V)
    (h : U j-j = -(U x+x)) : U (-(x+j)) = x-j := by
  rw [map_neg,map_add]
  have f := eq_add_of_sub_eq h
  rw [f]
  abel

theorem restored (U B C T : V →+ V) (x : V)
    (h : U (B x)-B x = x) (g : C x - B x = x) (inv : ∀ y, T (C y) = y) :
    T (U (B x)) = x := by
  rw [show U (B x)=C x by rw [eq_add_of_sub_eq h,← eq_add_of_sub_eq g],inv]

theorem detuned (U B C T : V →+ V) (x : V)
    (inv : ∀ y, T (C y) = y) :
    T (U (B x))-x=T (U (B x)-C x) := by rw [map_sub,inv]

theorem loss (D : AddSubgroup V) (U B C T : V →+ V) (x : V)
    (hx : x ∈ D) (inv : ∀ y, T (C y) = y)
    (sep : ∀ y ∈ D, T y ∈ D → y=0)
    (h : U (B x)-C x ∈ D) (hne : U (B x) ≠ C x) : T (U (B x)) ∉ D := by
  intro h0
  have h1 := D.sub_mem h0 hx
  rw [detuned U B C T x inv] at h1
  exact hne (sub_eq_zero.mp (sep _ h h1))

#print axioms left
#print axioms right
#print axioms negative
#print axioms spectral
#print axioms restored
#print axioms detuned
#print axioms loss
end CylReturn
