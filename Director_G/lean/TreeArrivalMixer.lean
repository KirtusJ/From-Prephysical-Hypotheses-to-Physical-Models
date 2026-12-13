import Std

/-!
Two finite readouts for the signed Z6-03 half-line starting at (1,+).
A path has an integer gain numerator, with common normalization 2^(-t/2)
at walk tick t. The leftmost address bit is the first edge below the root.
-/
namespace TreeArrivalMixer

inductive Vertex
  | line (site : Nat) (right : Bool)
  | tree (address : List Bool)
  deriving BEq, DecidableEq, Repr

structure Word where
  vertex : Vertex
  first : Nat
  gain : Int
  deriving Repr

def root := Vertex.tree []
def parent := Vertex.tree [false]
def leaf := Vertex.tree [false,false]
def sibling := Vertex.tree [false,true]
def early := Vertex.tree [true,false,false]

def phase (reverse : Bool) : Int := if reverse then -1 else 1

/-- The first flag moves the line coin's minus sign from -- to ++.
    The fixed mixer modifies just the early input column; reverse changes its sign. -/
def tick (plusCoin fixed reverse : Bool) (time : Nat) (w : Word) : List Word :=
  match w.vertex with
  | .line x right =>
    let toLeft := if x = 1 then root else .line (x-1) false
    let first := if x = 1 then time else w.first
    [⟨.line (x+1) true, w.first, w.gain * phase (plusCoin && right)⟩,
     ⟨toLeft, first, w.gain * phase (!plusCoin && !right)⟩]
  | .tree addr =>
    if fixed && w.vertex == early then
      [⟨leaf,w.first,w.gain * phase reverse⟩, ⟨sibling,w.first,-w.gain * phase reverse⟩]
    else
      [⟨.tree (addr++[false]), w.first,w.gain⟩, ⟨.tree (addr++[true]), w.first,w.gain⟩]

def words (coin fixed reverse : Bool) : Nat → List Word
  | 0 => [⟨.line 1 true,0,1⟩]
  | t+1 => (words coin fixed reverse t).flatMap (tick coin fixed reverse (t+1))

/-- Pause the walk, exchange T(0) with T(00), then apply H at the
    root and T(0). Reverse applies a minus sign to the T(0) input. -/
def pulsed (reverse : Bool) (w : Word) : List Word :=
  let v := if w.vertex == parent then leaf else if w.vertex == leaf then parent else w.vertex
  if v == root then [⟨root,w.first,w.gain⟩,⟨parent,w.first,w.gain⟩]
  else if v == parent then
    [⟨root,w.first,w.gain*phase reverse⟩,⟨parent,w.first,-w.gain*phase reverse⟩]
  else [⟨v,w.first,w.gain⟩]

def amp (ws : List Word) (v : Vertex) (tag : Option Nat) : Int :=
  ((ws.filter fun w => (w.vertex == v) && tag.all (fun k => w.first == k)).map Word.gain).sum

def cells (ws : List Word) : List Vertex := (ws.map Word.vertex).eraseDups

/-- The replay preserves all interference within one first-departure tick. -/
def mass (ws : List Word) (tagged : Bool) (v : Vertex) : Int :=
  if tagged then ((ws.map Word.first).eraseDups.map fun k => amp ws v (some k)^2).sum
  else amp ws v none ^ 2

/-- In the paused circuit the H ports have an extra 1/sqrt(2) in amplitude.
    Other outputs keep their T3 amplitudes, giving twice their integer squares
    in the common denominator 16. In the fixed circuit all cells share 32. -/
def panel (ws : List Word) (portA portB : Vertex) (tagged paused : Bool) : Int × Int × Int :=
  let rest := (cells ws).filter fun v => v != portA && v != portB
  (mass ws tagged portA, mass ws tagged portB,
   (if paused then 2 else 1) * (rest.map (mass ws tagged)).sum)

def amplitudes (ws : List Word) (p q : Vertex) : Int × Int := (amp ws p none, amp ws q none)
def pairGains (reverse : Bool) : Int × Int := if reverse then (-2,0) else (0,-2)
def pairWeights (reverse : Bool) (other : Int) : Int × Int × Int :=
  if reverse then (4,0,other) else (0,4,other)

theorem incomingPaused : ∀ coin : Bool,
    let ws := words coin false false 3
    (amp ws root (some 3), amp ws leaf (some 1), amp ws parent none) = (-1,1,0) ∧
    amplitudes ws root leaf = (-1,1) := by decide

theorem incomingFixed : ∀ coin rev : Bool,
    let ws := words coin true rev 4
    (amp ws parent (some 3),amp ws early (some 1)) = (-1,1) ∧
    amplitudes ws parent early = (-1,1) := by decide

theorem pausedReadout : ∀ coin rev : Bool,
    let ws := (words coin false false 3).flatMap (pulsed rev)
    amplitudes ws root parent = pairGains rev ∧
    panel ws root parent false true = pairWeights rev 12 ∧
    panel ws root parent true true = (2,2,12) ∧
    ((cells ws).filter fun v => v != root && v != parent).all
      (fun v => mass ws true v == mass ws false v) = true := by decide

theorem fixedReadout : ∀ coin rev : Bool,
    let ws := words coin true rev 5
    amplitudes ws leaf sibling = pairGains rev ∧
    panel ws leaf sibling false false = pairWeights rev 28 ∧
    panel ws leaf sibling true false = (2,2,28) ∧
    ((cells ws).filter fun v => v != leaf && v != sibling).all
      (fun v => mass ws true v == mass ws false v) = true := by decide

/-- With the unmodified carrier the label is invisible in every occupied cell
    at each of these six finite clocks, starting at t=0. -/
theorem unmodifiedControl : ∀ (coin : Bool) (t : Fin 6),
    let ws := words coin false false t.val
    (cells ws).all (fun v => mass ws false v == mass ws true v) = true := by decide

#print axioms pausedReadout
#print axioms fixedReadout
#print axioms unmodifiedControl
end TreeArrivalMixer
