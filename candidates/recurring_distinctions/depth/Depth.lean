import Mathlib.GroupTheory.Perm.Cycle.Basic
import Mathlib.Data.Int.Order.Units
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Fin.VecNotation
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FinCases

/- A stress test for R8 · stipulated total ontology candidate v0.1.
   Four comparisons, forward cyclic windows. No feedback ansatz. -/
namespace Depth

abbrev X := Fin 16
abbrev W := Bool × Bool × Bool × Bool
def A (x : X) : X := ![1,0,5,11,15,2,9,14,10,6,8,3,13,12,7,4] x
def B (x : X) : X := ![1,0,10,5,7,3,14,4,11,15,2,8,13,12,6,9] x
def step (j : X → X) (x : X) (b : Bool) : X := if b then j (x+1) else x+1
def walk (j : X → X) (x : X) (p : W) : X :=
  step j (step j (step j (step j x p.1) p.2.1) p.2.2.1) p.2.2.2
def pair (j : X → X) (x : X) : Finset X := {x+1,j (x+1)}
def two (j : X → X) (x : X) := pair j (x+1) ∪ pair j (j (x+1))
def row (j : X → X) (x : X) := two j (x+1) ∪ two j (j (x+1))
def mark (j : X → X) (x : X) : Bool := decide (row j (x+1) = row j (j x+1))
def addr (f : X → Bool) (x : X) : W := (f x, f (x+1), f (x+2), f (x+3))
def a : X → Bool :=
  ![false,false,true,true,false,true,false,false,true,false,true,true,true,true,false,false]
def b : X → Bool :=
  ![false,false,true,false,true,false,false,true,true,false,true,true,true,true,false,false]

set_option maxHeartbeats 40000000
set_option maxRecDepth 8000

theorem pairings : (∀ x, A (A x) = x ∧ A x ≠ x) ∧ (∀ x, B (B x) = x ∧ B x ≠ x) := by
  decide +kernel

theorem distinct : ∀ k : X, ∃ x : X, B (x+k) ≠ A x + k := by
  decide +kernel

theorem reachA : ∀ x y : X, (Finset.univ.filter fun p : W => walk A x p = y).card = 1 := by
  decide +kernel

theorem reachB : ∀ x y : X, (Finset.univ.filter fun p : W => walk B x p = y).card = 1 := by
  decide +kernel

theorem marks : mark A = a ∧ mark B = b := by
  constructor
  · funext x
    revert x
    decide +kernel
  · funext x
    revert x
    decide +kernel

theorem addressesA : Function.Bijective (addr (mark A)) := by
  rw [marks.1]
  constructor
  · unfold Function.Injective
    decide +kernel
  · unfold Function.Surjective
    decide +kernel

theorem addressesB : Function.Bijective (addr (mark B)) := by
  rw [marks.2]
  constructor
  · unfold Function.Injective
    decide +kernel
  · unfold Function.Surjective
    decide +kernel

theorem moreRows :
    (∃ x y z, row A x ≠ row A y ∧ row A x ≠ row A z ∧ row A y ≠ row A z) ∧
    (∃ x y z, row B x ≠ row B y ∧ row B x ≠ row B z ∧ row B y ≠ row B z) := by
  decide +kernel


/- The shift-family obstruction. U is the type of middle contexts.
   Rotate a prefix, interchange the last two places, then toggle. -/
open Equiv Equiv.Perm Finset
variable {U : Type} [Fintype U] [DecidableEq U]
abbrev State (U : Type) := (U × Bool) × Bool

def gate (g : U × Bool → Bool) : Perm (State U) :=
  prodCongrRight fun t => if g t then swap false true else 1

def scatter (p : Perm (U × Bool)) : Perm (State U) :=
  (prodAssoc U Bool Bool).symm.permCongr
    (prodCongrRight fun _ : U => prodComm Bool Bool) *
  prodCongrLeft (fun _ : Bool => p)

def mismatches (g : U × Bool → Bool) : ℕ :=
  (univ.filter fun u => g (u,false) ≠ g (u,true)).card

omit [Fintype U] [DecidableEq U] in
theorem gate_action (g : U × Bool → Bool) (v : U × Bool) (b : Bool) :
    gate g (v,b) = (v,xor b (g v)) := by
  rw [gate,prodCongrRight_apply]
  cases hg : g v <;> cases b <;> rfl

omit [Fintype U] [DecidableEq U] in
theorem scatter_action (p : Perm (U × Bool)) (v : U × Bool) (b : Bool) :
    scatter p (v,b) = (((p v).1,b),(p v).2) := rfl

theorem even_scatter (p : Perm (U × Bool)) (k : ℕ) (hc : Fintype.card U = 2*k) :
    sign (scatter p) = 1 := by
  rw [scatter, sign_mul, sign_permCongr, sign_prodCongrRight, sign_prodCongrLeft,
      prod_const, prod_const, card_univ, card_univ, Fintype.card_bool, hc, pow_mul,
      Int.units_sq, one_pow, Int.units_sq, one_mul]

theorem gate_sign (g : U × Bool → Bool) : sign (gate g) = (-1) ^ mismatches g := by
  rw [gate, sign_prodCongrRight, Fintype.prod_prod_type, mismatches,
      ← Finset.prod_const, Finset.prod_filter]
  apply Finset.prod_congr rfl
  intro u _
  rw [Fintype.prod_bool]
  cases h : g (u,false) <;> cases e : g (u,true) <;>
    simp [h,e, sign_swap (show false ≠ true by decide)]

theorem odd_mismatches (p : Perm (U × Bool)) (g : U × Bool → Bool) (k : ℕ)
    (hc : Fintype.card U = 2*k)
    (cycle : IsCycle (gate g * scatter p))
    (full : (gate g * scatter p).support = univ) :
    mismatches g % 2 = 1 := by
  have h := cycle.sign
  rw [sign_mul, even_scatter p k hc, gate_sign, mul_one, full, card_univ,
      Fintype.card_prod, Fintype.card_bool, Nat.mul_comm _ 2, pow_mul, Int.units_sq,
      one_pow] at h
  by_contra hn
  have hx : mismatches g = 2 * (mismatches g / 2) := by omega
  rw [hx, pow_mul, Int.units_sq, one_pow] at h
  exact (by decide : (1 : ℤˣ) ≠ -1) h

theorem no_balance (p : Perm (U × Bool)) (g : U × Bool → Bool) (k : ℕ)
    (hc : Fintype.card U = 4*k)
    (cycle : IsCycle (gate g * scatter p))
    (full : (gate g * scatter p).support = univ) :
    4 * (univ.filter fun u => g (u,false) = g (u,true)).card ≠ 8 * k := by
  have odd := odd_mismatches p g (2*k) (by omega) cycle full
  unfold mismatches at odd
  have sum := Finset.filter_card_add_filter_neg_card_eq_card
    (s := (univ : Finset U)) (fun u => g (u,false) = g (u,true))
  rw [card_univ] at sum
  change (univ.filter fun u => g (u,false) = g (u,true)).card +
    (univ.filter fun u => g (u,false) ≠ g (u,true)).card = Fintype.card U at sum
  omega

def hit (p : Perm (U × Bool)) (g : U × Bool → Bool) (x : State U) : Bool :=
  decide ((gate g (scatter p x)).2 = (gate g (scatter p (x.1,!x.2))).2)

omit [Fintype U] [DecidableEq U] in
theorem hit_eq (p : Perm (U × Bool)) (g : U × Bool → Bool) (v : U × Bool) (b : Bool) :
    hit p g (v,b) = decide (g ((p v).1,false) = g ((p v).1,true)) := by
  simp only [hit,scatter_action,gate_action]
  cases b <;> cases (p v).2 <;> simp [eq_comm]

theorem no_dictionary (p : Perm (U × Bool)) (g : U × Bool → Bool) (k : ℕ)
    (hc : Fintype.card U = 4*k)
    (cycle : IsCycle (gate g * scatter p))
    (full : (gate g * scatter p).support = univ)
    (c : State U → State U) (tag : ∀ x, (c x).2 = hit p g x) :
    ¬ Function.Bijective c := by
  intro bij
  have right : (∑ x : State U, (if hit p g x then 1 else 0 : ℕ)) = 8*k := by
    calc
      _ = ∑ y : State U, (if y.2 then 1 else 0 : ℕ) :=
        Fintype.sum_equiv (Equiv.ofBijective c bij) _ _ (fun x => by simp [tag])
      _ = 8*k := by
        rw [Fintype.sum_prod_type]
        simp [Fintype.sum_bool, hc]
        omega
  let f (u : U) : ℕ := if g (u,false) = g (u,true) then 1 else 0
  have four : (∑ x : State U, (if hit p g x then 1 else 0 : ℕ)) = 4 * ∑ u, f u := by
    calc
      _ = ∑ v : U × Bool, (f v.1 + f v.1) := by
        rw [Fintype.sum_prod_type]
        apply Fintype.sum_equiv p
        intro x
        rw [Fintype.sum_bool, hit_eq, hit_eq]
        simp only [decide_eq_true_eq, f]
      _ = _ := by
        rw [Fintype.sum_prod_type, Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro u _
        rw [Fintype.sum_bool]
        dsimp
        omega
  rw [four] at right
  apply no_balance p g k hc cycle full
  simpa only [f, ← Finset.sum_filter, Finset.sum_const, smul_eq_mul, mul_one] using right

/- Reconstruction without any bit or feedback representation. -/
variable {Z : Type} (s j : Z → Z)

def go (s : Z → Z) (a : Z) : ℕ → Z
  | 0 => a
  | k+1 => s (go s a k)

def reaches (s j : Z → Z) : ℕ → Z → Z → Prop
  | 0, x, y => x = y
  | k+1, x, y => reaches s j k (s x) y ∨ reaches s j k (j (s x)) y

theorem append_one {k : ℕ} {x y : Z} (path : reaches s j k x y) :
    reaches s j (k+1) x (s y) := by
  induction k generalizing x with
  | zero =>
    change x = y at path
    subst y
    exact Or.inl rfl
  | succ k ih =>
    rw [reaches] at path ⊢
    exact path.imp (fun h => ih h) (fun h => ih h)

theorem extend_path {k : ℕ} {x y : Z} (path : reaches s j k x y) (i : ℕ) :
    reaches s j (k+i) x (go s y i) := by
  induction i with
  | zero => exact path
  | succ i ih => exact append_one s j ih

theorem partial_read (h : ℕ)
    (cover : ∀ x y, reaches s j (h+1) x y)
    (apart : ∀ x y, reaches s j h (s x) y → reaches s j h (j (s x)) y → False)
    (a y : Z) (r : ℕ) (hr : r ≤ h+1) :
    (∀ i < r, reaches s j h (go s a (i+1)) (go s y i)) ↔
      reaches s j (h+1-r) (go s a r) y := by
  induction r with
  | zero =>
    exact ⟨fun _ => cover a y, fun _ i hi => by omega⟩
  | succ r ih =>
    have prev := ih (by omega)
    rw [show h+1-r = h-r+1 by omega, reaches] at prev
    rw [show h+1-(r+1) = h-r by omega]
    constructor
    · intro tests
      rcases prev.mp (fun i hi => tests i (by omega)) with left | right
      · exact left
      · have clash := extend_path s j right r
        rw [show h-r+r = h by omega] at clash
        exact (apart _ _ (tests r (by omega)) clash).elim
    · intro path i hi
      by_cases eq : i = r
      · subst i
        have aux := extend_path s j path r
        rw [show h-r+r = h by omega] at aux
        exact aux
      · exact prev.mpr (Or.inl path) i (by omega)

theorem reconstruct (h : ℕ)
    (cover : ∀ x y, reaches s j (h+1) x y)
    (apart : ∀ x y, reaches s j h (s x) y → reaches s j h (j (s x)) y → False)
    (a y : Z) :
    (∀ i < h+1, reaches s j h (go s a (i+1)) (go s y i)) ↔ go s a (h+1) = y := by
  rw [partial_read s j h cover apart a y (h+1) le_rfl, Nat.sub_self, reaches]

end Depth

#print axioms Depth.pairings
#print axioms Depth.distinct
#print axioms Depth.reachA
#print axioms Depth.reachB
#print axioms Depth.marks
#print axioms Depth.addressesA
#print axioms Depth.addressesB
#print axioms Depth.moreRows
#print axioms Depth.gate_action
#print axioms Depth.scatter_action
#print axioms Depth.even_scatter
#print axioms Depth.gate_sign
#print axioms Depth.odd_mismatches
#print axioms Depth.no_balance
#print axioms Depth.hit_eq
#print axioms Depth.no_dictionary
#print axioms Depth.append_one
#print axioms Depth.extend_path
#print axioms Depth.partial_read
#print axioms Depth.reconstruct
