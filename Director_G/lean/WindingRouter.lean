import Std

namespace WindingRouter

/-- Port v encodes the covering site x=v/2 and the arrival rail d=v%2
    (even R, odd L). Lift x+4 corresponds to reversing the winding bit. -/
abbrev Field := Array Int

def prepare (x d : Nat) : Field :=
  Array.ofFn fun i : Fin 16 => if i.val = 2*x+d then 1 else 0

def tick (clock : Nat) (plate : Bool) (f : Field) : Field :=
  Array.ofFn fun i : Fin 16 =>
    let x := i.val / 2
    let left := i.val % 2 = 1
    let src := (x + (if left then 1 else 7)) % 8
    let a := f[2*src]! + (if left then -f[2*src+1]! else f[2*src+1]!)
    if plate && (x % 4 == 2+(clock%2)) then -a else a

def route (back : Bool) (f : Field) : Field :=
  (List.range 12).foldl (fun g j =>
    let t := j+1
    let plate := if back then (t==1 || t==4 || t==5) else (t==8)
    tick t plate g) f

def source (back w d : Bool) : Field :=
  prepare ((if back then 2 else 0) + (if w then 4 else 0)) (if d then 1 else 0)

def target (back w d : Bool) : Field :=
  let result := prepare ((if back then 0 else 2) + (if xor w (!d) then 4 else 0)) (if d then 1 else 0)
  result.map fun a => a * (if back then -64 else 64)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 12000000 in
theorem routed : ∀ (back w d : Bool), route back (source back w d) = target back w d := by decide

#print axioms routed
end WindingRouter
