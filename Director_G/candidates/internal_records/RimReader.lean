import Std

namespace RimReader
def f (x y z : Bool) := xor y (x || z)
def no11 (x y : Bool) := !(x && y)
def sparse (a b c d e g h : Bool) :=
  no11 a b && no11 b c && no11 c d && no11 d e && no11 e g && no11 g h

def pulse (v : Bool) (left right : Nat) :=
  v && ((left == 3 && right == 0) || (right == 3 && left == 0))

def weight (a b c : Bool) := a.toNat + b.toNat + c.toNat

-- At an inward distance of three edges from a blank rim.
-- Nine consecutive seed bits suffice to compute all seven observed bits.
def verify (z a b c d e g h k : Bool) : Bool :=
  let o := f z a b
  let p := f a b c
  let q := f b c d
  let r := f c d e
  let s := f d e g
  let t := f e g h
  let u := xor b (f o p q)
  let v := xor c (f p q r)
  let w := xor d (f q r s)
  let x := xor e (f r s t)
  let y := xor g (f s t (f g h k))
  let l := xor q (f u v w)
  let m := xor r (f v w x)
  let n := xor s (f w x y)
  let i := weight q r s
  let j := weight l m n
  (pulse w i j == d) && (pulse w j i == d) &&
    ((w && r) == d) && (!d || (i == 3 && j == 0))

set_option maxHeartbeats 2000000 in
theorem localCheck : ∀ z a b c d e g h k : Bool,
    (no11 z a && sparse a b c d e g h && no11 h k) = true →
    verify z a b c d e g h k = true := by decide

def rot (b k : Nat) := ((b <<< k) ||| (b >>> (13-k))) % 8192
def f54 (b : Nat) := b ^^^ (rot b 1 ||| rot b 12)
def third (b : Nat) := b ^^^ f54 (f54 b)

theorem collision :
    (17 &&& rot 17 1) = 0 ∧ (21 &&& rot 21 1) = 0 ∧
    (17 &&& 4) ≠ (21 &&& 4) ∧ third 17 = third 21 := by decide

#print axioms localCheck
#print axioms collision
end RimReader
