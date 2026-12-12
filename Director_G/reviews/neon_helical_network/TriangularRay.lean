import Std
namespace TriangularRay

inductive Rail where
  | sw | north | east
  deriving DecidableEq, Repr
open Rail

-- Bloch factors (zw)⁻¹,w,z have endpoint displacements (−1,−1),(0,1),(1,0).
def dx : Rail → Int
  | sw => -1
  | north => 0
  | east => 1

def xpos (w : List Rail) : Int := (w.map dx).sum

theorem bound (w : List Rail) : xpos w ≤ (w.length : Int) := by
  induction w with
  | nil => decide
  | cons r w ih =>
    cases r <;> simp [xpos, dx] at * <;> omega

theorem extreme (w : List Rail) (h : xpos w = (w.length : Int)) :
    w = List.replicate w.length east := by
  induction w with
  | nil => rfl
  | cons r w ih =>
    have hw := bound w
    cases r with
    | sw => simp [xpos, dx] at h hw; omega
    | north => simp [xpos, dx] at h hw; omega
    | east =>
      have eq : xpos w = (w.length : Int) := by
        simp [xpos, dx] at h ⊢
        omega
      simpa [List.replicate_succ] using congrArg (List.cons east) (ih eq)

theorem exists_ray (n : Nat) : xpos (List.replicate n east) = (n : Int) := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [List.replicate_succ, xpos, List.map_cons, List.sum_cons, dx] at *
    omega

-- Entries of 3C. For a word the recorded rail is the post-junction outgoing rail.
def weight (r : Rail) : List Rail → Int
  | [] => 1
  | s::rest => (if r == s then -1 else 2) * weight s rest

theorem scaled_east (n : Nat) : weight east (List.replicate n east) = (-1 : Int)^n := by
  induction n with
  | zero => decide
  | succ n ih => simp [List.replicate_succ, weight, ih, Int.pow_succ, Int.mul_comm]

theorem only_ray_weight (r : List Rail) (h : xpos r = (r.length : Int)) :
    weight east r = (-1 : Int)^r.length := by
  have hw := extreme r h
  calc weight east r = weight east (List.replicate r.length east) := congrArg (weight east) hw
       _ = _ := scaled_east r.length

#print axioms extreme
#print axioms exists_ray
#print axioms only_ray_weight
end TriangularRay
