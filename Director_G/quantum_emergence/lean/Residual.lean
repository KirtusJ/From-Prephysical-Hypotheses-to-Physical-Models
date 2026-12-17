import Mathlib.Data.List.Basic

namespace Residual

/- Any classification of finite words has a sequential realization.
There is no restriction on the size of the state or on computability.
An action includes any putative recorded outcome that labels a word.
This is recognition, with no mechanism for sampling a next outcome. -/

variable {A Y S : Type*}

def after (v : List A → Y) (h : List A) : List A → Y := fun u => v (h ++ u)
def step (v : List A → Y) (a : A) : List A → Y := fun u => v (a :: u)

theorem start (v : List A → Y) : after v [] = v := rfl

theorem suffix (v : List A → Y) (h u : List A) :
    after v (h ++ u) = after (after v h) u := by
  funext r
  simp only [after,List.append_assoc]

theorem rightCongruence (v : List A → Y) (h g : List A) (he : after v h = after v g)
    (u : List A) : after v (h ++ u) = after v (g ++ u) := by
  rw [suffix, suffix v g, he]

theorem scan (v : List A → Y) (h : List A) : h.foldl step v = after v h := by
  induction h generalizing v with
  | nil => rfl
  | cons a h ih =>
    rw [List.foldl_cons,ih]
    rfl

theorem verdict (v : List A → Y) (h : List A) : h.foldl step v [] = v h := by
  rw [scan]
  simp [after]

theorem lower (v : List A → Y) (tr : S → A → S) (init : S) (test : S → Y)
    (runs : ∀ h : List A, test (h.foldl tr init) = v h)
    (h g : List A) (he : h.foldl tr init = g.foldl tr init) :
    after v h = after v g := by
  funext r
  change v (h ++ r) = v (g ++ r)
  rw [← runs, ← runs (g ++ r), List.foldl_append, List.foldl_append, he]

theorem commute_all (v : List A → Y) (a b : A) :
    (∀ x y : List A, v (x ++ (a :: b :: y)) = v (x ++ (b :: a :: y))) ↔
    (∀ x : List A, step (step (after v x) a) b = step (step (after v x) b) a) := by
  constructor
  · intro h x
    funext y
    exact h x y
  · intro h x y
    exact congrFun (h x) y

def permitted : List Bool → Bool
  | false :: false :: true :: _ => false
  | _ => true

theorem initialPair :
    after permitted [false,true] = after permitted [true,false] := rfl

theorem contextualPair :
    after permitted [false,false,true] ≠ after permitted [false,true,false] := by
  intro eq
  have ne := congrFun eq []
  exact Bool.false_ne_true ne

theorem delayed :
    (∀ a, permitted [false,a] = permitted [true,a]) ∧
    after permitted [false] ≠ after permitted [true] := by
  constructor
  · intro a
    cases a <;> rfl
  · intro eq
    have ne := congrFun eq [false,true]
    exact Bool.false_ne_true ne

#print axioms start
#print axioms suffix
#print axioms rightCongruence
#print axioms scan
#print axioms verdict
#print axioms lower
#print axioms commute_all
#print axioms initialPair
#print axioms contextualPair
#print axioms delayed

end Residual
