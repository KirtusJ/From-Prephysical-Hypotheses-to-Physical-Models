import Std

namespace RingSignal

/- The fixed targets persist. All mobile registers, including those
   with no designated observer, are updated by the same bijection. -/
variable {I Q : Type}
def localStep (prev : I → I) (act : Q → Q → Q) (s p : I → Q) (i : I) :=
  act (s (prev i)) (p (prev i))

def undo (next : I → I) (unact : Q → Q → Q) (s p : I → Q) (i : I) :=
  unact (s i) (p (next i))

theorem backward (prev next : I → I) (h : ∀ i, prev (next i) = i)
    (act unact : Q → Q → Q) (k : ∀ c p, unact c (act c p) = p) (s p : I → Q) :
    undo next unact s (localStep prev act s p) = p := by
  funext i
  simp [undo, localStep, h, k]

theorem forward (prev next : I → I) (h : ∀ i, next (prev i) = i)
    (act unact : Q → Q → Q) (k : ∀ c p, act c (unact c p) = p) (s p : I → Q) :
    localStep prev act s (undo next unact s p) = p := by
  funext i
  simp [undo, localStep, h, k]

abbrev Edge := Nat × Nat
def a : Edge := (0,1)
def b : Edge := (1,2)
def pairs := [(a,a),(a,b),(b,a),(b,b)]
def aim (i : Edge × Edge) := if i = (b,b) then a else b

def swap (c : Edge) (x : Nat) :=
  if x = c.1 then c.2 else if x = c.2 then c.1 else x

def cross (c p : Edge) : Edge :=
  let u := swap c p.1
  let v := swap c p.2
  (min u v, max u v)

def cell (fast : Bool) (i : Edge × Edge) : Nat → Edge
  | 0 => i.1
  | 1 => if fast then (1,3) else (2,3)
  | 2 => i.2
  | 3 => (2,3)
  | _ => (3,4)

def run (fast : Bool) (i : Edge × Edge) : Nat → Edge
  | 0 => if fast then (0,4) else (0,3)
  | n+1 => cross (cell fast i (n%5)) (run fast i n)

def good (i : Edge × Edge) (n : Nat) : Bool :=
  run false i n != (if i = (b,b) then b else a)

set_option maxRecDepth 12000
set_option maxHeartbeats 8000000

theorem fastFirst : (pairs.all fun i =>
    (run true i 7 == aim i) && (List.range 7).all fun n =>
      run true i n != a && run true i n != b) = true := by decide +kernel

theorem adverse : run true (a,b) 27 = a ∧ aim (a,b) = b := by decide +kernel

theorem common : (pairs.all fun i => run false i 12 == aim i) = true := by decide +kernel

theorem periodic (i : Edge × Edge) (hi : i ∈ pairs) (n : Nat) :
    run false i (n+60) = run false i n := by
  induction n with
  | zero =>
    simp [pairs] at hi
    rcases hi with h|h|h|h <;> subst i <;> decide +kernel
  | succ n ih =>
    change run false i ((n+60)+1) = run false i (n+1)
    have m : (n+60)%5 = n%5 := by omega
    rw [run, ih, m]
    conv => rhs; rw [run]

theorem cycle : (pairs.all fun i => (List.range 60).all (good i)) = true := by
  decide +kernel

theorem neverWrong (i : Edge × Edge) (hi : i ∈ pairs) (n : Nat) :
    good i n = true := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : n < 60
    · exact List.all_eq_true.mp (List.all_eq_true.mp cycle i hi) n (List.mem_range.mpr hn)
    · have small := ih (n-60) (by omega)
      unfold good at *
      rw [show n = n-60+60 by omega, periodic i hi]
      exact small

theorem commonAgain (i : Edge × Edge) (hi : i ∈ pairs) (k : Nat) :
    run false i (12+60*k) = aim i := by
  induction k with
  | zero => simpa using List.all_eq_true.mp common i hi
  | succ k ih =>
    rw [show 12+60*(k+1) = (12+60*k)+60 by omega, periodic i hi, ih]

#print axioms backward
#print axioms forward
#print axioms fastFirst
#print axioms adverse
#print axioms commonAgain
#print axioms neverWrong
end RingSignal
