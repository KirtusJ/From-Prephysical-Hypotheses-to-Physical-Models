import Std

namespace SeedPanel

def arrival (tick dest : Nat) : Nat := Id.run do
  -- dest is the physical arrival site plus 11.
  let j := (dest + tick - 11) / 2
  if tick == 1 then return j % 2
  if tick == 2 then return 2 * (j % 2)
  if tick == 3 then return if j == 1 || j == 2 then 1 else 0
  if tick ≤ 9 then return 2 ^ (tick - 2) * (j % 2)
  return 0

def route (bits : Nat) : Nat × Nat := Id.run do
  let mut x := 11
  let mut tag := 0
  let mut endpoint := 0
  for t in [:11] do
    let rail := bits / 2 ^ t % 2
    if t == 10 then endpoint := 2 * x + rail
    x := if rail == 0 then x - 1 else x + 1
    tag := tag ^^^ arrival (t + 1) x
  return (endpoint, tag)

def nearDifferences : Nat := Id.run do
  let mut paths : Std.HashMap Nat (List Nat) := {}
  for h in [:2048] do
    let (k, r) := route h
    if k / 2 == 3 || k / 2 == 19 then
      paths := paths.insert k (r :: paths.getD k [])
  let mut diffs : Std.HashSet Nat := {}
  for (_, labels) in paths.toList do
    for a in labels do
      for b in labels do
        if a != b then diffs := diffs.insert (a ^^^ b)
  return diffs.size

example : nearDifferences = 42 := by native_decide
example : 42 + 13 * 16 < 255 := by decide

end SeedPanel
