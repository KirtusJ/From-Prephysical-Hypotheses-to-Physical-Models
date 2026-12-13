import Mathlib

/- The word is ordered from oldest to newest. P means the word is
   visited. Matching means the last bit can be replaced on this orbit. -/
namespace InternalRecords

def advance (w : List Bool) : List Bool → List Bool
  | [] => w
  | b :: bs => advance (w.tail ++ [b]) bs

theorem flush (u v w : List Bool) (h : u.length = v.length) :
    advance (u ++ w) v = w ++ v := by
  induction u generalizing v w with
  | nil =>
    have hv : v = [] := List.length_eq_zero_iff.mp h.symm
    subst v
    simp [advance]
  | cons a u ih =>
    cases v with
    | nil => simp at h
    | cons b v =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      simp only [List.cons_append, advance, List.tail_cons, List.append_assoc]
      rw [ih v (w ++ [b]) h]
      simp

theorem allWords (P : List Bool → Prop)
    (step : ∀ x, P x → ∃ b, P (x.tail ++ [b]))
    (pair : ∀ x a, P (x ++ [a]) → ∀ b, P (x ++ [b]))
    (u v : List Bool) (hu : P u) (h : u.length = v.length) : P v := by
  have run (t x : List Bool) (hx : P x) : P (advance x t) := by
    induction t generalizing x with
    | nil => exact hx
    | cons b t ih =>
      obtain ⟨a, ha⟩ := step x hx
      exact ih _ (pair _ a ha b)
  have he := flush u v [] h
  simp only [List.append_nil, List.nil_append] at he
  exact he ▸ run v u hu

theorem reversibleFeedback (f : Bool → Bool) (hf : Function.Injective f)
    (a : Bool) : f a = (a ^^ f false) := by
  have hn : f false ≠ f true := fun e => by cases hf e
  cases a <;> cases h : f false <;> cases k : f true <;> simp_all

theorem replicatedPairs (d k t : ℕ) (hk : k < d) :
    Even (t * 2 ^ (d-k)) := by
  obtain ⟨r, hr⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.sub_ne_zero_of_lt hk)
  rw [hr, pow_succ, ← mul_assoc, mul_two]
  exact ⟨_, rfl⟩

theorem lowFactor (b c : Bool) :
    (b || !c) = (b ^^ (!b && !c)) := by
  cases b <;> cases c <;> decide

#print axioms flush
#print axioms allWords
#print axioms reversibleFeedback
#print axioms replicatedPairs
#print axioms lowFactor
end InternalRecords
