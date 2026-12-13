import Std

namespace RecordPurity

def state : Std.HashMap (Nat × Nat) Int := Id.run do
  let mut a : Std.HashMap (Nat × Nat) Int := {}
  for path in [:2048] do
    let mut pos := 11
    let mut rail := 1
    let mut tag := 0
    let mut sign : Int := 1
    for j in [:11] do
      let t := j + 1
      let out := (path / 2^j) % 2
      if rail == 0 && out == 0 then sign := -sign
      rail := out
      pos := if rail == 0 then pos - 1 else pos + 1
      let k := (pos + t - 11) / 2
      let w := if t ≤ 2 then t*(k%2) else if t == 3 then
                 (if k == 1 || k == 2 then 1 else 0)
               else if t ≤ 9 then 2^(t-2)*(k%2) else 0
      tag := tag ^^^ w
    let key := (2*pos+rail, tag)
    a := a.insert key (a.getD key 0 + sign)
  return a

def traceSquare : Int := Id.run do
  let a := state
  let mut result := 0
  for i in [:46] do
    for j in [:46] do
      let mut dot := 0
      for r in [:256] do
        dot := dot + a.getD (i,r) 0 * a.getD (j,r) 0
      result := result + dot*dot
  return result

example : traceSquare = 417216 := by native_decide
example : 10 * 6519 < 65536 ∧ 65536 < 11 * 6519 := by decide

end RecordPurity
