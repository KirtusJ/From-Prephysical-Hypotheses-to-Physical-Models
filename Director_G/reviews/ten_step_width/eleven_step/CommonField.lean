import Std

namespace CommonField

-- Endpoint keys are twice the final site index plus the final rail bit.
-- Starting at index 11 includes both extreme terminal sites.
def path (bits : Nat) : Nat × Nat := Id.run do
  let mut site := 11
  let mut occupation := 0
  let mut rail := 0
  for t in [:11] do
    occupation := occupation + 11 ^ (site - 1)
    rail := bits / 2 ^ t % 2
    site := if rail == 0 then site - 1 else site + 1
  return (2 * site + rail, occupation)

def bucketCheck (values : List Nat) : Bool := Id.run do
  let mut seen : Std.HashMap Nat Int := {}
  for a in values do
    for b in values do
      let d : Int := (a : Int) - b
      let k := (d % 23593).toNat
      if let some prev := seen[k]? then
        if prev != d then return false
      seen := seen.insert k d
  return seen.size ≤ 3245

def allEndpoints : Bool := Id.run do
  let mut buckets : Std.HashMap Nat (List Nat) := {}
  for bits in [:2048] do
    let (e, a) := path bits
    buckets := buckets.insert e (a :: buckets.getD e [])
  return buckets.size == 22 && buckets.toList.all (fun item => bucketCheck item.2)

example : allEndpoints = true := by native_decide

end CommonField
