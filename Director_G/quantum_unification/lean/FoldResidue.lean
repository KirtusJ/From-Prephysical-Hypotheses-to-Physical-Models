import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

namespace FoldResidue

/- Algebra behind the regular-singular reduction. R represents a
nilpotent residue, and C the commutator by R. -/
variable {A : Type*} [Ring A]
def C (R X : A) := R*X-X*R

theorem nilpotent (R X : A) (h : R*R=0) : C R (C R (C R X))=0 := by
  have hh : C R (C R X)=R*R*X-R*X*R-R*X*R+X*(R*R) := by
    unfold C
    noncomm_ring
  rw [hh,h,zero_mul,mul_zero]
  have y : C R (0-R*X*R-R*X*R+0) = -(R*R)*X*R-(R*R)*X*R+R*X*(R*R)+R*X*(R*R) := by
    unfold C
    noncomm_ring
  rw [y,h]
  simp

theorem parametrix (R X : A) (n : A) (hn : R*n=n*R) (h : R*R=0) :
    let Y := (n:A)^2*X+n*C R X+C R (C R X)
    n*Y-C R Y=(n:A)^3*X := by
  intro Y
  have hh := nilpotent R X h
  have hdist : C R Y = (n:A)^2*C R X+n*C R (C R X)+C R (C R (C R X)) := by
    have hc (a X : A) (ha : R*a=a*R) : C R (a*X)=a*C R X := by
      unfold C
      rw [←mul_assoc,ha,mul_assoc a R X,mul_assoc a X R, mul_sub]
    have sp (a b : A) : C R (a+b)=C R a+C R b := by
      unfold C
      noncomm_ring
    have h2 : R*n^2=n^2*R := by rw [sq,←mul_assoc,hn,mul_assoc,hn,mul_assoc]
    unfold Y
    rw [sp,sp,hc _ _ h2,hc _ _ hn]
  rw [hdist,hh]
  unfold Y
  noncomm_ring

theorem add_logs (R : A) (u v : A) (h : R*R=0)
    (hc : R*v=v*R) : (1+u*R)*(1+v*R)=1+(u+v)*R := by
  have hz : u*R*(v*R)=0 := by rw [←mul_assoc,mul_assoc u R v,hc,←mul_assoc,mul_assoc (u*v),h,mul_zero]
  rw [add_mul,one_mul,mul_add,mul_one,hz]
  noncomm_ring

#print axioms nilpotent
#print axioms parametrix
#print axioms add_logs
end FoldResidue
