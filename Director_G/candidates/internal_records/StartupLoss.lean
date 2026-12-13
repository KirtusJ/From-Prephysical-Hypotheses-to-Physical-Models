import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.SetTheory.Cardinal.Finite

namespace StartupLoss

-- Parameterize source states by the prefix P and unused symbols Z.
-- No independence assumption on M after the first transition.
theorem contraction {P Z M S : Type} [Fintype P] [Fintype Z] [Fintype M]
    [Fintype S] (u : P × Z → S) (read : P → M → M)
    (sep : ∀ p q x y, read p x = read q y → p = q) :
    Nat.card (Set.range (fun v : (P × Z) × M => (u v.1, read v.1.1 v.2)))
      ≤ Fintype.card Z * Fintype.card M := by
  classical
  let f : (P × Z) × M → S × M := fun v => (u v.1, read v.1.1 v.2)
  let pre : Set.range f → (P × Z) × M := fun i => Classical.choose i.property
  have spec : ∀ i, f (pre i) = i.val := fun i => Classical.choose_spec i.property
  let enc : Set.range f → Z × M := fun i => ((pre i).1.2, i.val.2)
  have inj : Function.Injective enc := by
    intro i j h
    have he : i.val.2 = j.val.2 := congrArg (@Prod.snd Z M) h
    have he' := he
    rw [← spec i, ← spec j] at he'
    have p : (pre i).1.1 = (pre j).1.1 := sep _ _ (pre i).2 (pre j).2 he'
    have z : (pre i).1.2 = (pre j).1.2 := congrArg Prod.fst h
    have pz : (pre i).1 = (pre j).1 := Prod.ext p z
    apply Subtype.ext
    refine Prod.ext ?_ he
    rw [← spec i, ← spec j]
    exact congrArg u pz
  change Nat.card (Set.range f) ≤ _
  rw [Nat.card_eq_fintype_card, ← Fintype.card_prod]
  exact Fintype.card_le_of_injective enc inj

#print axioms contraction
end StartupLoss
