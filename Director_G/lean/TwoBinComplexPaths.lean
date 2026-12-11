import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Two sharp-start panels for the moving-shift coined walk. Amplitudes take values in any
commutative ring, including ℂ. Each tick mixes the two incoming rails and then translates
one site in the outgoing direction. The plate acts after the first tick of panel A. -/

namespace TwoBinComplexPaths

variable {R : Type*} [CommRing R]

/-- Coin matrix in rail order R,L, with rows (a,c) and (b,d). -/
structure Coin (R : Type*) where
  a : R
  b : R
  c : R
  d : R

inductive Rail where
  | right
  | left
  deriving DecidableEq

@[simp] private theorem left_ne_right : Rail.left ≠ Rail.right := by decide
@[simp] private theorem right_ne_left : Rail.right ≠ Rail.left := by decide

abbrev Field (R : Type*) := ℤ → Rail → R

/-- The canonical site label is the lifted integer on the line or its residue on the ring. -/
def line (x : ℤ) : ℤ := x

def four (x : ℤ) : ℤ := x % 4

def seed (site : ℤ → ℤ) (origin : ℤ) (rail : Rail) : Field R :=
  fun x r => if site x = site origin ∧ r = rail then 1 else 0

def tick (site : ℤ → ℤ) (C : Coin R) (f : Field R) : Field R :=
  fun x r => match r with
    | .right => C.a * f (site (x - 1)) .right + C.c * f (site (x - 1)) .left
    | .left  => C.b * f (site (x + 1)) .right + C.d * f (site (x + 1)) .left

def plate (site : ℤ → ℤ) (v : R) (f : Field R) : Field R :=
  fun x r => if site x = site 1 then v * f x r else f x r

def panelA (site : ℤ → ℤ) (C : Coin R) (v : R) : Field R :=
  tick site C (tick site C (plate site v (tick site C (seed site 0 .right))))

def panelB (site : ℤ → ℤ) (C : Coin R) : Field R :=
  tick site C (tick site C (seed site (-1) .left))

/-- The four line amplitudes retain the relative plate factor on just one of two paths. -/
theorem line_amplitudes (C : Coin R) (v : R) :
    panelA line C v 1 .right = C.a * C.b * C.c * (1 + v) ∧
    panelA line C v (-1) .right = C.b * C.d * C.c ∧
    panelB line C 1 .right = C.c * C.a ∧
    panelB line C (-1) .right = C.d * C.c := by
  constructor
  · norm_num [panelA, tick, seed, plate, line]
    ring
  constructor
  · norm_num [panelA, tick, seed, plate, line]
    ring
  constructor <;> norm_num [panelB, tick, seed, line] <;> ring

/-- On the four-cycle the all-right word contributes to the negative-bin label. -/
theorem four_amplitudes (C : Coin R) (v : R) :
    panelA four C v 1 .right = C.a * C.b * C.c * (1 + v) ∧
    panelA four C v 3 .right = C.b * C.d * C.c + C.a ^ 3 * v ∧
    panelB four C 1 .right = C.c * C.a ∧
    panelB four C 3 .right = C.d * C.c := by
  constructor
  · norm_num [panelA, tick, seed, plate, four]
    ring
  constructor
  · norm_num [panelA, tick, seed, plate, four]
    ring
  constructor <;> norm_num [panelB, tick, seed, four] <;> ring

/-- Polynomial form of the line contrast. Division requires nonzero reference amplitudes. -/
theorem cross_product (C : Coin R) (v : R) :
    panelA line C v 1 .right * panelB line C (-1) .right =
    (1 + v) * (panelA line C v (-1) .right * panelB line C 1 .right) := by
  obtain ⟨h₁,h₂,h₃,h₄⟩ := line_amplitudes C v
  rw [h₁,h₂,h₃,h₄]
  ring

#print axioms line_amplitudes
#print axioms four_amplitudes
#print axioms cross_product

end TwoBinComplexPaths
