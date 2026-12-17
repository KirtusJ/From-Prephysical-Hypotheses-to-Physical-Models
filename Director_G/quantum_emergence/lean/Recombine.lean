import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean

namespace Recombine

/- The score, two ways of grouping records and the universal identity
   are assumptions. A tag need not initially be an involution.
   Nothing here assumes a reversal of additive elements. -/

section One
variable {A : Type*} [AddCommMonoid A] (f : A → ℝ) (s : A →+ A)

def Balance : Prop := ∀ x y : A, f (x+y) + f (x+s y) = 2 * (f x + f y)

noncomputable def defect (x y : A) := f (x+y) - f x - f y
noncomputable def linearPart (x : A) := f (x + s x) / 2
noncomputable def squarePart (x : A) := defect f x x / 2

theorem symmDef (x y : A) : defect f x y = defect f y x := by
  simp only [defect,add_comm y x]
  ring

variable (h : Balance f s)
include h

theorem atZero : f 0 = 0 := by
  have e := h 0 0
  simp only [map_zero,zero_add] at e
  linarith

theorem tag (x : A) : f (s x) = f x := by
  have e := h 0 x
  simp only [zero_add] at e
  linarith [atZero f s h]

theorem twice (x y : A) : f (x + s (s y)) = f (x+y) := by
  linarith [tag f s h y, h x y, h x (s y)]

theorem paired (x y : A) : f (x+(y+s y)) = f x + f (y+s y) := by
  have e := h x (y+s y)
  have aux : f (x+s (y+s y)) = f (x+(y+s y)) := by
    rw [map_add, ← add_assoc, twice f s h, add_assoc, add_comm (s y)]
  rw [aux] at e
  linarith

theorem linAdd (x y : A) :
    linearPart f s (x+y) = linearPart f s x + linearPart f s y := by
  simp only [linearPart,map_add]
  rw [add_add_add_comm x y (s x) (s y), paired f s h]
  ring

theorem flipDef (x y : A) : defect f x (s y) = -defect f x y := by
  unfold defect
  linarith [h x y,tag f s h y]

theorem crossDef (x y : A) : defect f (s x) y = -defect f x y := by
  rw [symmDef,flipDef f s h,symmDef f y x]

theorem defectMean (x y z : A) :
    defect f (x+y) z + defect f (x+s y) z = 2 * defect f x z := by
  simp only [defect, add_right_comm x y z, add_right_comm x (s y) z]
  linarith [h (x+z) y,h x y]

theorem defectLeft (x y z : A) :
    defect f (x+y) z = defect f x z + defect f y z := by
  have et : defect f (y+s x) z = -defect f (x+s y) z := by
    have h1 := crossDef f s h (y+s x) z
    rw [map_add] at h1
    have h2 : defect f (s y + s (s x)) z = defect f (x+s y) z := by
      simp only [defect,add_right_comm (s y) (s (s x)) z,twice f s h,add_comm x (s y),
        add_right_comm (s y) z x]
    rw [h2] at h1
    linarith
  have e := defectMean f s h y x z
  rw [add_comm y x,et] at e
  linarith [defectMean f s h x y z]

theorem defectRight (x y z : A) :
    defect f x (y+z) = defect f x y + defect f x z := by
  rw [symmDef,defectLeft f s h,symmDef f y x,symmDef f z x]

theorem split (x : A) : f x = linearPart f s x + squarePart f x := by
  simp only [linearPart,squarePart,defect]
  linarith [h x x]

theorem crossScale (n : ℕ) (x y : A) :
    defect f (n • x) y = n * defect f x y := by
  induction n with
  | zero => simp [defect, atZero f s h]
  | succ n ih =>
    rw [succ_nsmul,defectLeft f s h,ih,Nat.cast_succ]
    ring

theorem repeatScore (n : ℕ) (x : A) :
    f (n • x) = (n:ℝ) * linearPart f s x + (n:ℝ)^2 * squarePart f x := by
  have l : linearPart f s (n • x) = (n:ℝ)*linearPart f s x := by
    induction n with
    | zero => simp [linearPart,atZero f s h]
    | succ n ih =>
      rw [succ_nsmul,linAdd f s h,ih,Nat.cast_succ]
      ring
  rw [split f s h (n • x),l]
  simp only [squarePart]
  rw [crossScale f s h,symmDef f x (n • x),crossScale f s h]
  ring

theorem positiveSquare (hf : ∀ x, 0 ≤ f x) (x : A) : 0 ≤ squarePart f x := by
  by_contra! e
  obtain ⟨n,hn⟩ := exists_nat_gt (linearPart f s x / (-squarePart f x))
  have v := (div_lt_iff₀ (neg_pos.mpr e)).mp hn
  have l : 0 ≤ linearPart f s x := div_nonneg (hf _) (by norm_num)
  have np : (0:ℝ) < n := lt_of_le_of_lt (div_nonneg l (neg_pos.mpr e).le) hn
  have p := hf (n • x)
  rw [repeatScore f s h] at p
  nlinarith [mul_lt_mul_of_pos_left v np]

end One

section Scalar
variable {S : Type*} [Semiring S] (F : S → ℝ) (r : S)

def shift : S →+ S where
  toFun y := r*y
  map_zero' := mul_zero r
  map_add' := mul_add r

def Pooled := ∀ x y, F (x+y) = F x + F y

def Dark := ∀ x y, F (x+(y+r*y)) = F x

variable (h : Balance F (shift r)) (hm : ∀ x y, F (x*y) = F x * F y)
include h hm

theorem twoCases : Pooled F ∨ Dark F r := by
  have e (x y : S) : F (x+(1+r)*y) = F x + F ((1+r)*y) := by
    simpa only [add_mul,one_mul,shift,AddMonoidHom.coe_mk,ZeroHom.coe_mk] using paired F (shift r) h x y
  by_cases a : F (1+r) = 0
  · right
    intro x y
    have k := e x y
    rw [hm,a,zero_mul,add_zero,add_mul,one_mul] at k
    exact k
  · left
    intro x y
    apply mul_left_cancel₀ a
    rw [← hm,mul_add (1+r) x y,e,hm,hm,mul_add]

omit hm in
theorem contrast (d : Dark F r) (x : S) : F (x+x) = 4*F x := by
  have e := h x x
  change F (x+x) + F (x+r*x) = _ at e
  have z := d 0 x
  rw [zero_add,atZero F (shift r) h] at z
  linarith

theorem unitTest (hn : F 1 = 1) :
    (Pooled F ∧ F (1+1)=2 ∧ F (1+r)=2) ∨
    (Dark F r ∧ F (1+1)=4 ∧ F (1+r)=0) := by
  have e := h 1 1
  change F (1+1) + F (1+r*1) = _ at e
  rw [mul_one,hn] at e
  rcases twoCases F r h hm with p|d
  · left
    have e2 := p 1 1
    exact ⟨p, by linarith, by linarith⟩
  · right
    have e2 := contrast F r h d 1
    exact ⟨d, by linarith, by linarith⟩

end Scalar

#print axioms symmDef
#print axioms atZero
#print axioms tag
#print axioms twice
#print axioms paired
#print axioms linAdd
#print axioms flipDef
#print axioms crossDef
#print axioms defectMean
#print axioms defectLeft
#print axioms defectRight
#print axioms split
#print axioms crossScale
#print axioms repeatScore
#print axioms positiveSquare
#print axioms twoCases
#print axioms contrast
#print axioms unitTest

end Recombine
