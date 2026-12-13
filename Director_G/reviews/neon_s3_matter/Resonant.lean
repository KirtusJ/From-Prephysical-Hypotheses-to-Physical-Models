import Std
namespace Resonant
structure Bloch where
  x : Int
  y : Int
  z : Int
def turn (j : Fin 4) (s : Bloch) : Bloch :=
  match j.val with
  | 0 => s
  | 1 => ⟨s.y,-s.x,s.z⟩
  | 2 => ⟨-s.x,-s.y,s.z⟩
  | _ => ⟨-s.y,s.x,s.z⟩
def step (j : Fin 4) (s : Bloch) :=
  turn j ⟨2*s.x, -s.y-s.z, 3*s.y-s.z⟩
theorem preserved (j : Fin 4) (s : Bloch) (h : s.z % 3 ≠ 0) :
    (step j s).z % 3 ≠ 0 := by
  have hz : (step j s).z = 3*s.y-s.z := by
    unfold step turn
    split <;> rfl
  rw [hz]
  omega
def evolve : List (Fin 4) → Bloch
  | [] => ⟨0,0,1⟩
  | j::js => step j (evolve js)
theorem unequal (js : List (Fin 4)) : (evolve js).z ≠ 0 := by
  have inv : ∀ w : List (Fin 4), (evolve w).z % 3 ≠ 0 := by
    intro w
    induction w with
    | nil => decide
    | cons j w ih => exact preserved j _ ih
  have := inv js
  omega
#print axioms unequal
end Resonant
