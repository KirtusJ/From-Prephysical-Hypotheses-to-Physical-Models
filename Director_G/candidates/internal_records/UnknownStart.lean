import Mathlib.Tactic.SplitIfs
namespace UnknownStart

-- K is [0,k), then B each for the extra silent, false and true blocks.
def xStep (b k : Nat) (x : Bool) (s : Nat) : Nat :=
  if x then
    if s+1 < k+b then s+1 else if s+1 = k+b then 0 else s
  else if s+1 < k then s+1 else if s+1 = k then k+2*b
  else if s = k+2*b then 0 else s

def undoX (b k : Nat) (x : Bool) (s : Nat) : Nat :=
  if x then
    if s = 0 then k+b-1 else if s < k+b then s-1 else s
  else if s = 0 then k+2*b else if s < k then s-1 else
    if s = k+2*b then k-1 else s

def yStep (b k : Nat) (y : Bool) (s : Nat) : Nat :=
  let h := if y then b else 2*b
  if s < k then s else if s < k+b then s+h
  else if k+h ≤ s ∧ s < k+h+b then s-h else s

def valid (b k : Nat) (x y : Bool) (s : Nat) : Prop :=
  match x,y with
  | true,true => s < k+2*b
  | true,false => s < k+b ∨ (k+2*b ≤ s ∧ s < k+3*b)
  | false,true => s < k ∨ s = k+2*b
  | false,false => s ≤ k ∨ s = k+2*b

set_option maxHeartbeats 3000000

theorem inverse (b k : Nat) (hb : 0 < b) (hk : 0 < k) (x y : Bool)
    (s : Nat) (hs : s < k+3*b) :
    undoX b k x (xStep b k x s) = s ∧ xStep b k x (undoX b k x s) = s ∧
    yStep b k y (yStep b k y s) = s ∧
    xStep b k x s < k+3*b ∧ yStep b k y s < k+3*b := by
  refine ⟨?_,?_,?_,?_,?_⟩
  · cases x <;> simp only [undoX,xStep,Bool.false_eq_true,if_false,if_true] <;> split_ifs <;> first | contradiction | omega
  · cases x <;> simp only [undoX,xStep,Bool.false_eq_true,if_false,if_true] <;> split_ifs <;> omega
  · cases y <;> simp [yStep] <;> split_ifs <;> omega
  · cases x <;> simp [xStep] <;> split_ifs <;> omega
  · cases y <;> simp [yStep] <;> split_ifs <;> omega

theorem start (b k s : Nat) (hs : s < k) (x y : Bool) : valid b k x y s := by
  cases x <;> cases y <;> simp [valid] <;> omega

theorem closed (b k : Nat) (hb : 0 < b) (hk : 0 < k) (x y : Bool)
    (s : Nat) (hs : valid b k x y s) :
    valid b k x y (xStep b k x s) ∧ valid b k x y (yStep b k y s) := by
  constructor
  · cases x <;> cases y <;> simp [valid,xStep] at * <;> split_ifs <;> omega
  · cases x <;> cases y <;> simp [valid,yStep] at * <;> split_ifs <;> omega

theorem reliable (b k : Nat) (hb : 0 < b) (x y : Bool) (s : Nat)
    (hs : valid b k x y s) (speak : k+b ≤ s) :
    s < k+3*b ∧ (k+2*b ≤ s ↔ (x && y) = false) := by
  cases x <;> cases y <;> simp [valid] at * <;> omega

-- Remaining budget along a run that has been silent since preparation.
def rank (b k s i j : Nat) : Nat :=
  if s < k then (k-s)*(b+1)+b-j else b+1-i

def quiet (k : Nat) (x : Bool) (s i : Nat) : Prop :=
  s < k ∨ (x = true ∧ s < k+i)

theorem step (b k s i j : Nat) (hi : i ≤ b) (hj : j ≤ b)
    (x y a : Bool) (h : quiet k x s i) (allowed : if a then i < b else j < b) :
    let t := if a then xStep b k x s else yStep b k y s
    let u := if a then i+1 else 0
    let v := if a then 0 else j+1
    t < k+b → quiet k x t u ∧ u ≤ b ∧ v ≤ b ∧
      rank b k t u v < rank b k s i j := by
  by_cases pre : s < k
  · have prod : (k-s)*(b+1) = (k-(s+1))*(b+1)+(b+1) := by
      rw [show k-s = k-(s+1)+1 by omega]
      rw [Nat.succ_mul]
    cases a <;> cases x <;> cases y <;>
      simp only [quiet,rank,xStep,yStep,Bool.false_eq_true, if_false,if_true,true_and,false_and,or_false] at allowed ⊢ <;> (try split_ifs) <;> first | contradiction | omega
  · have h' := h.resolve_left pre
    rcases h' with ⟨rfl,h'⟩
    cases a <;> cases y <;> simp [quiet,rank,xStep,yStep,pre] at allowed ⊢ <;> (try split_ifs) <;> first | contradiction | omega

-- Paths whose first n event results all remain silent.
inductive Path (b k : Nat) (x y : Bool) : Nat → Nat → Nat → Nat → Prop where
  | nil (s i j) : Path b k x y s i j 0
  | next (s i j n) (a : Bool)
     (legal : if a then i < b else j < b)
     (silent : (if a then xStep b k x s else yStep b k y s) < k+b)
     (tail : Path b k x y (if a then xStep b k x s else yStep b k y s)
         (if a then i+1 else 0) (if a then 0 else j+1) n) :
     Path b k x y s i j (n+1)

theorem shorter (b k s i j n : Nat) (x y : Bool) (h : Path b k x y s i j n)
    (hi : i ≤ b) (hj : j ≤ b) (hq : quiet k x s i) :
    n < rank b k s i j := by
  induction h with
  | nil s i j =>
    by_cases g : s < k
    · have pos : 0 < (k-s)*(b+1) := Nat.mul_pos (show 0 < k-s by omega) (Nat.succ_pos b)
      rw [rank,if_pos g]
      omega
    · rw [rank,if_neg g]
      omega
  | next s i j n a legal silent tail ih =>
    obtain ⟨q,p,t,z⟩ := step b k s i j hi hj x y a hq legal silent
    exact Nat.lt_of_le_of_lt (ih p t q) z

theorem first (b k s n : Nat) (x y : Bool) (h : Path b k x y s 0 0 n)
    (hs : s < k) : n < k*(b+1)+b := by
  have w := shorter b k s 0 0 n x y h (by omega) (by omega) (.inl hs)
  rw [rank,if_pos hs,Nat.sub_zero] at w
  exact Nat.lt_of_lt_of_le w (Nat.add_le_add_right (Nat.mul_le_mul_right _ (Nat.sub_le _ _)) _)

#print axioms first
#print axioms inverse
#print axioms start
#print axioms closed
#print axioms reliable
#print axioms step
end UnknownStart
