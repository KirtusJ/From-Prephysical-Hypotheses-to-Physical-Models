import Std
namespace Hole83
set_option maxHeartbeats 80000000
set_option maxRecDepth 32768

-- Polynomial representatives in F2[z]/(1+z+...+z^82).
-- Inputs have degree < 82. Fold z^83=1, then reduce z^82.
def raw (x y : Nat) : Nat → Nat
| 0 => 0
| k+1 => raw x y k ^^^ (if (y >>> k) % 2 == 1 then x <<< k else 0)

def mul (x y : Nat) : Nat :=
  let c := raw x y 82
  let mask := 2^83-1
  let a := (c &&& mask) ^^^ (c >>> 83)
  if a ≥ 2^82 then a ^^^ mask else a

-- D_n = v^n + v^(-n) with s = v + v^(-1).
-- Pair recursion on bits, low-order calls first.
def pair (s n : Nat) : Nat → Nat × Nat
| 0 => (0,s)
| k+1 =>
  let (a,b) := pair s (n/2) k
  let c := mul a b ^^^ s
  if n % 2 == 0 then (mul a a,c) else (c,mul b b)

def d : Nat := (2^82+1)/5
def oddPowers : Nat := 0x2aaaaaaaaaaaaaaaaaaaa
def value (s : Nat) := (pair s d 80).1

theorem controls : d < 2^80 ∧ 5*d = 2^82+1 ∧ mul 3 oddPowers = 1 ∧
    mul 2 oddPowers = oddPowers+1 := by decide +kernel

theorem vanishes : value 2 = 0 := by decide +kernel

theorem obstruction : value oddPowers = 0x26873a80b1372fea31e9a ∧
    value (oddPowers+1) = 0x26873a80b1372fea31e9b := by decide +kernel

#print axioms controls
#print axioms vanishes
#print axioms obstruction
end Hole83
