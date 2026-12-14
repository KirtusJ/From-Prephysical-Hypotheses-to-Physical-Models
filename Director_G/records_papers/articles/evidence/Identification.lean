import Witness
namespace InfiniteFilm
open Counterfactual
set_option maxHeartbeats 550000
set_option maxRecDepth 16384

def source (p : Line) := (p 2).1
def readout (p : Line) (t : Nat) := (run p t 9).1
def flip (p : Line) : Line := fun i =>
  if i=2 then (!(p i).1,(p i).2) else p i
def change (p : Line) (t : Nat) := xor (readout p t) (readout (flip p) t)

theorem exactFlip (p : Pair) : flip (paper p) = paper (add p 1202 1 0) := by
  funext i
  unfold flip paper
  by_cases k : i=2
  · subst i
    simp only [if_pos (show (-500:Int) ≤ 2 ∧ 2 ≤ (500:Int) by decide),tile,bits,add,Nat.testBit_xor]
    rw [show idx 2=1202 by rfl,show (1 <<< 1202 : Nat).testBit 1202 = true by decide +kernel]
    simp
  · rw [if_neg k]
    split
    · have h : idx i ≠ 1202 := by unfold idx; omega
      have u : (1 <<< 1202 : Nat).testBit (idx i) = false := by
        rw [Nat.testBit_shiftLeft]
        by_cases w : 1202 ≤ idx i
        · rw [show (1:Nat)=2^0 by rfl,Nat.testBit_two_pow];simp [w,show idx i - 1202 ≠ 0 by omega,show 0 ≠ idx i-1202 by omega]
        · simp [w]
      simp only [tile,bits,add,Nat.testBit_xor,u]
      simp
    · rfl

theorem exactRead {p : Pair} (f : fits p) (t : Nat) (h : t ≤ 600) :
    readout (paper p) t = (evolve p t).1.testBit 1209 := by
  rw [readout,bridge f t h 9 (by decide) (by decide)]
  rfl

def outcome (p : Line) :=
  (source p, readout p 30,readout p 240,change p 30,change p 240)

theorem data {p : Pair} (h : fits p) (f : fits (add p 1202 1 0)) :
    outcome (paper p) = (p.1.testBit 1202,y p,(evolve p 240).1.testBit 1209,
      xor (y p) (y (add p 1202 1 0)),secondDiff p) := by
  unfold outcome change
  simp only [exactFlip,exactRead h 30 (by decide),exactRead h 240 (by decide),
      exactRead f 30 (by decide),exactRead f 240 (by decide)]
  rfl

def localReturn (p q : Line) (t : Nat) :=
  ∀ i : Int, -11 ≤ i → i ≤ 29 → run p t i = q i

theorem dockRead {p q : Pair} {t : Nat} (f : fits p) (ht : t ≤ 600)
    (h : dock (evolve p t) = dock q) : localReturn (paper p) (paper q) t := by
  intro i lo hi
  rw [bridge f t ht i (by omega) (by omega),paper,if_pos (by omega)]
  exact win h _ (by unfold idx; omega) (by unfold idx; omega)

theorem fourOutcomes (s d : Bool) :
    outcome (paper (four s d)) = (s,false,false,d,d) := by
  refine Eq.trans (data ?_ ?_) ?_
  all_goals cases s <;> cases d <;> decide +kernel

theorem originalOutcomes (w a : Bool) :
    outcome (paper (start w a)) = (w && !a,w,w,w || a,xor w a) := by
  refine Eq.trans (data ?_ ?_) ?_
  all_goals cases w <;> cases a <;> decide +kernel

theorem jointWitness : ∃ ref : Line, ∀ s d : Bool, ∃ p : Line,
    visible p ref ∧ outcome p = (s,false,false,d,d) ∧
    localReturn p ref 168 ∧ localReturn p ref 426 := by
  refine ⟨paper (base false),?_⟩
  intro s d
  have f : fits (four s d) := by cases s <;> cases d <;> decide +kernel
  exact ⟨paper (four s d),fourVisible s d,fourOutcomes s d,
    dockRead f (by decide) (fourAnswers s d).2.2.1,
    dockRead f (by decide) (fourAnswers s d).2.2.2⟩

private theorem obstruct {p q : Line}
    (a : outcome p = (false,false,false,false,false))
    (b : outcome q = (false,false,false,true,true))
    (h : source p = source q → change p 30 = change q 30) : False := by
  simp only [outcome,Prod.mk.injEq] at a b
  have de := h (a.1.trans b.1.symm)
  have no : false = true := a.2.2.2.1.symm.trans (de.trans b.2.2.2.1)
  cases no

theorem notDetermined : ¬ ∀ p q : Line, visible p q → source p = source q →
    change p 30 = change q 30 := by
  intro h
  exact obstruct (originalOutcomes false false) (originalOutcomes false true)
    (h _ _ (pairVisible false))

private theorem disagree {p q : Line}
    (a : outcome p = (true,true,true,true,true))
    (b : outcome q = (false,true,true,true,false))
    (h : source p = readout p 30 ↔ source q = readout q 30) : False := by
  simp only [outcome,Prod.mk.injEq] at a b
  have de := h.mp (a.1.trans a.2.1.symm)
  have no : false = true := b.1.symm.trans (de.trans b.2.1)
  cases no

theorem notAgreement : ¬ ∀ p q : Line, visible p q →
    (source p = readout p 30 ↔ source q = readout q 30) := by
  intro h
  exact disagree (originalOutcomes true false) (originalOutcomes true true)
    (h _ _ (pairVisible true))

#print axioms exactFlip
#print axioms originalOutcomes
#print axioms fourOutcomes
#print axioms jointWitness
#print axioms notDetermined
#print axioms notAgreement
end InfiniteFilm
