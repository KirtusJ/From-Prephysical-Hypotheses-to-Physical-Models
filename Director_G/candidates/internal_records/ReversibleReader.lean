import Mathlib.Tactic.SplitIfs

namespace ReversibleReader

-- The silent states are 0 through b. False and true occupy the
-- following two blocks of length b each.
def left (b : Nat) (x : Bool) (s : Nat) :=
  if x then
    if b < s then s else if s = b then 0 else s+1
  else if s = 0 then 2*b+1 else if s = 2*b+1 then 0 else s

def back (b : Nat) (x : Bool) (s : Nat) :=
  if x then
    if b < s then s else if s = 0 then b else s-1
  else left b false s

def right (b : Nat) (y : Bool) (s : Nat) :=
  let h := if y then b else 2*b
  if s = 0 then 0 else if s ≤ b then s+h
  else if h < s ∧ s ≤ h+b then s-h else s

def valid (b : Nat) (x y : Bool) (s : Nat) : Prop :=
  match x,y with
  | true,true => s ≤ 2*b
  | true,false => s ≤ b ∨ (2*b < s ∧ s ≤ 3*b)
  | false,true => s = 0 ∨ s = 2*b+1
  | false,false => s = 0 ∨ s = 1 ∨ s = 2*b+1

set_option maxHeartbeats 2000000

theorem inverse (b : Nat) (hb : 0 < b) (x y : Bool) (s : Nat) (hs : s ≤ 3*b) :
    back b x (left b x s) = s ∧ left b x (back b x s) = s ∧
    right b y (right b y s) = s ∧ left b x s ≤ 3*b ∧ right b y s ≤ 3*b := by
  refine ⟨?_,?_,?_,?_,?_⟩
  · cases x <;> simp only [back,left, Bool.false_eq_true, if_false, if_true] <;> split_ifs <;> first | contradiction | omega
  · cases x <;> simp only [back,left, Bool.false_eq_true, if_false, if_true] <;> split_ifs <;> first | contradiction | omega
  · cases y <;> simp [right] <;> split_ifs <;> omega
  · cases x <;> simp [left] <;> split_ifs <;> omega
  · cases y <;> simp [right] <;> split_ifs <;> omega

theorem start (b : Nat) (x y : Bool) : valid b x y 0 := by
  cases x <;> cases y <;> simp [valid]

theorem closed (b : Nat) (hb : 0 < b) (x y : Bool) (s : Nat) (hs : valid b x y s) :
    valid b x y (left b x s) ∧ valid b x y (right b y s) := by
  constructor
  · cases x <;> cases y <;> simp [valid,left] at * <;> split_ifs <;> omega
  · cases x <;> cases y <;> simp [valid,right] at * <;> split_ifs <;> omega

theorem reliable (b : Nat) (hb : 0 < b) (x y : Bool) (s : Nat)
    (hs : valid b x y s) (speak : b < s) :
    s ≤ 3*b ∧ (2*b < s ↔ (x && y) = false) := by
  cases x <;> cases y <;> simp [valid] at * <;> omega

def advance (b : Nat) (x : Bool) (s : Nat) : Nat → Nat
  | 0 => s
  | n+1 => left b x (advance b x s n)

theorem fromZero (b k : Nat) (hk : k ≤ b) : advance b true 0 k = k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [advance,ih (by omega)]
    simp [left,show ¬ b < k by omega,show k ≠ b by omega]

/-- For a silent starting state a Y, then 1..b Xs, then Y,
gives a visible answer after the first Y, the first X or the last Y. -/
theorem progress (b k : Nat) (hb : 0 < b) (hk : 0 < k) (h : k ≤ b)
    (x y : Bool) (s : Nat) (hs : s ≤ b) :
    let a := right b y s
    b < a ∨ b < left b x a ∨ b < right b y (advance b x a k) := by
  intro a
  by_cases ha : b < a
  · exact .inl ha
  have z : a = 0 := by
    unfold a right at *
    cases y <;> simp at * <;> split_ifs at * <;> omega
  rw [z]
  cases x
  · right; left; simp [left]; omega
  · right; right
    rw [fromZero b k h]
    cases y <;> simp [right,h,show k ≠ 0 by omega] <;> omega

#print axioms inverse
#print axioms start
#print axioms closed
#print axioms reliable
#print axioms progress
end ReversibleReader
