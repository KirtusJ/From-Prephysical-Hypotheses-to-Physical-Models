import Std

namespace TwoBlocks

-- false is the short block, true the long one. Bit zero is the left edge.
def width (b : Bool) : Nat := if b then 13 else 11
def row (b : Bool) (t : Nat) : Nat :=
  (if b then [0,21,4159,2133,3264,7029,2126,1924,0,1924,2126,7029,3264,2133,4159,21,0] else
             [0,21,1087,597,960,1653,590,388,0,388,590,1653,960,597,1087,21,0])[t]?.getD 0

def bit (b : Bool) (t i : Nat) := (row b t).testBit (i % width b)
def edge (b : Bool) (t : Nat) := (bit b t 0, bit b t (width b - 1))
def step (p l c r : Bool) := xor p (xor c (l || r))
def left (b : Bool) (i : Nat) := i+width b-1

def lawAt (b : Bool) (t i : Nat) :=
  bit b (t+2) i == step (bit b t i) (bit b (t+1) (left b i))
        (bit b (t+1) i) (bit b (t+1) (i+1))

def trip (b : Bool) (t i : Nat) :=
  4 * (bit b t (left b i)).toNat + 2 * (bit b t i).toNat + (bit b t (i+1)).toNat

def mark (b : Bool) (t i : Nat) :=
  let u := trip b (t-1) i
  let v := trip b t i
  let w := trip b (t+1) i
  (v == 1 || v == 4) && ((u == 5 && w == 7) || (u == 7 && w == 5))

set_option maxHeartbeats 5000000
set_option maxRecDepth 5000
theorem matched : ∀ t : Fin 17, edge false t.val = edge true t.val := by decide

theorem reflected : ∀ b : Bool, ∀ t : Fin 17,
    row b t.val = row b (16-t.val) := by decide

theorem ends : ∀ b : Bool, row b 0 = 0 ∧ row b 1 = 21 ∧
    row b 8 = 0 ∧ row b 15 = 21 ∧ row b 16 = 0 := by decide

theorem valid : ∀ b : Bool, ∀ t : Fin 15, ∀ i : Fin 13,
    i.val < width b → lawAt b t.val i.val = true := by decide

theorem allMarks : ∀ b : Bool, ∀ t : Fin 15, ∀ i : Fin 13,
    i.val < width b →
    (mark b (t.val+1) i.val = true ↔
      (t.val+1 = 4 ∨ t.val+1 = 12) ∧ (i.val = 5 ∨ i.val = width b-1)) := by decide

-- Use the direction of the single one in the central triple.
theorem read : ∀ b r s : Bool,
    let i := if s then width b-1 else 5
    let j := if s then i-3 else i+3
    let t := if r then 12 else 4
    let nearRow := if r then 13 else 3
    let inward := if r then 11 else 5
    trip b nearRow i = 5 ∧ trip b t i = (if s then 4 else 1) ∧ trip b inward i = 7 ∧
    bit b t j = (!b) ∧ bit b inward j = b := by decide

theorem moved :
    ((row false 1 ||| (row true 1 <<< 11)) ^^^
     (row true 1 ||| (row false 1 <<< 13))) = 2^11 + 2^17 := by decide

theorem invertPulse : ∀ b : Bool,
    bit b 3 8 = false ∧ bit b 4 7 = true ∧
    bit b 4 8 = (!b) ∧ bit b 5 8 = b := by decide

#print axioms matched
#print axioms reflected
#print axioms ends
#print axioms valid
#print axioms allMarks
#print axioms read
#print axioms moved
#print axioms invertPulse
end TwoBlocks
