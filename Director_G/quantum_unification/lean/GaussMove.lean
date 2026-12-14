import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Fintype.Card

/- Finite Gaussian mixer arithmetic. G is a Gaussian integer represented by its
   two signed counts. Multiplication by the denominator 1+i is lift. -/
namespace Routes
set_option maxHeartbeats 500000

@[ext] structure G where
  a : ℤ
  b : ℤ
  deriving DecidableEq

def wt (z : G) : ℤ := z.a^2 + z.b^2
def lift (z : G) : G := ⟨z.a-z.b,z.a+z.b⟩
def divG (z : G) : G := ⟨(z.a+z.b)/2,(z.b-z.a)/2⟩
def rot (z : G) : G := ⟨-z.b,z.a⟩
def oddG (z : G) : Prop := z.a % 2 ≠ z.b % 2
def onceG (z : G) : Prop := z.a % 2 = 1 ∧ z.b % 2 = 1
def twiceG (z : G) : Prop := z.a % 2 = 0 ∧ z.b % 2 = 0

theorem lift_wt (z : G) : wt (lift z) = 2 * wt z := by
  unfold wt lift
  dsimp
  ring

theorem wt_nonneg (z : G) : 0 ≤ wt z := by unfold wt; positivity

theorem squareParity (a : ℤ) : (a^2) % 4 = a % 2 := by
  have h : a % 2 = 0 ∨ a % 2 = 1 := by omega
  rcases h with h|h
  · have e : a^2 = 4*((a/2)^2) := by
      calc a^2 = (2*(a/2))^2 := congrArg (fun x : ℤ => x^2) (by omega)
           _ = _ := by ring
    omega
  · have e : a^2 = 4*((a/2)^2+a/2)+1 := by
      calc a^2 = (2*(a/2)+1)^2 := congrArg (fun x : ℤ => x^2) (by omega)
           _ = _ := by ring
    omega

theorem parity (z : G) :
    ((wt z) % 4 = 1 ↔ oddG z) ∧
    ((wt z) % 4 = 2 ↔ onceG z) ∧
    ((wt z) % 4 = 0 ↔ twiceG z) := by
  unfold wt oddG onceG twiceG
  have A := squareParity z.a
  have B := squareParity z.b
  omega

theorem notOdd (z : G) : ¬oddG z ↔ onceG z ∨ twiceG z := by
  unfold oddG onceG twiceG; omega

theorem descend {z : G} (h : ¬ oddG z) : lift (divG z) = z := by
  unfold oddG at h
  ext <;> simp only [lift, divG] <;> omega

theorem notOddLift (z : G) : ¬ oddG (lift z) := by
  unfold oddG lift; dsimp; omega

theorem oddQuot {z : G} (h : onceG z) : oddG (divG z) := by
  unfold onceG at h
  unfold oddG divG; dsimp; omega

theorem twiceLift {z : G} (h : ¬ oddG z) : twiceG (lift z) := by
  unfold oddG at h
  unfold twiceG lift; dsimp; omega

def pair (x y u v : G) : Prop :=
  ∃ t : G, (t=y ∨ t=rot y) ∧ lift u = ⟨x.a+t.a,x.b+t.b⟩ ∧
    lift v = ⟨x.a-t.a,x.b-t.b⟩

theorem pair_wt {x y u v : G} (h : pair x y u v) : wt u + wt v = wt x + wt y := by
  rcases h with ⟨t, ht, hu, hv⟩
  have U := lift_wt u
  have V := lift_wt v
  rw [hu] at U
  rw [hv] at V
  rcases ht with ht|ht <;> subst t <;> simp only [wt,rot] at * <;> linarith

theorem align {x y : G} (a : oddG x) (b : oddG y) :
    ∃ u v, pair x y u v ∧ ¬oddG u ∧ ¬oddG v := by
  unfold oddG at a b
  have h : ∃ t : G, (t=y ∨ t=rot y) ∧
      x.a % 2 = t.a % 2 ∧ x.b % 2 = t.b % 2 := by
    by_cases e : x.a % 2 = y.a % 2
    · exact ⟨y, Or.inl rfl, e, by omega⟩
    · exact ⟨rot y, Or.inr rfl, by simp only [rot]; omega, by simp only [rot]; omega⟩
  rcases h with ⟨t,ht,h1,h2⟩
  refine ⟨divG ⟨x.a+t.a,x.b+t.b⟩,divG ⟨x.a-t.a,x.b-t.b⟩,⟨t,ht,?_,?_⟩,?_,?_⟩
  · apply descend; simp only [oddG]; omega
  · apply descend; simp only [oddG]; omega
  · simp only [oddG, divG]; omega
  · simp only [oddG, divG]; omega

theorem lift_pair {x y u v : G} (h : pair x y u v) :
    pair (lift x) (lift y) (lift u) (lift v) := by
  rcases h with ⟨t,ht,h1,h2⟩
  refine ⟨lift t,?_,?_,?_⟩
  · rcases ht with ht|ht
    · exact Or.inl (congrArg lift ht)
    · subst t
      right
      ext <;> simp only [lift,rot] <;> ring
  · rw [h1]; ext <;> simp only [lift] <;> ring
  · rw [h2]; ext <;> simp only [lift] <;> ring

theorem alignOnce {x y : G} (a : onceG x) (b : onceG y) :
    ∃ u v, pair x y u v ∧ twiceG u ∧ twiceG v := by
  rcases align (oddQuot a) (oddQuot b) with ⟨u,v,h,hu,hv⟩
  have H := lift_pair h
  rw [descend ((notOdd x).mpr (Or.inl a)), descend ((notOdd y).mpr (Or.inl b))] at H
  exact ⟨_,_,H,twiceLift hu,twiceLift hv⟩

theorem mismatch {x y : G} (a : onceG x) (b : twiceG y) :
    ∃ u v, pair x y u v ∧ oddG u ∧ oddG v := by
  unfold onceG at a
  unfold twiceG at b
  refine ⟨divG ⟨x.a+y.a,x.b+y.b⟩,divG ⟨x.a-y.a,x.b-y.b⟩,⟨y,Or.inl rfl,?_,?_⟩,?_,?_⟩
  · apply descend; simp only [oddG]; omega
  · apply descend; simp only [oddG]; omega
  · apply oddQuot; simp only [onceG]; omega
  · apply oddQuot; simp only [onceG]; omega

#print axioms parity
#print axioms descend
#print axioms pair_wt
#print axioms align
#print axioms alignOnce
#print axioms mismatch
end Routes
