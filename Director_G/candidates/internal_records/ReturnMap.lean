import Mathlib

namespace ContactTrace

variable {S : Type}

def step (move : S → Bool → S) (h : S → Bool) (x : S × Bool) : S × Bool :=
  let b := x.2 ^^ h x.1
  (move x.1 b, b)

def path (move : S → Bool → S) (h : S → Bool) (x : S × Bool) : ℕ → S × Bool
  | 0 => x
  | i+1 => step move h (path move h x i)

theorem recover (move : S → Bool → S) (h : S → Bool) (x : S × Bool) :
    (x.2 ^^ (step move h x).2) = h x.1 := by
  change (x.2 ^^ (x.2 ^^ h x.1)) = h x.1
  cases e : x.2 <;> cases b : h x.1 <;> decide

theorem observedIff (move : S → Bool → S) (h g : S → Bool) (x : S × Bool) :
    (∀ i, (path move h x i).2 = (path move g x i).2) ↔
    (∀ i, h (path move h x i).1 = g (path move h x i).1) := by
  constructor
  · intro ho i
    have eq (j : ℕ) : path move h x j = path move g x j := by
      induction j with
      | zero => rfl
      | succ j ih =>
        apply Prod.ext
        · change move (path move h x j).1 (path move h x (j+1)).2 =
                 move (path move g x j).1 (path move g x (j+1)).2
          rw [ih, ho]
        · exact ho _
    have hs := ho (i+1)
    simp only [path, step] at hs
    rw [← eq i] at hs
    simpa using hs
  · intro hh i
    suffices H : path move h x i = path move g x i from congrArg Prod.snd H
    induction i with
    | zero => rfl
    | succ i ih => simp only [path, ← ih, step, hh i]

theorem extensionCount (P v : ℕ) : 2^(P-v) = 1 ↔ P ≤ v := by
  constructor
  · intro h
    by_contra! hg
    have hh : (1 : ℕ) < 2^(P-v) :=
      one_lt_pow₀ (by decide) (Nat.sub_ne_zero_of_lt hg)
    omega
  · intro h
    rw [Nat.sub_eq_zero_of_le h, pow_zero]

#print axioms recover
#print axioms observedIff
#print axioms extensionCount
end ContactTrace
