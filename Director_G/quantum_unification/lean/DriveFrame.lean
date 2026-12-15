import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Group.Hom.Basic

namespace DriveFrame

/- Block substitution and the three-component moving frame.
The maps may be noncommuting endomorphisms. -/
variable {V : Type*} [AddCommGroup V]

def lower (A B : V →+ V) (p q h : V) :=
  (p, A p + q, B q + h)

def undo (A B : V →+ V) (p q h : V) :=
  (p, q - A p, h - B (q - A p))

theorem fromLower (A B : V →+ V) (p q h : V) :
    undo A B p (A p + q) (B q + h) = (p,q,h) := by
  simp [undo]

theorem toLower (A B : V →+ V) (p q h : V) :
    lower A B p (q-A p) (h-B (q-A p)) = (p,q,h) := by
  simp [lower]

def test (A B F R : V →+ V) (p q : V) :=
  lower A B (F p) (R (q - A p)) 0

theorem rightColumn (A B F R : V →+ V) (p : V) :
    test A B F R p (A p) = (F p,A (F p),0) := by
  simp [test,lower]

theorem leftRow (A B F R : V →+ V) (p q : V) :
    let v := test A B F R p q
    v.2.2 - B (v.2.1-A v.1) = 0 := by
  simp [test,lower]

theorem generator (A B F R : V →+ V) (p q : V)
    (h : A (F p) = F (A p)) :
    test A B F R p q =
      (F p, R q + (F-R) (A p), B (R (q-A p))) := by
  simp only [test, lower, h, map_sub, AddMonoidHom.sub_apply, add_zero]
  simp [sub_eq_add_neg,add_comm,add_left_comm,add_assoc]

theorem transport (A B A' B' U : V →+ V)
    (hA : ∀ x, U (A x) = A' (U x)) (hB : ∀ x, U (B x) = B' (U x))
    (p q h : V) :
    U (h-B (q-A p)) = U h-B' (U q-A' (U p)) := by
  rw [map_sub,hB,map_sub,hA]

theorem reduced (z k : ℝ) (h₁ : 1+k-z ≠ 0) (h₂ : z-k ≠ 0) :
    (z*k/((1+k-z)*(z-k)) - k/(1+k-z)) =
     k^2/((1+k-z)*(z-k)) := by
  field_simp
  ring

theorem check :
    ∀ k : ℝ, k = 2 ∨ k = -2 →
      k^2 * (-2)/((1+k-(1/2))*((1/2)-k)) = 32/15 := by
  intro k h
  rcases h with rfl | rfl <;> norm_num

#print axioms fromLower
#print axioms toLower
#print axioms rightColumn
#print axioms leftRow
#print axioms generator
#print axioms transport
#print axioms reduced
#print axioms check
end DriveFrame
