import SheetRoute

namespace Unmarked
open Route
set_option maxHeartbeats 12000000
set_option maxRecDepth 16384

-- Compare the forward and backward words as an unordered pair, in one frame.
def neighbors (s i : Nat) : Bool :=
  let p : Pt := (i,0)
  let walk := path (3*s) 0 p
  let a := walk [0,2,1,0,2,1]
  let b := walk [1,2,0,1,0,2]
  let w := if a == p || b == p then [1,0,2,1,0,2,0,2] else [0,2,0,2,1,0,2,1]
  let f := walk w
  let r := walk w.reverse
  (a.1 != i || a.2 == 0) && (b.1 != i || b.2 == 0) &&
    (f.1 == i) && (r.1 == i) && (f.2 == 1 || f.2 == -1) && (r.2 == -f.2)

theorem allFrames : ∀ s : Fin 16, ∀ i : Fin 16, neighbors s.val i.val = true := by
  decide +kernel

-- x 0 is the previous row B. x 1 is the current row A.
def Wave (x : Nat → Int → Int) : Prop :=
  ∀ t j, x (t+2) j = x (t+1) (j+1) + x (t+1) (j-1) - x t j

theorem transport (x : Nat → Int → Int) (h : Wave x) (t : Nat) (j : Int) :
    x (t+1) j - x t (j-1) = x 1 (j+t) - x 0 (j+t-1) ∧
    x (t+1) j - x t (j+1) = x 1 (j-t) - x 0 (j-t+1) := by
  induction t generalizing j with
  | zero => simp
  | succ t ih =>
    rw [h t j]
    have r := (ih (j+1)).1
    have l := (ih (j-1)).2
    rw [show j+1-1 = j by omega, show j+1+t = j+↑(t+1 : Nat) by omega] at r
    rw [show j-1+1 = j by omega, show j-1-t = j-↑(t+1 : Nat) by omega] at l
    constructor <;> omega

theorem localTrace (x : Nat → Int → Int) (h : Wave x) (t : Nat) (j : Int) :
    x (t+2) j - x t j =
      x 1 (j+t+1) + x 1 (j-t-1) - x 0 (j+t) - x 0 (j-t) := by
  have r := (transport x h t (j+1)).1
  have l := (transport x h t (j-1)).2
  rw [show j+1-1 = j by omega, show j+1+t = j+t+1 by omega,
      show j+↑t+1-1 = j+t by omega] at r
  rw [show j-1+1 = j by omega, show j-1-t = j-t-1 by omega,
      show j-↑t-1+1 = j-t by omega] at l
  rw [h]
  omega

-- In the overhang case, a square of half-length d has forced suffix.
-- The length m-d prefix generates every symbol by a step strictly to the left.
theorem overhang {α : Type} (w : Nat → α) (m d : Nat)
    (period : ∀ i, w (i+m) = w i) (sq : ∀ i, i < d → w (i+d) = w i)
    (lo : d < m) (j : Nat) (hj : j < d) (h : m-d ≤ j) :
    w j = w (j-(m-d)) := by
  have e := sq j hj
  rw [← e, show j+d = j-(m-d)+m by omega, period]

-- Change only A at the origin by one, uniformly on its integer lifts.
theorem echo (x y : Nat → Int → Int) (h : Wave x) (g : Wave y)
    (m : Int) (t : Nat)
    (same : ∀ j, y 0 j = x 0 j)
    (hit : ∀ j, y 1 j = x 1 j + (if m ∣ j then 1 else 0)) :
    (y (t+2) 0 - y t 0) - (x (t+2) 0 - x t 0) =
    (if m ∣ (↑t : Int)+1 then 2 else 0) := by
  rw [localTrace _ g, localTrace _ h, same, same, hit, hit]
  rw [show (0:Int)-t-1 = -(↑t+1 : Int) by omega]
  simp only [Int.dvd_neg, Int.zero_add]
  split <;> omega

#print axioms echo
#print axioms allFrames
#print axioms transport
#print axioms localTrace
#print axioms overhang
end Unmarked
