import Hole83
namespace Additional
set_option maxHeartbeats 160000000
set_option maxRecDepth 65536

-- The same binary arithmetic with z^67=1, then reduction by Phi_67.
def mul (x y : Nat) : Nat :=
  let c := Hole83.raw x y 66
  let mask := 2^67-1
  let a := (c &&& mask) ^^^ (c >>> 67)
  if a ≥ 2^66 then a ^^^ mask else a
def pair (s n : Nat) : Nat → Nat × Nat
| 0 => (0,s)
| k+1 =>
  let (a,b) := pair s (n/2) k
  let c := mul a b ^^^ s
  if n % 2 == 0 then (mul a a,c) else (c,mul b b)
def d : Nat := (2^66+1)/5
def value (s : Nat) := (pair s d 64).1
def inv2 := 0x2aaaaaaaaaaaaaaaa
def inv4 := 0x3c86f21bc86f21bc8
def inv83 := 0xde43790de43790de4379

theorem inputs : d < 2^64 ∧ 5*d = 2^66+1 ∧ mul 3 inv2 = 1 ∧
    mul 23 inv4 = 1 ∧ Hole83.mul 23 inv83 = 1 := by decide +kernel
theorem pair67 : value inv2 = 0 ∧ value (mul 2 inv2) = 0 := by decide +kernel
def at67 (i : Nat) := value (mul (2^i) inv4)
def at83 (i : Nat) := Hole83.value (Hole83.mul (2^i) inv83)
def a := 0x359c281ba27ebc653
def b := 0x26873a80b1372fea31e9a
theorem four67 : at67 0 = a ∧ at67 1 = a ∧ at67 2 = a ∧
    at67 4 = (a ^^^ 1) := by decide +kernel
theorem four83 : at83 0 = b ∧ at83 1 = b ∧ at83 2 = (b ^^^ 1) ∧
    at83 4 = (b ^^^ 1) := by decide +kernel
#print axioms inputs
#print axioms pair67
#print axioms four67
#print axioms four83
end Additional
