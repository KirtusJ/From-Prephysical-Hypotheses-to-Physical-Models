import Identification
namespace InfiniteFilm
open Counterfactual
set_option maxHeartbeats 650000
set_option maxRecDepth 16384

def strip (p : Line) (t : Nat) : Bool := (run p t (-14)).1

theorem twoSamples (s d : Bool) :
    let p := paper (four s d)
    (strip p 30,strip p 31) = (xor s d,d) := by
  have fit : fits (four s d) := by cases s <;> cases d <;> decide +kernel
  simp only [strip,bridge fit 30 (by decide) (-14) (by decide) (by decide),
             bridge fit 31 (by decide) (-14) (by decide) (by decide)]
  cases s <;> cases d <;> decide +kernel

theorem stripDecoder (s d : Bool) :
    let p := paper (four s d)
    (xor (strip p 30) (strip p 31),strip p 31) = (source p,change p 30) := by
  have a := twoSamples s d
  have z := fourOutcomes s d
  simp only [Prod.mk.injEq] at a
  simp only [outcome,Prod.mk.injEq] at z
  simp only [a.1,a.2,z.1,z.2.2.2.1]
  cases s <;> cases d <;> rfl

theorem oneBitImpossible (send : Bool → Bool → Bool) (decode : Bool → Bool × Bool) :
    ¬ ∀ s d : Bool, decode (send s d) = (s,d) := by
  intro all
  have z := all (!(decode false).1) (!(decode true).2)
  cases r : send (!(decode false).1) (!(decode true).2)
  · rw [r] at z
    have bad := congrArg Prod.fst z
    change (decode false).1 = !(decode false).1 at bad
    cases h : (decode false).1 <;> simp [h] at bad
  · rw [r] at z
    have bad := congrArg Prod.snd z
    change (decode true).2 = !(decode true).2 at bad
    cases h : (decode true).2 <;> simp [h] at bad

-- At most eleven residual steps remain after taking all complete blocks.
theorem stripForever {p q m r : Line} (a : Parts p m r (-13)) (b : Parts q m r (-13))
    (n : Nat) :
    run (cut (-13) p (cut 210 m r)) n (-14) =
    run (cut (-13) q (cut 210 m r)) n (-14) := by
  rw [← Nat.div_add_mod n 12,addRun,addRun,blocks a,blocks b]
  apply localCone
  intro i lo _
  unfold state cut
  split
  · rw [move,move,a.l _ (by omega),b.l _ (by omega)]
  · rfl

theorem lateStrip (s d : Bool) (t : Nat) (ht : 32 ≤ t) :
    strip (paper (four s d)) t = strip (paper (base false)) t := by
  have a : seals (A s d) (base false) background 1187 := by cases s <;> cases d <;> decide +kernel
  have b : seals background (base false) background 1187 := by decide +kernel
  have f : joins (four s d) (A s d) (base false) background 54 1187 := by
    cases s <;> cases d <;> decide +kernel
  have g : joins (base false) background (base false) background 54 1187 := by decide +kernel
  unfold strip
  by_cases small : t ≤ 54
  · have test : agree 1186 22 (evolve (four s d) 32) (evolve (base false) 32) = true := by
      cases s <;> cases d <;> decide +kernel
    have eq (p : Pair) (n : Nat) : evolve p (32+n) = evolve (evolve p 32) n := by
      induction n with
      | zero => rfl
      | succ n ih => rw [Nat.add_succ,evolve,ih]; rfl
    have h := sameRegion test (t-32) (by omega) (idx (-14)) (by decide)
    rw [← eq,← eq,show 32+(t-32)=t by omega] at h
    rw [bridge f.1 t (by omega) _ (by decide) (by decide),
        bridge g.1 t (by omega) _ (by decide) (by decide)]
    exact h
  · rw [show t=54+(t-54) by omega,addRun,addRun,
        joinAt f a (by decide) (quiet 9),joinAt g b (by decide) (quiet 9)]
    exact congrArg Prod.fst (stripForever (toParts a (by decide)) (toParts b (by decide)) (t-54))

#print axioms twoSamples
#print axioms stripDecoder
#print axioms oneBitImpossible
#print axioms stripForever
#print axioms lateStrip
end InfiniteFilm
