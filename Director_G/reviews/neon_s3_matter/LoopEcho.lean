import Std

namespace LoopEcho
-- Return amplitude times four, in Gaussian integers. At a balanced pulse
-- the four two-color histories have equal weights and occupancies 0,1,1,2.
def phase (k : Nat) : Prod Int Int :=
  match k % 4 with
  | 0 => (1, 0)
  | 1 => (0, -1)
  | 2 => (-1, 0)
  | _ => (0, 1)

def mass16 (signLoop : Bool) (beta tau : Nat) : Int := Id.run do
  let mut re : Int := 0
  let mut im : Int := 0
  for n in [0, 1, 1, 2] do
    let e := if signLoop then 2 - n else n
    let z := phase (beta*n + tau*e)
    re := re + z.1
    im := im + z.2
  return re*re + im*im

theorem crossed : ([0,1,2,3].map (mass16 false 1),
                   [0,1,2,3].map (mass16 true 1)) =
                  ([4,0,4,16], [4,16,4,0]) := by decide

theorem reference_off (t : Fin 4) : mass16 false 0 t.val = mass16 true 0 t.val := by
  revert t
  decide

#print axioms crossed
#print axioms reference_off
end LoopEcho
