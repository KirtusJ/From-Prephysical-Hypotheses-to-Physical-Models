import Std

namespace Beacon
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
def window (v : Pair) (i n : Nat) : Pair :=
  ((v.1 >>> i) % (2^n), (v.2 >>> i) % (2^n))


def shiftTwo (x : Nat) := (x <<< 2) % 2^1200 ||| (x >>> 1198)
theorem sameOrbit :
    evolve (register true) 2 = (shiftTwo (register false).1, shiftTwo (register false).2) ∧
    evolve (register true) 6 = register true ∧ evolve (register false) 6 = register false := by
  decide +kernel

def ref (v : Pair) := add v 620 15 0
def far (v : Pair) := add v 782 15 0
def start (w a b : Bool) (k : Nat) :=
  let r := slow (far (ref (register false))) 613 w
  let p := fast (slow r (655+3*k) a) (414-6*k) a
  fast (slow p (763-3*k) b) (186+6*k) b

def shell (v : Pair) := (window v 589 11, window v 612 18, window v 776 16)
def raisedRef (v : Pair) := add v 621 0 15
def template := shell (slow (raisedRef (far background)) 595 true)
def cut (v : Pair) := window v 579 61
def dock (v : Pair) := window v 589 41
def event (x : Nat → Pair) (w : Bool) (n : Nat) : Prop :=
  cut (x (n-30)) = cut (slow (raisedRef (register w)) 613 true) ∧
  shell (x n) = template ∧ (x n).1.testBit 609 = w
instance (x : Nat → Pair) (w : Bool) (n : Nat) : Decidable (event x w n) := by
  unfold event
  infer_instance

-- Only designated hits here. Global exclusion is a separate exhaustive computation.
theorem reads : ∀ w a b : Bool, ∀ k : Fin 3,
    let x := evolve (start w a b k.val)
    let d := dock (ref (register w))
    dock (x 48) = d ∧ dock (x 252) = d ∧ dock (x 510) = d ∧ dock (x 684) = d ∧
    (a = true → event x w (108+6*k.val)) ∧
    (b = true → event x w (324-6*k.val+(if a then 6 else 0))) := by
  decide +kernel

def counterfeit := add (evolve (start false true false 1) 114) 609 1 0
theorem noAuthentication :
    shell counterfeit = template ∧ counterfeit.1.testBit 609 = true ∧
    (evolve (start false true false 1) 114).1.testBit 609 = false := by decide +kernel

#print axioms siteLaw
#print axioms sameOrbit
#print axioms reads
#print axioms noAuthentication
end Beacon
