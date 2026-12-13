import Std
namespace S3Trine
abbrev G := Fin 6
-- 3b+k encodes s^b r^k; s r s=r⁻¹.
def encode (b k : Nat) : G := Fin.ofNat' 6 (3*(b%2)+(k%3))
def mul (x y : G) : G :=
  encode (x.val/3+y.val/3)
    ((if y.val<3 then x.val%3 else 3-x.val%3)+y.val%3)
def inv (x : G) : G := if x.val<3 then encode 0 (3-x.val) else x
-- E represents a+bω, where ω²=-1-ω. All matrix entries below omit
-- the common 1/√3 Fourier normalization until the Gram calculation.
structure E where
  a : Int
  b : Int
deriving DecidableEq, Inhabited, Repr
def zero : E := ⟨0,0⟩
def one : E := ⟨1,0⟩
def plus (x y : E) : E := ⟨x.a+y.a,x.b+y.b⟩
def times (x y : E) : E := ⟨x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a-x.b*y.b⟩
def bar (x : E) : E := ⟨x.a-x.b,-x.b⟩
def norm (x : E) := x.a*x.a-x.a*x.b+x.b*x.b
def root (k : Nat) : E := [one,⟨0,1⟩,⟨-1,-1⟩][k%3]!
def block (x : G) := x.val/3
def freq (x : G) := x.val%3
def t (j : Fin 2) := if j.val=0 then 1 else 2
def color (i j : Fin 2) := encode (i.val+j.val) (t j)
-- Two missing color columns are blockwise zero frequencies.
def dilation (row col : G) : E :=
  if block row = block col then root (2*freq row*freq col) else zero
def sum6 (f : G → E) := ((List.finRange 6).map f).foldr plus zero
theorem unitary_columns : ∀ x y : G,
    sum6 (fun row => times (bar (dilation row x)) (dilation row y)) =
      (if x=y then ⟨3,0⟩ else zero) := by decide
theorem unitary_rows : ∀ x y : G,
    sum6 (fun col => times (dilation x col) (bar (dilation y col))) =
      (if x=y then ⟨3,0⟩ else zero) := by decide
theorem physical_columns : ∀ i j k l : Fin 2,
    color i j = color k l ↔ i=k ∧ j=l := by decide
theorem missing : ∀ c : G, (((List.finRange 2).any (fun i => (List.finRange 2).any (fun j => color i j == c))) = true ↔ freq c ≠ 0) := by decide
def frame (h g : G) := mul (mul h g) (inv h)
def moveIndex (h : G) (i : Fin 2) : Fin 2 := Fin.ofNat' 2 (i.val+block h)
def framePhase (h : G) (i j : Fin 2) := root (freq h*(t i+2*t j))
theorem color_covariance : ∀ h g : G, ∀ i j : Fin 2,
    times (framePhase h i j)
      (dilation (frame h g) (color (moveIndex h i) (moveIndex h j))) =
      dilation g (color i j) := by decide
theorem singlets_fixed : ∀ h g : G, ∀ b : Fin 2,
    dilation (frame h g) (encode b.val 0) = dilation g (encode b.val 0) := by decide
-- vec ρ(g) has components at |b XOR j,j⟩ with phase ω^(t_j k).
-- Dropping initial 1/√2 and final 1/√3 gives integer norm² = 6 p.
def term (g row : G) (j : Fin 2) :=
  times (root (t j*freq g)) (dilation row (color (moveIndex g j) j))
def amplitude (g row : G) := plus (term g row 0) (term g row 1)
theorem output_distribution : ∀ g row : G, norm (amplitude g row) =
    (if g=row then 4 else if block g=block row then 1 else 0) := by decide
#print axioms unitary_columns
#print axioms color_covariance
#print axioms output_distribution
end S3Trine
