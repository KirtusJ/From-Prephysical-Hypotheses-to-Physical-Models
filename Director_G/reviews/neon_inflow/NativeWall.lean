import Std
namespace NativeWall
-- (a,b) denotes a+b*sqrt(3). Matrices are row-major.
abbrev R := Int × Int
def add (x y : R) : R := (x.1+y.1,x.2+y.2)
def mul (x y : R) : R := (x.1*y.1+3*x.2*y.2,x.1*y.2+x.2*y.1)
abbrev M := List R
def mm (x y : M) : M := (List.range 4).map fun n =>
  add (mul x[2*(n/2)]! y[n%2]!) (mul x[2*(n/2)+1]! y[2+n%2]!)
def tr (x : M) : M := [x[0]!,x[2]!,x[1]!,x[3]!]
def X : M := [(0,0),(1,0),(1,0),(0,0)]
-- Twice R(-phi/2) and twice R(phi), respectively, for phi=-pi/3.
def h : M := [(0,1),(-1,0),(1,0),(0,1)]
def r : M := [(1,0),(0,1),(0,-1),(1,0)]
-- Both sides are 8 times the argument-phase generator.
theorem native_axis : mm (mm (tr h) X) h =
    List.zipWith add (X.map (mul (4,0))) (mm (mm r X) (tr r)) := by decide
#print axioms native_axis
end NativeWall
