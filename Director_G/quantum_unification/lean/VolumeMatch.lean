import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Pullbacks of the two volume choices to flat wave functions.
The double divergence and the Fourier counts are supplied to these
identities. No formal infinite-dimensional determinant is used. -/
namespace VolumeMatch
noncomputable section

-- Real Dirichlet product, after the two test functions have been
-- multiplied by exp(-sigma).
theorem halfDensity (u v du dv s c : ℝ) :
    c*(du-s*u)*(dv-s*v)/2 =
    c*du*dv/2 - c*s*(du*v+u*dv)/2 + c*s^2*u*v/2 := by ring

-- The mixed divergence of (u.v)^2 in two real target dimensions.
theorem mixed (x y z w : ℝ) :
    (4*x*z+2*y*w)+(4*y*w+2*x*z) = 6*(x*z+y*w) := by ring

theorem logLocal (r : ℝ) :
    (2/45 : ℝ)*r^4/4 - (r^2/3)^2/8 = -r^4/360 := by ring

def localPot (d : ℝ) : ℝ :=
  d^2/72 - 16*d^2/720

def detPot (d y : ℝ) : ℝ :=
  d^2/72 + 16*d^2/180 - (4*d^2+12*(d^2-y))/144

theorem difference (d y : ℝ) :
    detPot d y - localPot d = y/12 := by
  unfold detPot localPot
  ring

theorem localShift (k : ℝ) : localPot (2*k) = -k^2/30 := by
  unfold localPot; ring

theorem detShift (k : ℝ) : detPot (2*k) (k^2) = k^2/20 := by
  unfold detPot; ring

theorem matchOne : (-2/15 : ℝ) + localPot 2 = -1/6 := by
  norm_num [localPot]

theorem matchTwo : (-13/60 : ℝ) + detPot 2 1 = -1/6 := by
  norm_num [detPot]

-- The agreement is asymptotic. X,Y,Z are out-of-band sums at
-- a finite external label and Z includes its squared frequency.
theorem finiteResidual (x y z d : ℝ) :
    (6*x-3*y-3*z)/72 + localPot d - detPot d y =
      (2*x-3*y-z)/24 := by
  unfold localPot detPot
  ring

theorem lowResidual (x y z h d : ℝ) (hxy : 2*x+h=3*y) (hh : 0<h)
    (hz : 0 ≤ z) :
    (6*x-3*y-3*z)/72 + localPot d - detPot d y < 0 := by
  rw [finiteResidual]
  linarith

#print axioms halfDensity
#print axioms mixed
#print axioms logLocal
#print axioms difference
#print axioms localShift
#print axioms detShift
#print axioms matchOne
#print axioms matchTwo
#print axioms finiteResidual
#print axioms lowResidual
end
end VolumeMatch
