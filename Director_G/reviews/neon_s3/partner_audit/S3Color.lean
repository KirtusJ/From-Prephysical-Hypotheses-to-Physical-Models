import Std
namespace S3Color
abbrev G := Fin 6
-- 3b+k encodes s^b r^k; s r s=r⁻¹.
def encode (b k : Nat) : G := Fin.ofNat' 6 (3*(b%2)+(k%3))
def mul (x y : G) : G :=
  encode (x.val/3+y.val/3)
    ((if y.val<3 then x.val%3 else 3-x.val%3)+y.val%3)
def inv (x : G) : G := if x.val<3 then encode 0 (3-x.val) else x
def chi (x : G) : Int := if x.val==0 then 2 else if x.val<3 then -1 else 0
-- A code (a,b,c,d) represents a I + b √3 J + c K + d √3 KJ,
-- J rotates the real plane by π/2, K=diag(1,-1). group entries have scale 2.
structure Op where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq, Repr, Inhabited
def prod (x y : Op) : Op :=
  ⟨x.a*y.a-3*x.b*y.b+x.c*y.c+3*x.d*y.d,
   x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,
   x.a*y.c+3*x.b*y.d+x.c*y.a-3*x.d*y.b,
   x.a*y.d-x.b*y.c+x.c*y.b+x.d*y.a⟩
def twice (x : Op) : Op := ⟨2*x.a,2*x.b,2*x.c,2*x.d⟩
def R (g : G) : Op :=
  [⟨2,0,0,0⟩,⟨-1,1,0,0⟩,⟨-1,-1,0,0⟩,
   ⟨0,0,2,0⟩,⟨0,0,-1,1⟩,⟨0,0,-1,-1⟩][g.val]!
def adj (x : Op) : Op := ⟨x.a,-x.b,x.c,x.d⟩
theorem valid_rep : ∀ g h : G, prod (R g) (R h) = twice (R (mul g h)) := by decide
theorem orthogonal : ∀ g : G, adj (R g) = R (inv g) ∧
    prod (adj (R g)) (R g) = ⟨4,0,0,0⟩ := by decide
def pI (x : Op) : Op := ⟨x.a,0,0,0⟩
def pJ (x : Op) : Op := ⟨0,x.b,0,0⟩
def pK (x : Op) : Op := ⟨0,0,x.c,x.d⟩
def conj4 (g : G) (x : Op) := prod (prod (R g) x) (R (inv g))
def standardBasis (k : Fin 4) : Op :=
 [⟨1,0,0,0⟩,⟨0,1,0,0⟩,⟨0,0,1,0⟩,⟨0,0,0,1⟩][k.val]!
-- Operators on each side are linear; equality on all four basis vectors suffices.
theorem invariant_projectors : ∀ g : G, ∀ i : Fin 4,
  pI (conj4 g (standardBasis i)) = conj4 g (pI (standardBasis i)) ∧
  pJ (conj4 g (standardBasis i)) = conj4 g (pJ (standardBasis i)) ∧
  pK (conj4 g (standardBasis i)) = conj4 g (pK (standardBasis i)) := by decide
-- trace(X^T Y)/2. The squared lengths of I,J,K,KJ are all one.
def dot (x y : Op) : Int := x.a*y.a + 3*x.b*y.b+x.c*y.c+3*x.d*y.d
def weights (x : Op) := (dot (pI x) (pI x), dot (pJ x) (pJ x), dot (pK x) (pK x))
theorem orthonormal_columns : ∀ g : G, dot (R g) (R g) = 4 := by decide
theorem four_probabilities : ∀ g : G, weights (R g) =
    (if g.val = 0 then (4,0,0) else if g.val < 3 then (1,3,0) else (0,0,4)) := by decide
theorem rotation_overlap : ∀ g : G, g.val=1 ∨ g.val=2 → dot (R 0) (R g) = -2 := by decide
#print axioms invariant_projectors
#print axioms four_probabilities
end S3Color

namespace S3Color
def sign (g : G) : Int := if g.val < 3 then 1 else -1
-- The two-use representation contains the trivial, sign, and standard sectors.
theorem tensor_square : ∀ g : G, chi g * chi g = 1 + sign g + chi g := by decide
-- For sector probabilities 1/6, 1/6, 4/6 the probe overlap is regular character / 6.
theorem two_use_kernel : ∀ g h : G,
    let x := mul (inv g) h
    1 + sign x + 2 * chi x = (if g = h then 6 else 0) := by decide
end S3Color
namespace S3Color
-- R is twice the physical operator. A cycle plus its adjoint equals minus identity
-- in physical units. Every normalized probe therefore has overlap real part -1/2.
theorem fixed_real_overlap : ∀ g : G, 0 < g.val → g.val < 3 →
    let x := R g
    let y := adj x
    (Op.mk (x.a+y.a) (x.b+y.b) (x.c+y.c) (x.d+y.d)) = ⟨-2,0,0,0⟩ := by decide
end S3Color
