import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SharedPhaseRead

inductive Sector where
  | plus
  | zero
  | minus
  deriving DecidableEq

def direction : Sector → ℤ
  | .plus => 1
  | .zero => 0
  | .minus => -1

def parity : Sector → ℤ
  | .zero => -1
  | _ => 1

def bellHit : Sector → ℤ
  | .plus => 1
  | _ => 0

/-- This integer score is 24 times the observable three-copy lower bound
    on the mean science Bell fidelity. The three sectors are in physical
    graph-Bell order. Only even numbers of parity factors occur. -/
def score (a b c : Sector) : ℤ :=
  let x := direction a
  let y := direction b
  let z := direction c
  let u := parity a
  let v := parity b
  let w := parity c
  (-6 : ℤ) + 17*(x+y+z) - 12*(x*y+x*z+y*z) + 12*x*y*z
    + 2*(u*v+u*w+v*w) - (x*v*w+y*u*w+z*u*v)

theorem threeCopyBound (a b c : Sector) :
    score a b c ≤ 8*(bellHit a + bellHit b + bellHit c) := by
  cases a <;> cases b <;> cases c <;> decide

/-- If the science fidelity is at most one half on each copy, then the
    mean of the integer score cannot exceed 12 on any joint source,
    once its expected value has been bounded by the spectral inequality. -/
theorem meanBound (f₁ f₂ f₃ measured : ℝ)
    (hf₁ : f₁≤1/2) (hf₂ : f₂≤1/2) (hf₃ : f₃≤1/2)
    (hs : measured≤8*(f₁+f₂+f₃)) : measured≤12 := by linarith

/-- A reference with two commuting fault bits: wrong science sign after
    parity comparison can occur only when exactly one fault occurs.
    The x,y,z,w bins are the two reference stabilizer signs (++,+−,−+,−−). -/
theorem gradeError (x y z w : ℝ) (hw : 0 ≤ w) (h : x+y+z+w=1) :
    1-(x-y-z+w) ≤ (1-(x+y-z-w))+(1-(x-y+z-w)) := by linarith

#print axioms threeCopyBound
#print axioms meanBound
#print axioms gradeError
end SharedPhaseRead
