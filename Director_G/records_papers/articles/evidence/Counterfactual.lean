import Std

namespace Counterfactual
set_option maxHeartbeats 9000000
set_option maxRecDepth 16384

abbrev Pair := Nat × Nat
def left (y : Nat) := (y <<< 1) ||| ((y >>> 2399) % 2^1)
def right (y : Nat) := ((y % 2^2400) >>> 1) ||| (y <<< 2399)
def bitStep (x y : Nat) := (x ^^^ y ^^^ (left y ||| right y)) % 2^2400
def step (v : Pair) : Pair := (v.2, bitStep v.1 v.2)

theorem siteLaw (x y i : Nat) (hi : i<2400) : (bitStep x y).testBit i =
    xor (xor (x.testBit i) (y.testBit i))
      (y.testBit (if i=0 then 2399 else i-1) ||
        y.testBit (if i=2399 then 0 else i+1)) := by
  simp only [bitStep, left, right, Nat.testBit_mod_two_pow, Nat.testBit_or,
    Nat.testBit_xor, Nat.testBit_shiftLeft,Nat.testBit_shiftRight]
  by_cases lo : i=0
  · subst i
    simp
  by_cases top : i=2399
  · subst i
    simp
  simp [hi,lo,top,show ¬i<1 by omega,show 1≤i by omega,
    show ¬2399≤i by omega,show 1+i<2400 by omega,Nat.add_comm 1 i,show i+1<2400 by omega]

def evolve (v : Pair) : Nat → Pair
  | 0 => v
  | n+1 => step (evolve v n)

def add (v : Pair) (i x y : Nat) : Pair :=
  (v.1 ^^^ (x <<< i),v.2 ^^^ (y <<< i))

def slow (v : Pair) (i : Nat) (on : Bool) := if on then add v i 1 1 else v
def fast (v : Pair) (i : Nat) (on : Bool) := if on then add v i 3 6 else v

def background : Pair :=
  let k := (2^2400-1)/63
  (38*k,11*k)
def register (w : Bool) :=
  if w then add background 1203 0 15 else add background 1202 15 0
def window (v : Pair) (i n : Nat) : Pair :=
  ((v.1 >>> i) % (2^n), (v.2 >>> i) % (2^n))


-- Coordinates are shifted by +1200. Time zero is 30 steps before the answer.
def start (w alt : Bool) : Pair :=
  let r := if alt then
      if w then add background 1201 3 61 else add background 1199 78 23
    else register w
  let a := slow r 1168 w
  let b := add (add (add (add a 1213 1 1) 1221 0 15) 1318 1 1) 1382 15 0
  if alt then add (add b 882 3 6) 1098 3 6 else add (add b 876 3 6) 1092 3 6

def experiment (w : Bool) :=
  let r := slow (register false) 1213 w
  let a := add (add (add (add r 1220 15 0) 1382 15 0) 1258 1 1) 1360 1 1
  add (add a 1008 3 6) 792 3 6

def base (w : Bool) := add (register w) 1220 15 0
def dock (p : Pair) := window p 1189 41
def y (p : Pair) := (evolve p 30).1.testBit 1209
def check (p : Pair) :=
  let v := evolve p 240
  (p.1.testBit 1202, y p, (v.1.testBit 1209), xor (y p) (y (add p 1202 1 0)))

theorem contrasts : ∀ w a : Bool,
    let p := start w a
    evolve (experiment w) 84 = start w false ∧
    check p = (w && !a, w, w, w || a) ∧
    dock (evolve p 168) = dock (base w) ∧
    dock (evolve p 426) = dock (base w) := by decide +kernel

def agree (j : Nat) : Nat → Pair → Pair → Bool
  | 0, u, v => (u.1 >>> j == v.1 >>> j) && (u.2 >>> j == v.2 >>> j)
  | k+1, u, v => (u.1 >>> j == v.1 >>> j) && agree j k (step u) (step v)

theorem sameFilm : ∀ w : Bool,
    let u := start w false
    let v := start w true
    agree 1205 30 u v = true ∧
    agree 1187 570 (evolve u 30) (evolve v 30) = true := by decide +kernel

def leftSet (v : Pair) (w a : Bool) (k : Nat) :=
  let u := slow (slow v (874-k) w) (907-k) a
  add (add u (916-k) 1 1) (1018-k) 1 1
def center (v : Pair) := add v 1377 0 15
def rightSet (v : Pair) (w : Bool) (k : Nat) :=
  let z := if w then 0 else 6
  add (add v (1440+z+k) 3 6) (1656+z+k) 3 6

theorem separate : ∀ w a : Bool,
    evolve (start w a) 600 = rightSet (center (leftSet (base w) w a 0)) w 0 ∧
    evolve (leftSet background w a 0) 12 = leftSet background w a 6 ∧
    evolve (center (base w)) 12 = center (base w) ∧
    evolve (rightSet background w 0) 12 = rightSet background w 12 ∧
    evolve background 12 = background := by decide +kernel

#print axioms siteLaw
#print axioms contrasts
#print axioms sameFilm
#print axioms separate
end Counterfactual

namespace Counterfactual
set_option maxHeartbeats 9000000
set_option maxRecDepth 16384

def four (s d : Bool) : Pair :=
  let p := add background 1220 15 0
  if s then
    if d then add p 1195 1555 194 else add p 1195 1395 470
  else if d then add p 1199 78 23 else base false

def tailMark (p : Pair) (j : Nat) (s d : Bool) : Pair :=
  if s then
    if d then add p j 42 107 else add p j 98 47
  else if d then add p j 64 64 else p

def secondDiff (p : Pair) :=
  xor ((evolve p 240).1.testBit 1209) ((evolve (add p 1202 1 0) 240).1.testBit 1209)

theorem laterReport : ∀ w a : Bool, secondDiff (start w a) = xor w a := by decide +kernel

theorem fourAnswers : ∀ s d : Bool,
    let p := four s d
    check p = (s, false, false, d) ∧ secondDiff p = d ∧
    dock (evolve p 168) = dock (base false) ∧
    dock (evolve p 426) = dock (base false) := by decide +kernel

theorem fourFilm : ∀ s d : Bool,
    let p := four s d
    let m := base false
    agree 1205 29 p m = true ∧
    agree 1187 24 (evolve p 30) (evolve m 30) = true ∧
    evolve p 30 = tailMark m 1180 s d ∧
    evolve p 54 = tailMark m 1168 s d := by decide +kernel

theorem fourBlocks : ∀ s d : Bool,
    evolve background 6 = background ∧ evolve (base false) 6 = base false ∧
    evolve (tailMark background 1168 s d) 12 = tailMark background 1162 s d := by decide +kernel

#print axioms laterReport
#print axioms fourAnswers
#print axioms fourFilm
#print axioms fourBlocks
end Counterfactual
