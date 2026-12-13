import Std
namespace WilsonPanel
abbrev M := List Nat
def mul (n : Nat) (a b : M) : M :=
  (List.range (n*n)).map fun t =>
    ((List.range n).map fun j =>
      a[(t/n)*n+j]! * b[j*n+t%n]!).sum % 13
def ident (n : Nat) : M := (List.range (n*n)).map fun i =>
  if i/n = i%n then 1 else 0
def diag (u v : Nat) : M := [1,0,0,0,u,0,0,0,v]
def ph (k : Nat) := 4^(k%6)%13
def gate (mag : Bool) (k : Nat) : M :=
  if mag then
    mul 3 (mul 3 [11,9,7,11,9,6,9,4,0] (diag (ph (3*k)) (ph (2*k))))
      [1,1,2,1,1,12,1,12,0]
  else diag (ph (8*k)) (ph (4*k))
def obs : List (Bool × Nat) → M
  | [] => [0,1,0,1,0,0,0,0,1]
  | (b,k)::rest => mul 3 (mul 3 (gate b (6-k)) (obs rest)) (gate b k)
def e (k : Nat) := (false,k)
def b (k : Nat) := (true,k)
def panel : M := ((ident 3)::([[],[e 1],[e 2],[b 1,e 1],[b 1,e 2],
    [b 2,e 1],[b 3,e 1],[e 1,b 1,e 1]].map obs)).flatten
def certificate : M := [7, 2, 0, 9, 0, 0, 8, 0, 0, 0, 9, 3, 1, 0, 0, 0, 0, 0, 9, 3, 1, 12, 5, 12, 3, 4, 11, 0, 9, 1, 3, 0, 0, 0, 0, 0, 7, 2, 4, 8, 0, 0, 5, 0, 0, 9, 3, 8, 9, 3, 11, 12, 7, 11, 3, 6, 4, 4, 9, 1, 1, 3, 2, 3, 6, 12, 0, 4, 10, 10, 12, 2, 0, 9, 9, 9, 0, 0, 0, 0, 0]
set_option maxRecDepth 10000 in
set_option maxHeartbeats 8000000 in
theorem right_inverse : mul 9 panel certificate = ident 9 := by decide
#print axioms right_inverse
end WilsonPanel
