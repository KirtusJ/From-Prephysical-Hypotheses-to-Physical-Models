import Streams

namespace StreamRims
open Streams

def blocks (x : Field) : Nat → Field
  | 0 => x
  | n+1 => three (blocks x n)

def blank (v : Field) := ∀ i, (v i).1=false
def sparseNext (v : Field) := ∀ i, (v i).2=true → (v (i+1)).2=false

theorem phase (r l : Signal) (n : Nat) :
    blocks (code r l) n = offset (-2*(n:Int)) (code r (offset n l)) := by
  have zero {α : Type} (u : Int → α) : offset 0 u = u := by
    funext i; simp [offset]
  induction n with
  | zero => simp [blocks,zero]
  | succ n ih =>
    rewrite [blocks,ih,three_slide,progress]
    have a : offset 1 (offset n l) = offset ((n+1:Nat):Int) l := by
      funext i
      simp only [offset,show (n:Int)+(1+i)=((n+1:Nat):Int)+i by omega]
    rewrite [a]
    funext i
    simp only [offset,show -2+(-2*(n:Int)+i)= -2*((n+1:Nat):Int)+i by omega]

theorem aligned (r l : Signal) :
    blank (code r l) ↔ ∀ i, l i = !(r i) := by
  constructor
  · intro h i
    have b := h (4*i)
    simp only [code,show 4*i%4=0 by omega,show 4*i/4=i by omega,if_true,center] at b
    cases a : r i <;> cases c : l i <;> simp_all
  · intro h i
    simp only [code,h]
    split
    · simp [center]
    · split
      · rfl
      · split <;> rfl

theorem blank_phase (r l : Signal) (n : Nat) :
    blank (blocks (code r l) n) ↔ ∀ i, l ((n:Int)+i) = !(r i) := by
  rw [phase,← show (∀ i, offset n l i = !(r i)) ↔ ∀ i, l ((n:Int)+i) = !(r i) from Iff.rfl,
    ← aligned]
  constructor
  · intro h i
    have q := h (i+2*(n:Int))
    simp only [offset,show -2*(n:Int)+(i+2*(n:Int))=i by omega] at q
    exact q
  · intro h i
    exact h _

theorem twoRims (r l : Signal) (n : Nat) :
    (blank (code r l) ∧ blank (blocks (code r l) n)) ↔
    (∀ i, l i = !(r i)) ∧ (∀ i, r ((n:Int)+i) = r i) := by
  rw [aligned,blank_phase]
  constructor
  · rintro ⟨a,b⟩
    refine ⟨a,fun i => ?_⟩
    have q := b i
    rw [a] at q
    simpa using q
  · rintro ⟨a,b⟩
    exact ⟨a,fun i => by rw [a,b]⟩

theorem read (r l : Signal) (n : Nat) (j : Int) (h : blank (code r l)) :
    (blocks (code r l) n (4*j+2*(n:Int))).1 = xor (r j) (r ((n:Int)+j)) := by
  rw [phase]
  have a := (aligned r l).mp h
  simp only [offset,show -2*(n:Int)+(4*j+2*(n:Int))=4*j by omega,code,
    show 4*j%4=0 by omega,show 4*j/4=j by omega,if_true,center,a]
  cases r j <;> cases r ((n:Int)+j) <;> rfl

-- At any aligned zero row at least one of two neighboring pairs is occupied.
theorem incompatible (r l : Signal) (h : blank (code r l)) : ¬ sparseNext (code r l) := by
  intro q
  have a := (aligned r l).mp h 0
  have b : r 0=true → true=false := q 1
  have z := q (-2)
  have cent : (code r l (-2)).2=true := by
    simp only [code,show (-2:Int)%4=2 by decide]; rfl
  have pos : (code r l (-2+1)).2=l 0 := by
    have y := congrArg Prod.snd (decode r l 0)
    exact y
  have e : l 0=false := pos.symm.trans (z cent)
  cases f : r 0
  · rw [f] at a
    exact Bool.false_ne_true (e.symm.trans a)
  · exact Bool.false_ne_true (b f).symm

theorem unavoidable (r l : Signal) (n : Nat) :
    ¬ blank (tick (blocks (code r l) n)) ∧
    ¬ blank (tick (tick (blocks (code r l) n))) := by
  rw [phase]
  constructor
  · intro h
    have b := h (2*(n:Int)+2)
    rewrite [slide] at b
    change (tick (code r (offset n l)) (-2*(n:Int)+(2*(n:Int)+2))).1=false at b
    rw [show -2*(n:Int)+(2*(n:Int)+2)=2 by omega] at b
    exact Bool.false_ne_true b.symm
  · intro h
    have b := h (2*(n:Int))
    rewrite [slide,slide] at b
    change (tick (tick (code r (offset n l))) (-2*(n:Int)+2*(n:Int))).1=false at b
    rw [show -2*(n:Int)+2*(n:Int)=0 by omega] at b
    have test : ∀ a b : Bool, (localStep (side b) (center a b) (side a)).2 = true := by decide
    have yes : (tick (tick (code r (offset n l))) 0).1=true := test (r 0) (l n)
    exact Bool.false_ne_true (b.symm.trans yes)

#print axioms phase
#print axioms twoRims
#print axioms read
#print axioms incompatible
#print axioms unavoidable

end StreamRims
