import Std

namespace LocalBit

-- Coordinate 11 represents the physical origin. Low path bits give early rails.
def route (path : Nat) : Nat × Nat × Nat × Int := Id.run do
  let mut x := 11
  let mut rail := 1
  let mut tag := 0
  let mut sign : Int := 1
  for t in [:11] do
    let tick := t + 1
    let out := path / 2^t % 2
    if out == 0 && rail == 0 then sign := -sign
    rail := out
    x := if out == 0 then x - 1 else x + 1
    let j := (x + tick - 11) / 2
    let write := if tick ≤ 2 then tick * (j % 2)
      else if tick == 3 then (if j == 1 || j == 2 then 1 else 0)
      else if tick ≤ 9 then 2^(tick-2) * (j % 2) else 0
    tag := tag ^^^ write
  return (x, rail, tag, sign)

def localGram : List Int := Id.run do
  let mut a : Std.HashMap Nat Int := {}
  for path in [:2048] do
    let (x, rail, tag, s) := route path
    if x == 4 then
      let k := 256 * rail + tag
      a := a.insert k (s + a.getD k 0)
  let mut entries := #[]
  for i in [:4] do
    for j in [:4] do
      let mut s := 0
      for k in [:128] do
        s := s + a.getD (128*i + k) 0 * a.getD (128*j + k) 0
      entries := entries.push s
  return entries.toList

example : localGram = [36,5,1,-7, 5,9,-1,-7, 1,-1,1,-1, -7,-7,-1,9] := by
  native_decide

end LocalBit
