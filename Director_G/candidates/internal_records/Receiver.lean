import Std

namespace Receiver
set_option maxHeartbeats 6000000
set_option maxRecDepth 16384

abbrev Pair := Nat × Nat
def left (y : Nat) := (y <<< 1) ||| ((y >>> 1199) % 2^1)
def right (y : Nat) := ((y % 2^1200) >>> 1) ||| (y <<< 1199)
def bitStep (x y : Nat) := (x ^^^ y ^^^ (left y ||| right y)) % 2^1200
def step (v : Pair) : Pair := (v.2, bitStep v.1 v.2)

theorem siteLaw (x y i : Nat) (hi : i<1200) : (bitStep x y).testBit i =
    xor (xor (x.testBit i) (y.testBit i))
      (y.testBit (if i=0 then 1199 else i-1) ||
        y.testBit (if i=1199 then 0 else i+1)) := by
  simp only [bitStep, left, right, Nat.testBit_mod_two_pow, Nat.testBit_or,
    Nat.testBit_xor, Nat.testBit_shiftLeft,Nat.testBit_shiftRight]
  by_cases lo : i=0
  · subst i
    simp
  by_cases top : i=1199
  · subst i
    simp
  simp [hi,lo,top,show ¬i<1 by omega,show 1≤i by omega,
    show ¬1199≤i by omega,show 1+i<1200 by omega,Nat.add_comm 1 i,show i+1<1200 by omega]

def evolve (v : Pair) : Nat → Pair
  | 0 => v
  | n+1 => step (evolve v n)

def add (v : Pair) (i x y : Nat) : Pair :=
  (v.1 ^^^ (x <<< i),v.2 ^^^ (y <<< i))

def slow (v : Pair) (i : Nat) (on : Bool) := if on then add v i 1 1 else v
def fast (v : Pair) (i : Nat) (on : Bool) := if on then add v i 3 6 else v

def background : Pair :=
  let k := (2^1200-1)/63
  (38*k,11*k)
def register (w : Bool) :=
  if w then add background 603 0 15 else add background 602 15 0
def start (w a b : Bool) (i : Nat) : Pair :=
  let v := slow (register false) 613 w
  let u := fast (slow v 649 a) 432 a
  fast (slow u i b) 180 b

def window (v : Pair) (i n : Nat) : Pair :=
  ((v.1 >>> i) % (2^n), (v.2 >>> i) % (2^n))

def core (v : Pair) := window v 589 31
def domain (v : Pair) := window v 579 61

theorem states : core (register true) ≠ core (register false) ∧
    evolve (register false) 6 = register false ∧ evolve (register true) 6 = register true := by
  decide +kernel

-- Report a validity flag if the returning pulse disturbs the reference
-- on one of these three sites. Only interpreted at the tested reads.
def report (v : Pair) : Bool × Bool :=
  ((!(v.1.testBit 595)) || (v.1.testBit 598) || (!(v.1.testBit 601)), v.1.testBit 609)

-- In the nominal experiment the second slow pulse starts at 157.
-- Two further settings force either of the two cut positions independently of a.
def launch (a : Bool) (k : Fin 3) : Nat :=
  if k.val=0 then 757 else (if a then 754 else 757) + 3*(k.val-1)
def incoming (a : Bool) (k : Fin 3) : Nat :=
  if k.val=0 then (if a then 616 else 613) else 613 + 3*(k.val-1)

def raised (w : Bool) := if w then add background 605 30 15 else register true

-- Full state equalities in isolated collisions at the aligned phase.
theorem transport :
    evolve background 6 = background ∧
    evolve (slow background 613 true) 6 = slow background 610 true ∧
    evolve (slow background 610 true) 6 = slow background 607 true ∧
    evolve (fast background 588 true) 6 = fast background 594 true ∧
    evolve (raised true) 6 = raised true := by decide +kernel

theorem increment_and_restore : ∀ w : Bool,
    evolve (slow (register w) 613 true) 30 = slow (raised w) 595 true ∧
    evolve (slow (register w) 616 true) 30 = slow (raised w) 598 true ∧
    evolve (fast (raised w) 588 true) 30 = fast (register w) 612 true ∧
    (raised w).1.testBit 609 = w ∧ (register w).1.testBit 609 = false := by decide +kernel

theorem protocol : ∀ w a b : Bool, ∀ k : Fin 3,
    let x := evolve (start w a b (launch a k))
    window (x 0) 594 18 = window (register false) 594 18 ∧
    core (x 48) = core (register w) ∧
    domain (x 72) = domain (slow (register w) 613 a) ∧
    report (x 102) = (a, w && a) ∧
    core (x 216) = core (register w) ∧
    domain (x 288) = domain (slow (register w) (incoming a k) b) ∧
    report (x 318) = (b, w && b) ∧
    core (x 480) = core (register w) := by decide +kernel

-- Removing the first compensator loses the nominal stored value.
def noReturn (w : Bool) := slow (slow (register false) 613 w) 649 true

theorem uncompensated : ∀ w : Bool,
    report (evolve (noReturn w) 102) = (true,w) ∧
    core (evolve (noReturn w) 216) ≠ core (register w) := by decide +kernel

theorem late :
    (evolve (start true true true 766) 318).1.testBit 609 = false ∧
    (evolve (start true false true 766) 318).1.testBit 609 = true := by decide +kernel

#print axioms siteLaw
#print axioms states
#print axioms transport
#print axioms increment_and_restore
#print axioms protocol
#print axioms uncompensated
#print axioms late

end Receiver
