import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

namespace SolderCCR

/- Two components after independent orthogonal choices of frames.
   z is the nonzero central commutator in the first singular direction.
   No representation theory or field equation is assumed by the lemmas. -/
variable {A : Type*} [Ring A]
def br (a b : A) := a*b-b*a
def sq (a b : A) := a*a+b*b

theorem product (a b c : A) : br (a*b) c = a * br b c + br a c * b := by
  unfold br
  noncomm_ring

theorem squares (a b c z : A) (ha : br a c = z) (hb : br b c = 0)
    (hz : a*z=z*a) : br (sq a b) c = z*a+z*a := by
  have h : br (sq a b) c = br (a*a) c + br (b*b) c := by
    unfold br sq
    noncomm_ring
  rw [h, product, product b, ha, hb, hz]
  simp

theorem nested (X U Y V z : A) (h : br X Y = z)
    (hx : br X U = 0) (hy : br X V = 0) (hu : br U Y = 0)
    (hz : ∀ a, br z a = 0) :
    br (br (br (sq X U) (sq Y V)) X) Y = -(4*z*z*z) := by
  have zz (a : A) : a*z=z*a := (sub_eq_zero.mp (hz a)).symm
  have flip (a b : A) : br a b = -br b a := by unfold br; noncomm_ring
  have s : br (sq X U) X = 0 := by
    have e : br U X = 0 := by rw [flip, hx, neg_zero]
    have f : br X X = 0 := by unfold br; simp
    rw [squares X U X 0 f e (by simp)]
    simp
  have t : br (sq Y V) X = -(z*Y+z*Y) := by
    rw [squares Y V X (-z) (by rw [flip,h]) (by rw [flip,hy,neg_zero])
      (by rw [mul_neg,neg_mul,zz])]
    simp
  have jac (a b c : A) : br (br a b) c = br a (br b c) - br b (br a c) := by
    unfold br
    noncomm_ring
  have f (a b c : A) : br a (-(b*c+b*c)) =
      -(br a b*c+b*br a c+(br a b*c+b*br a c)) := by
    unfold br
    noncomm_ring
  have e (a : A) : br a 0 = 0 := by simp [br]
  rw [jac (sq X U) (sq Y V) X, s, e, sub_zero, t, f, flip _ z, hz, squares X U Y z h hu (zz X)]
  have aux (a b : A) : br (-(a*b+a*b)) Y = -(br (a*b) Y + br (a*b) Y) := by
    unfold br
    noncomm_ring
  simp only [neg_zero, zero_mul,zero_add]
  rw [aux, product, hz, zero_mul, add_zero]
  have q : br (z*X+z*X) Y = br (z*X) Y + br (z*X) Y := by
    unfold br
    noncomm_ring
  rw [q, product z X, hz, h]
  noncomm_ring

theorem obstruction (F G X Y z : A)
    (h : br (br (br F G) X) Y = -(4*z*z*z)) (nz : 4*z*z*z ≠ 0) :
    br F G ≠ 0 := by
  intro bad
  rw [bad] at h
  simp [br] at h
  exact nz h

#print axioms product
#print axioms squares
#print axioms nested
#print axioms obstruction
end SolderCCR
