import Std

namespace TwoChannel

/-- Integer weight of a history after its common factor 2^(-n) is removed. -/
structure Path where
  x : Int
  y : Int
  port : Nat
  exponent : Int
  sign : Int

def branches (p : Path) : List Path := (List.range 6).filterMap fun b =>
  let turn := (b % 3 + 3 - p.port % 3) % 3
  if turn == 0 then none else
  let same := b / 3 == p.port / 3
  let power : Int := if same then (if b < 3 then 1 else -1) else 0
  let weight : Int := if same then (if b < 3 then 1 else -1)
                     else (if (b < 3) == (turn == 2) then 1 else -1)
  let dx : Int := if b % 3 == 0 then 1 else if b % 3 == 2 then -1 else 0
  let dy : Int := if b % 3 == 1 then 1 else if b % 3 == 2 then -1 else 0
  some ⟨p.x+dx,p.y+dy,b,p.exponent+power,p.sign*weight⟩

def histories : Nat → List Path
| 0 => [⟨0,0,0,0,1⟩]
| n+1 => (histories n).flatMap branches

def coefficients (n : Nat) : List Int := Id.run do
  let closed := (histories n).filter (fun p => p.x == 0 && p.y == 0)
  let mut coeff := Array.replicate (4*n+1) (0:Int)
  for a in closed do
    for b in closed do
      if a.port == b.port then
        let index := (a.exponent-b.exponent+(2*n:Int)).toNat
        coeff := coeff.modify index (· + a.sign*b.sign)
  return coeff.toList

theorem three : coefficients 3 = [0,0,0,0,-16,0,32,0,-16,0,0,0,0] := by native_decide
theorem six : coefficients 6 = [0,0,0,0,48,0,-128,0,320,0,-896,0,1312,0,-896,0,320,0,-128,0,48,0,0,0,0] := by native_decide

end TwoChannel
