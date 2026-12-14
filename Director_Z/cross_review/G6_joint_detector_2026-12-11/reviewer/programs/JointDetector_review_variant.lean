import Std

namespace JointDetector

inductive Axis where
  | i | x | y | z
  deriving DecidableEq

def character (g p : Axis) : Int :=
  if g = .i ∨ p = .i ∨ g = p then 1 else -1

def overlap (p q : Axis) : Int :=
  character .i p * character .i q + character .x p * character .x q +
  character .y p * character .y q + character .z p * character .z q

theorem one_axis (p q : Axis) : overlap p q = if p = q then 4 else 0 := by
  cases p <;> cases q <;> decide

/-- Unnormalized tensor-product character sum for independent masks. -/
def maskWeight : List Axis → List Axis → Int
  | [], [] => 1
  | p :: ps, q :: qs => overlap p q * maskWeight ps qs
  | _, _ => 0

theorem mask_orthogonality (s t : List Axis) :
    maskWeight s t = if s = t then (4:Int)^s.length else 0 := by
  induction s generalizing t with
  | nil => cases t <;> simp [maskWeight]
  | cons p ps ih =>
    cases t with
    | nil => simp [maskWeight]
    | cons q qs =>
      by_cases h : p = q
      · subst q
        by_cases hs : ps = qs
        · subst qs
          simp [maskWeight, one_axis, ih, Int.pow_succ']
        · simp [maskWeight, one_axis, ih, hs]
      · simp [maskWeight, one_axis, ih, h]

def sgn (a : Bool) : Int := if a then 1 else -1
def bad (a b : Bool) : Int := if !a && !b then 1 else 0

theorem graph_cell (a b c d : Bool) :
    let defect := sgn a * sgn b * sgn c * sgn d -
                  (sgn a + sgn b - 1) * (sgn c + sgn d - 1)
    defect.natAbs = (4*(bad a b + bad c d)).natAbs := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms mask_orthogonality
#print axioms graph_cell
#print axioms one_axis
#check @mask_orthogonality
#check @graph_cell
-- reviewer's readings of the definitions (kernel evaluation)
example : character .y .x = -1 ∧ character .y .y = 1 ∧ character .x .z = -1 ∧ character .i .y = 1 := by decide
example : maskWeight [.y,.y,.y,.y] [.y,.y,.y,.y] = 256 ∧ maskWeight [.y,.y,.y,.y] [.x,.z,.x,.z] = 0 ∧ maskWeight [.y] [.y,.y] = 0 := by decide
end JointDetector
