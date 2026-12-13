import Mathlib

namespace PhaseRead
variable {Q : Type} (T : Q → Bool → Q) (code : List Bool → Q)

-- Every binary length-(k+1) block occurs on the native cycle.
def Locked (k : ℕ) : Prop :=
  ∀ (q : Q) (w : List Bool), w.length = k + 1 → w.foldl T q = code w

-- Overlap two windows in an arbitrary word, including a nonnative final input.
theorem forced {k : ℕ} (lock : Locked T code k)
    (a b : Bool) (tail : List Bool) (h : tail.length = k) :
    T (code (a :: tail)) b = code (tail ++ [b]) := by
  have eq := lock (T (code tail) a) (tail ++ [b]) (by simp [h])
  rw [List.foldl_append] at eq
  have p := lock (code tail) (a :: tail) (by simp [h])
  rw [List.foldl_cons] at p
  simpa only [List.foldl_cons, List.foldl_nil, p] using eq

theorem unique {k : ℕ} {U : Q → Bool → Q}
    (lock : Locked T code k) (other : Locked U code k)
    (allCodes : ∀ q, ∃ a tail, List.length tail = k ∧ code (a :: tail) = q) :
    T = U := by
  funext q b
  obtain ⟨a,t,h,rfl⟩ := allCodes q
  exact (forced T code lock a b t h).trans (forced U code other a b t h).symm

-- Even reversible single-bit scattering can have a non-injective
-- reader update after discarding an outgoing stream.
def scatter (a b c u : Bool) : (Bool × Bool × Bool) × Bool := ((b,c,u),a)
theorem recover (a b c u : Bool) :
    let y := scatter a b c u
    (y.2,y.1.1,y.1.2.1,y.1.2.2) = (a,b,c,u) := rfl

-- Disallow discarded outputs and require every fixed-input map injective.
theorem injectiveRun (inj : ∀ b, Function.Injective (fun q => T q b)) (w : List Bool) :
    Function.Injective (fun q => w.foldl T q) := by
  induction w with
  | nil => exact Function.injective_id
  | cons a w ih => exact ih.comp (inj a)

theorem cannotLock [Nontrivial Q] (inj : ∀ b, Function.Injective (fun q => T q b))
    (k : ℕ) : ¬ Locked T code k := by
  intro h
  obtain ⟨x,y,ne⟩ := exists_pair_ne Q
  let w := List.replicate (k+1) false
  have hw : w.length = k+1 := by simp [w]
  exact ne (injectiveRun T inj w ((h x w hw).trans (h y w hw).symm))

#print axioms unique
#print axioms cannotLock
#print axioms recover
end PhaseRead
