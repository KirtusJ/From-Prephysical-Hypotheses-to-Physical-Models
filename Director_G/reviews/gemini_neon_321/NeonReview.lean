import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebra used in the two sharp-start and thermal tests. The Pauli operators,
   path counts, separability and physical interpretation are audited separately. -/
namespace NeonReview

/-- x and y are the diagonal column p-weights; h is 2^p, m the common mixed term. -/
theorem twoLaunches (x y h m : ℝ) (hpow : h ≠ 2)
    (hleft : h*x*(1-y) + m = x+1-y)
    (hright : h*(1-x)*y + m = 1-x+y) : x=y := by
  have factor : (h-2)*(x-y)=0 := by nlinarith only [hleft, hright]
  exact sub_eq_zero.mp ((mul_eq_zero.mp factor).resolve_left (sub_ne_zero.mpr hpow))

/-- The nine entries are in (+,0,−) order. The cap applies to each copy separately. -/
theorem witnessBound (pp pz pm zp zz zm mp mz mm : ℝ)
    (hmz : 0 ≤ mz) (hzm : 0 ≤ zm) (hmm : 0 ≤ mm)
    (total : pp+pz+pm+zp+zz+zm+mp+mz+mm=1)
    (rowCap : pp+pz+pm ≤ 1/2) (colCap : pp+zp+mp ≤ 1/2) :
    4*(pp-zz-3*(mz+zm)-5*mm) ≤ 0 := by
  linarith only [hmz,hzm,hmm,total,rowCap,colCap]

noncomputable def score (s : ℝ) := s^4-4*s^2+12*s-5

/-- Coordinates of the two-parameter family on the exposed face at the thermal root. -/
theorem contact (s : ℝ) (hs : score s=0) :
    let b := (1-s^4)/4
    let c := 1/2-s
    1-4*b = s^4 ∧ 1-4*b-8*c = (2*s-1)^2 ∧ 2-4*c=4*s := by
  dsimp [score] at hs ⊢
  constructor
  · ring
  constructor
  · nlinarith only [hs]
  · ring

/-- A plane which contains the indicated three affinely independent points
    has its four coefficients in the witness proportions. An interior contact
    forces containment of the entire face for any supporting plane. -/
theorem faceNormal (k v d e : ℝ)
    (origin : k+v+2*d+e=0)
    (alongB : -4*k-4*v=0) (alongC : -8*v-4*d=0) :
    v = -k ∧ d=2*k ∧ e= -4*k := by
  constructor
  · linarith only [alongB]
  constructor
  · linarith only [alongB,alongC]
  · linarith only [origin,alongB,alongC]

#print axioms twoLaunches
#print axioms witnessBound
#print axioms contact
#print axioms faceNormal
end NeonReview
