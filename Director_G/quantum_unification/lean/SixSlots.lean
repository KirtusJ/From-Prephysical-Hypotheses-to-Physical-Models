import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Data.Fintype.Fin

namespace Six
abbrev T := Fin 3

/-- A permutation on three symbols has its sixth iterate equal to the identity. -/
theorem sixth (s : T → T) (hi : Function.Injective s) (i : T) :
    s (s (s (s (s (s i))))) = i := by
  have t : ∀ a b c : Fin 3, a ≠ b → b ≠ c → a ≠ c →
      ∀ n : Fin 3,
      let f := fun x : Fin 3 => if x=0 then a else if x=1 then b else c
      f (f (f (f (f (f n))))) = n := by decide
  have E : s = (fun x : Fin 3 => if x=0 then s 0 else if x=1 then s 1 else s 2) := by
    funext x
    unfold T at x
    fin_cases x <;> rfl
  have h := t (s 0) (s 1) (s 2) (hi.ne (by decide)) (hi.ne (by decide)) (hi.ne (by decide)) i
  conv_lhs => rw [E]
  exact h

/-- p(t) is the encoding after t idles and d(t), r(t) decode an idle tail
    followed by either the normal terminal read or the inverse-control read.
    u(t) is the active transition. All may depend freely on time.
    The identity for r(t) on p(t) states only that the whole word was idle
    before the terminal inverse, regardless of where we split it. -/
theorem slots (p d r u : ℕ → T → T) (s : T → T)
    (idle : ∀ t ≤ 6, ∀ i, d t (p t i) = i)
    (suffix : ∀ t ≤ 6, ∀ i, r t (p t i) = s i)
    (single : ∀ t < 6, ∀ i, r (t+1) (u t (p t i)) = i)
    (a : ℕ → T) (step : ∀ t < 6, a (t+1) = u t (a t))
    (j : T) (start : a 0 = p 0 j) : d 6 (a 6) = j := by
  have sur : ∀ t ≤ 6, Function.Surjective (p t) := by
    intro t ht
    exact Finite.surjective_of_injective (Function.LeftInverse.injective (idle t ht))
  have back : ∀ t ≤ 6, ∀ v, p t (d t v) = v := by
    intro t ht v
    obtain ⟨i,rfl⟩ := sur t ht v
    rw [idle t ht]
  have common : ∀ t ≤ 6, ∀ v, s (d t v) = r t v := by
    intro t ht v
    rw [← suffix t ht, back t ht]
  have si : Function.Injective s := by
    apply Finite.injective_iff_surjective.mpr
    intro i
    refine ⟨d 1 (u 0 (p 0 i)), ?_⟩
    rw [common 1 (by decide)]
    exact single 0 (by decide) i
  have link : ∀ t < 6, s (d (t+1) (a (t+1))) = d t (a t) := by
    intro t ht
    rw [common (t+1) ht,step t ht]
    have C := single t ht (d t (a t))
    rw [back t (by omega)] at C
    exact C
  have k := sixth s si (d 6 (a 6))
  rw [← k, link 5 (by decide), link 4 (by decide), link 3 (by decide),
      link 2 (by decide), link 1 (by decide), link 0 (by decide), start, idle 0 (by decide)]

#print axioms sixth
#print axioms slots
end Six
