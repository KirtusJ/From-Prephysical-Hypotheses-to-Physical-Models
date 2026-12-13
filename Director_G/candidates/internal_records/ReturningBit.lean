import Std
namespace ReturningBit

-- 0 and 1 are code. 2 and 3 are silent. Labels 4 and 5 in the
-- instruction column denote X and Y, not additional rack symbols.
abbrev Row := Nat × Nat × Nat × Nat
def diag (k : Nat) : Row := (k,k,k,k)
def letters := [0,1,2,3,4,5]
def ray (k : Nat) : Row :=
  match k with
  | 4 => (0,0,1,1)
  | 5 => (0,1,0,1)
  | _ => diag k
def rot : Nat → Nat
  | 0 => 0 | 1 => 3 | 2 => 1 | _ => 2
def act (p c : Nat) : Nat := rot p ^^^ rot c ^^^ c
def step (z : Row) (k : Nat) : Row :=
  let (a,b,c,d) := z
  let (p,q,r,s) := ray k
  (act a p, act b q, act c r, act d s)
def safe (z : Row) : Bool :=
  let (a,b,c,d) := z
  a != 0 && b != 0 && c != 0 && d != 1
def cover (z w : Row) : Bool :=
  let (a,b,c,d) := z
  let (p,q,r,s) := w
  (a == 1 || p == 1) && (b == 1 || q == 1) &&
    (c == 1 || r == 1) && (d == 0 || s == 0)

def labels := [0,1,2,3]
def rows : List Row := labels.flatMap fun a => labels.flatMap fun b =>
  labels.map fun c => (a,b,c,a ^^^ b ^^^ c)
def states := rows.filter safe
def checkPair (z w : Row) : Bool :=
  !cover z w || letters.all fun x =>
    let z' := step z x
    let w' := step w x
    !safe z' || !safe w' || letters.all fun y =>
      !safe (step z' y) || !safe (step w' y)

set_option maxHeartbeats 4000000
set_option maxRecDepth 6000

theorem rack : (labels.all fun u => labels.all fun v => labels.all fun w =>
    act (act u v) w == act (act u w) (act v w)) = true := by decide +kernel

theorem closed : (rows.all fun z => letters.all fun q =>
    rows.contains (step z q)) = true := by decide +kernel

theorem preserved (z : Row) (h : z ∈ rows) (l : List Nat)
    (hl : ∀ x ∈ l, x ∈ letters) : l.foldl step z ∈ rows := by
  induction l generalizing z with
  | nil => exact h
  | cons x xs ih =>
    have e := List.all_eq_true.mp (List.all_eq_true.mp closed z h) x (hl x (by simp))
    have g : step z x ∈ rows := by simpa using e
    exact ih (step z x) g (fun a ha => hl a (by simp [ha]))

theorem neverFixed (l : List Nat) (hl : ∀ x ∈ l, x ∈ letters)
    (p : Nat) (hp : p ∈ labels) : l.foldl step (diag p) ≠ (1,1,1,0) := by
  have h : diag p ∈ rows := by
    simp [labels] at hp
    rcases hp with a|a|a|a <;> subst p <;> decide +kernel
  intro e
  have hc := preserved (diag p) h l hl
  rw [e] at hc
  exact (by decide +kernel : (1,1,1,0) ∉ rows) hc

theorem counts : rows.length = 64 ∧ states.length = 20 ∧
    (states.flatMap fun z => states.filter (cover z)).length = 24 := by decide +kernel

theorem complete : (states.all fun z => states.all (checkPair z)) = true := by
  decide +kernel

theorem twoSteps (z w : Row) (hz : z ∈ states) (hw : w ∈ states)
    (hc : cover z w = true)
    (x y : Nat) (hx : x ∈ letters) (hy : y ∈ letters)
    (h1 : safe (step z x) = true) (h2 : safe (step w x) = true)
    (h3 : safe (step (step z x) y) = true)
    (h4 : safe (step (step w x) y) = true) : False := by
  have t := List.all_eq_true.mp (List.all_eq_true.mp complete z hz) w hw
  simp only [checkPair, hc, Bool.not_true, Bool.false_or] at t
  have t' := List.all_eq_true.mp t x hx
  simp only [h1,h2,Bool.not_true,Bool.false_or] at t'
  have t'' := List.all_eq_true.mp t' y hy
  simp [h3,h4] at t''

def history : Nat → Row
  | 0 => diag 2
  | n+1 => step (history n) (match n % 3 with | 0 => 4 | 1 => 5 | _ => 0)

theorem six : history 6 = history 0 := by decide +kernel

theorem repeats (n : Nat) : history (n+6) = history n := by
  induction n with
  | zero => exact six
  | succ n h =>
    have k : (n+6)%3 = n%3 := by omega
    change history ((n+6)+1) = history (n+1)
    rw [history,h,k]
    conv => rhs; rw [history]

theorem alwaysSafe (n : Nat) : safe (history n) = true := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : n < 6
    · have he : n=0 ∨ n=1 ∨ n=2 ∨ n=3 ∨ n=4 ∨ n=5 := by omega
      rcases he with h|h|h|h|h|h <;> subst n <;> decide +kernel
    · rw [show n = n-6+6 by omega, repeats]
      exact ih _ (by omega)

theorem observed : cover (history 1) (history 3) = true := by decide +kernel

#print axioms rack
#print axioms neverFixed
#print axioms twoSteps
#print axioms alwaysSafe
#print axioms observed
end ReturningBit
