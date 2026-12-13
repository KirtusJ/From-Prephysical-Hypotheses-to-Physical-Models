import Std
namespace PortLoop

-- f k t is the current bit at distance k upstream at source time t.
-- The supplied light-cone equality holds at all nonnegative t.
abbrev Wire := Nat → Nat → Bool

def recurrence (f : Wire) : Prop :=
  ∀ k t, f (k+1) (t+1) = xor (f k (t+2)) (f k t)

def receiver (s f : Wire) : Prop :=
  (∀ t, s 0 t = f 0 t) ∧
  ∀ k t, s (k+1) (t+3) = xor (s k (t+2)) (s k t)

theorem reconstruct {s f : Wire} (r : recurrence f) (p : receiver s f)
    (k n : Nat) (ok : k ≤ n) : s k (n+2*k) = f k n := by
  induction k generalizing n with
  | zero => simpa using p.1 n
  | succ k ih =>
    cases n with
    | zero => omega
    | succ n =>
      rw [show n+1+2*(k+1)=n+2*k+3 by omega,p.2,
        show n+2*k+2=n+2+2*k by omega,ih (n+2) (by omega),ih n (by omega),r]

inductive T where
  | none
  | one (payload : Bool)
  | many
deriving DecidableEq, Repr

def bit (x y : Bool) : T := if x then .none else .one y
def join : T → T → T
  | .none, q => q
  | q, .none => q
  | _, _ => .many

theorem assoc : ∀ a b c, join (join a b) c = join a (join b c) := by
  intro a b c
  cases a <;> cases b <;> cases c <;> rfl

def tally (f : Wire) (n : Nat) : Nat → T
  | 0 => bit (f 0 (n+1)) (f 0 n)
  | k+1 => join (tally f n k) (bit (f (k+1) (n+1)) (f (k+1) n))

-- Every non-source relay reads its predecessor two ticks back.
def tallyLaw (a : Nat → Nat → T) (s : Wire) : Prop :=
  (∀ t, a 0 (t+1) = bit (s 0 (t+1)) (s 0 t)) ∧
  ∀ k t, a (k+1) (t+2) = join (a k t) (bit (s (k+1) (t+2)) (s (k+1) (t+1)))

theorem exactTally {s f : Wire} {a : Nat → Nat → T}
    (r : recurrence f) (p : receiver s f) (w : tallyLaw a s)
    (k n : Nat) (ok : k ≤ n) : a k (n+1+2*k) = tally f n k := by
  induction k with
  | zero => simp only [Nat.mul_zero,Nat.add_zero,w.1,p.1,tally]
  | succ k ih =>
    rw [show n+1+2*(k+1)=n+1+2*k+2 by omega,w.2,ih (by omega),
      show n+1+2*k+2=n+1+2*(k+1) by omega,
      show n+1+2*k+1=n+2*(k+1) by omega,
      reconstruct r p (k+1) (n+1) (by omega),reconstruct r p (k+1) n ok,tally]

-- m=k+1. Port at tick t reads a k (t-1), shown at the first valid
-- report time t=3m-1 and every subsequent offset d.
theorem portal {s f : Wire} {a : Nat → Nat → T}
    (r : recurrence f) (p : receiver s f) (w : tallyLaw a s)
    (k d : Nat) :
    a k (3*(k+1)-2+d) = tally f (k+d) k := by
  rw [show 3*(k+1)-2+d=k+d+1+2*k by omega,exactTally r p w k (k+d) (by omega)]

theorem travel {X : Type} (z : Nat → X) (e : Nat → Nat → X)
    (origin : ∀ t, e 0 (t+1) = z t)
    (pass : ∀ k t, e (k+1) (t+1) = e k t)
    (k t : Nat) : e k (t+(k+1)) = z t := by
  induction k with
  | zero => exact origin _
  | succ k ih => rw [← Nat.add_assoc,pass,ih]

#print axioms reconstruct
#print axioms assoc
#print axioms exactTally
#print axioms portal
#print axioms travel
end PortLoop
