import Std
namespace S3Loops
abbrev G := Fin 6
-- 3b+k encodes s^b r^k; s r s=r⁻¹.
def encode (b k : Nat) : G := Fin.ofNat' 6 (3*(b%2)+(k%3))
def mul (x y : G) : G :=
  encode (x.val/3+y.val/3)
    ((if y.val<3 then x.val%3 else 3-x.val%3)+y.val%3)
def inv (x : G) : G := if x.val<3 then encode 0 (3-x.val) else x
def chi (x : G) : Int := if x.val==0 then 2 else if x.val<3 then -1 else 0
def pairRead (x y : G) : Int := chi (mul (inv x) y)
def triRead (x y z : G) : Int := chi (mul (mul x y) z)
def act (h : G) (back : Bool) (x : G) : G :=
  mul (mul h (if back then inv x else x)) (inv h)
def refl (x : G) := decide (3 ≤ x.val)
def rot (x : G) := decide (0 < x.val ∧ x.val < 3)

-- Greedy matching on each parity set needs only the equality relation.
theorem pair_classes : ∀ x y : G, pairRead x y =
    (if x==y then 2 else if refl x == refl y then -1 else 0) := by decide

def perms : List (List (Fin 3)) :=
  [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]]
def perm (p : Fin 6) (i : Fin 3) := perms[p.val]![i.val]!
-- Codes 0..2 mark observed labels, 3 means absent.
def agrees (given : Fin 4) (x : Fin 3) := given.val==3 || given.val==x.val
theorem complete_partial : ∀ a b c : Fin 4,
    (a ≠ 3 → a ≠ b ∧ a ≠ c) → (b ≠ 3 → b ≠ c) →
    (List.finRange 6).any (fun p =>
      agrees a (perm p 0) && agrees b (perm p 1) && agrees c (perm p 2)) = true := by decide
def table (p : Fin 6) (swap : Bool) (x : G) : G :=
  if x.val<3 then (if swap then inv x else x)
  else encode 1 (perm p (Fin.ofNat' 3 x.val)).val

set_option maxRecDepth 10000
set_option maxHeartbeats 10000000
theorem table_realised : ∀ p : Fin 6, ∀ swap : Bool,
    (List.finRange 6).any (fun h => [true,false].any (fun back => (List.finRange 6).all (fun x => table p swap x == act h back x))) = true := by decide

theorem orbit_invariant : ∀ h : G, ∀ back : Bool, ∀ x y : G,
    chi (act h back x)=chi x ∧ pairRead (act h back x) (act h back y)=pairRead x y := by decide

theorem conjugated_triple : ∀ h a b c : G,
    triRead (act h false a) (act h false b) (act h false c) = triRead a b c := by decide
-- If the observed tuple contains at most one reflection, choose that
-- reflection as the conjugator (any reflection if none is present).
theorem one_reflection : ∀ h x : G, refl h = true → (refl x = false ∨ x=h) →
    act h false x = inv x := by decide
theorem only_reflections : ∀ x : G, rot x = false → inv x = x := by decide
theorem triple_flips : ∀ a b t : G, refl a = true → refl b = true → a ≠ b → rot t = true →
    triRead a b t ≠ triRead (inv a) (inv b) (inv t) := by decide

-- Any pair and its inverses are actually conjugate at both coordinates.
theorem two_labels : ∀ x y : G, (List.finRange 6).any (fun h => act h false x==inv x && act h false y==inv y) = true := by decide

-- Explicit smallest witness (s,sr,r) where inversion survives the pair data.
theorem example_missing : (∀ h : G, ¬ (act h false 3=3 ∧ act h false 4=4 ∧ act h false 1=2))
    ∧ triRead 3 4 1 = -1 ∧ triRead 3 4 2 = 2 := by decide
#print axioms complete_partial
#print axioms table_realised
#print axioms triple_flips
#print axioms example_missing
end S3Loops
