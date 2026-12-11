import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! G6 candidate ontology — givens and stipulations.
The finite gate-order panel uses four potential local gate-hit patterns. For
an immutable target the doubly positive pattern has zero weight. Independence
is a separate condition. Moving B's gate while keeping A fixed requires the
invariant exposure/response premise in the accompanying argument.
-/
namespace PortGateRace

structure HitLaw where
  neither : ℝ
  onlyA : ℝ
  onlyB : ℝ
  both : ℝ

def aHit (w : HitLaw) := w.onlyA + w.both
def bHit (w : HitLaw) := w.onlyB + w.both

def aFirst (w : HitLaw) : ℝ × ℝ × ℝ := (aHit w, w.onlyB, w.neither)
def bFirst (w : HitLaw) : ℝ × ℝ × ℝ := (w.onlyA, bHit w, w.neither)

theorem orderRecoversOverlap (w : HitLaw) :
    (aFirst w).1-(bFirst w).1=w.both ∧
    (bFirst w).2.1-(aFirst w).2.1=w.both ∧
    (aFirst w).2.2=(bFirst w).2.2 := by
  simp [aFirst,bFirst,aHit,bHit]

theorem immutable (w : HitLaw) (exclusive : w.both=0)
    (unit : w.neither+w.onlyA+w.onlyB+w.both=1) (honest : 0 ≤ w.neither) :
    aFirst w=bFirst w ∧ aHit w+bHit w≤1 := by
  constructor
  · simp [aFirst,bFirst,aHit,bHit,exclusive]
  · unfold aHit bHit
    linarith only [unit,honest,exclusive]

def independent (a b : ℝ) : HitLaw :=
  ⟨(1-a)*(1-b),a*(1-b),(1-a)*b,a*b⟩

theorem independentPanels (a b : ℝ) :
    aFirst (independent a b)=(a, (1-a)*b, (1-a)*(1-b)) ∧
    bFirst (independent a b)=(a*(1-b), b, (1-a)*(1-b)) := by
  simp [aFirst,bFirst,aHit,bHit,independent]
  constructor <;> ring

theorem finiteWitness :
    aFirst (independent (1/2) (3/4))=(1/2,3/8,1/8) ∧
    bFirst (independent (1/2) (3/4))=(1/8,3/4,1/8) := by
  norm_num [independent,aFirst,bFirst,aHit,bHit]

/-- Joint law on eight equiprobable time-quantile bins per station. Entries
    are given in units of 1/128. Inside each bin use constant density. -/
def bump (i j : Nat) : Int :=
  if i==0 && j==4 || i==1 && j==5 then 1
  else if i==0 && j==5 || i==1 && j==4 then -1 else 0

def entry (altered : Bool) (i j : Nat) : Int := 2 + (if altered then bump i j else 0)

def row (alt : Bool) (i : Nat) : Int := ((List.range 8).map (entry alt i)).sum
def col (alt : Bool) (j : Nat) : Int := ((List.range 8).map fun i => entry alt i j).sum
def aWinsAtBin (alt : Bool) (i : Nat) : Int :=
  (((List.range 8).filter (fun j => i<j)).map (entry alt i)).sum
def bWinsAtBin (alt : Bool) (j : Nat) : Int :=
  (((List.range 8).filter (fun i => j<i)).map fun i => entry alt i j).sum

theorem hiddenCorrelation :
    (∀ i j : Fin 8, 0 < entry true i j) ∧
    (∀ i : Fin 8, row true i=16 ∧ col true i=16 ∧
        aWinsAtBin true i=aWinsAtBin false i ∧ bWinsAtBin true i=bWinsAtBin false i ∧
        entry true i i=entry false i i) := by decide

def earlyRectangle (alt : Bool) : Int := ((List.range 5).map (entry alt 0)).sum

theorem unequalGates : earlyRectangle false=10 ∧ earlyRectangle true=11 := by decide

#print axioms orderRecoversOverlap
#print axioms immutable
#print axioms independentPanels
#print axioms hiddenCorrelation
#print axioms unequalGates
end PortGateRace
