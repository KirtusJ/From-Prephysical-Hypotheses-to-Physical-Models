import Std
namespace EighthResidue

-- a + 3*b encodes a + b*i, where i²=-1 over F3.
abbrev F := Fin 9
def pack (a b : Nat) : F := Fin.ofNat' 9 ((a%3)+3*(b%3))
def plus (x y : F) : F := pack (x.val%3+y.val%3) (x.val/3+y.val/3)
def times (x y : F) : F :=
  let a := x.val%3
  let b := x.val/3
  let c := y.val%3
  let d := y.val/3
  pack (a*c+2*b*d) (a*d+b*c)
def power (x : F) : Nat → F
  | 0 => 1
  | n+1 => times (power x n) x
-- t=1+i (code 4) and its inverse correspond to ζ and ζ⁻¹.
def root (conj : Bool) : F := if conj then power 4 7 else 4
def phase (conj : Bool) (k : Nat) := power (root conj) (k%8)
def codes : List (List Nat) := [[1,1,2],[1,1,2],[1,2,0]]
def v (i : Fin 3) : F := if i.val==2 then 2 else 1
def scaledB (conj : Bool) (m : Nat) (i j : Fin 3) : F :=
  ([0,1,2] : List Nat).foldl (fun sum h =>
    let w := ([1,2,3] : List Nat)[h]!
    let c := (w*codes[h]![i.val]!*codes[h]![j.val]!)%3
    plus sum (times (pack c 0) (phase conj (m*([0,3,2] : List Nat)[h]!)))) 0
def factor (c : Bool) (m : Fin 7) := plus 1 (times 2 (phase c (3*(m.val+1))))
def bridge (c : Bool) (n : Fin 7) :=
  plus (plus 1 (phase c (2*(n.val+1)))) (phase c (n.val+1))

set_option maxRecDepth 12000
set_option maxHeartbeats 10000000
theorem rank_one : ∀ c : Bool, ∀ m : Fin 7, ∀ i j : Fin 3,
    scaledB c (m.val+1) i j = times (factor c m) (times (v i) (v j)) := by decide
theorem factors_nonzero : ∀ c : Bool, ∀ k : Fin 7,
    factor c k ≠ 0 ∧ bridge c k ≠ 0 := by decide
theorem no_zero_products : ∀ a b : F, a ≠ 0 → b ≠ 0 → times a b ≠ 0 := by decide
def residue (c : Bool) (first : Fin 7) : List (Fin 7 × Fin 7) → F
  | [] => factor c first
  | (n,m)::rest => times (factor c m) (times (bridge c n) (residue c first rest))
theorem all_words (c : Bool) (first : Fin 7) (rest : List (Fin 7 × Fin 7)) :
    residue c first rest ≠ 0 := by
  induction rest with
  | nil => exact (factors_nonzero c first).1
  | cons p rest ih =>
    rcases p with ⟨n,m⟩
    exact no_zero_products _ _ (factors_nonzero c m).1
      (no_zero_products _ _ (factors_nonzero c n).2 ih)
#print axioms rank_one
#print axioms all_words
end EighthResidue
