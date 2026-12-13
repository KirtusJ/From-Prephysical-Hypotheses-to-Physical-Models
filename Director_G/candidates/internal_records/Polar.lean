import Std

namespace Polar

-- Lift spatial coordinates periodically to ℤ. Only the stated finite time window is used.
def linear (x : Nat → Int → Bool) (L : Nat) : Prop :=
  ∀ t, t+2 ≤ L → ∀ i, x (t+2) i =
    xor (x t i) (xor (x (t+1) (i-1)) (x (t+1) (i+1)))

theorem characteristic {x : Nat → Int → Bool} {L : Nat} (h : linear x L)
    (z : ∀ i, x 0 i = false) (t : Nat) (ht : t+1 ≤ L) (i : Int) :
    xor (x (t+1) i) (x t (i-1)) = x 1 (i+t) := by
  induction t generalizing i with
  | zero => simp [z]
  | succ t ih =>
    rw [h t ht]
    have step := ih (by omega) (i+1)
    rw [show i+1-1=i by omega, show i+1+(t:Int)=i+↑(t+1:Nat) by omega] at step
    rw [← step]
    cases x t i <;> cases x (t+1) (i-1) <;> cases x (t+1) (i+1) <;> rfl

theorem translated {x : Nat → Int → Bool} {L : Nat} (h : linear x L)
    (pos : 1 ≤ L) (z : ∀ i, x 0 i = false) (w : ∀ i, x L i = false) (i : Int) :
    x (L-1) i = x 1 (i+L) := by
  have a := characteristic h z (L-1) (by omega) (i+1)
  rw [show L-1+1=L by omega, w, show i+1-1=i by omega,
      show i+1+↑(L-1:Nat)=i+L by omega] at a
  simpa using a

-- A complete 13-site nonlinear witness, with periodic neighbors.
def state (t : Nat) : Nat :=
  [0, 17, 4155, 2133, 3268, 7035, 2112, 1947, 4132, 8164, 4155, 6048, 2122, 2911, 5290, 5280, 2907, 2116, 6069, 10, 6058, 6261, 4900, 1162, 7419, 1934, 5290, 6257, 4128, 0][t]?.getD 0

def rot (b k : Nat) := ((b <<< k) ||| (b >>> (13-k))) % 8192
def f54 (b : Nat) := b ^^^ (rot b 1 ||| rot b 12)

theorem orbit : ∀ i : Fin 28,
    state (i.val+2) = state i.val ^^^ f54 (state (i.val+1)) ∧
    0 < state (i.val+1) ∧ state (i.val+1) < 8192 := by decide

theorem sparseEnds : state 0 = 0 ∧ state 29 = 0 ∧
    state 1 = 2^0 + 2^4 ∧ state 28 = 2^5 + 2^12 ∧
    (state 1 &&& rot (state 1) 1) = 0 ∧ (state 28 &&& rot (state 28) 1) = 0 ∧
    (state 1 &&& rot (state 1) 4) ≠ 0 ∧ (state 28 &&& rot (state 28) 4) = 0 := by decide

theorem central {j a d : Nat}
    (hideLeft : a+1 ≤ j) (hideRight : a+1 ≤ 2*a+d-j) :
    a < j ∧ j < a+d := by omega

#print axioms characteristic
#print axioms translated
#print axioms orbit
#print axioms sparseEnds
#print axioms central
end Polar
