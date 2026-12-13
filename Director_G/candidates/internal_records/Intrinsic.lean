import Std
namespace Intrinsic

-- Indices are externally labeled only for specifying equivariance.
theorem orbitTie {S I : Type} (addr : S → I → Bool)
    (travel rotate : S → S) (shift : I → I)
    (permanent : ∀ x, addr (travel x) = addr x)
    (covariant : ∀ x i, addr (rotate x) (shift i) = addr x i)
    (s : S) (eq : travel s = rotate s) (i : I) :
    addr s (shift i) = addr s i := by
  have e := covariant s i
  rw [← eq,permanent] at e
  exact e

-- For a fixed source orbit, start choices can be spliced at a site if
-- that site's answer depends only on its own memory. If every product
-- start settles to a unique winner, no choice can change the winner.
theorem splice {I M : Type} [DecidableEq I]
    (winner : (I → M) → I) (active : I → M → Prop)
    (locality : ∀ q i, winner q = i ↔ active i (q i))
    (a b : I → M) : winner a = winner b := by
  by_cases h : winner a = winner b
  · exact h
  let c := fun i => if i = winner a then a i else b i
  have left : winner c = winner a := by
    apply (locality _ _).2
    simpa [c] using (locality a (winner a)).1 rfl
  have right : winner c = winner b := by
    apply (locality _ _).2
    simpa [c,Ne.symm h] using (locality b (winner b)).1 rfl
  exact left.symm.trans right

-- Over F2 a half-turn of the smaller ring lifts to the double ring.
-- Let b be the defect A x + B x. If (A+B) maps everything into its
-- kernel and A,B are additive and commute, their squares agree.
theorem doubleLift {S : Type} (plus : S → S → S)
    (cancel : ∀ u v w, plus u w = plus v w → u = v)
    (sym : ∀ u v, plus u v = plus v u)
    (A B : S → S)
    (linA : ∀ x y, A (plus x y) = plus (A x) (A y))
    (linB : ∀ x y, B (plus x y) = plus (B x) (B y))
    (comm : ∀ x, B (A x) = A (B x))
    (fold : ∀ x, A (plus (A x) (B x)) = B (plus (A x) (B x))) (x : S) :
    A (A x) = B (B x) := by
  have h := fold x
  rw [linA,linB,comm,sym (A (B x)) (B (B x))] at h
  exact cancel _ _ _ h

-- These executable witnesses check the complete finite words.
def rot (m x : Nat) : Nat := (2*x) % (2^m) + x / (2^(m-1))
def tick (m : Nat) (s : Nat × Nat) : Nat × Nat := (rot m s.1 ^^^ s.2,s.1)
def turn (m : Nat) (s : Nat × Nat) : Nat × Nat := (rot m s.1,rot m s.2)
def after {S : Type} (f : S → S) (x : S) : Nat → S
 | 0 => x
 | n+1 => f (after f x n)
def witness (m x y t j : Nat) : Bool :=
  let s := (x,y)
  (after (tick m) s t == after (turn m) s j) &&
    (List.range (m-1)).all fun i => after (turn m) s (i+1) != s

theorem small : witness 7 0x69 0x1d 1 3 = true := by decide +kernel
theorem mixed : witness 21 (0x69*16513 ^^^ 3*299593) (0x1d*16513) 5 15 = true := by
  decide +kernel

#print axioms orbitTie
#print axioms splice
#print axioms doubleLift
#print axioms small
#print axioms mixed
end Intrinsic
