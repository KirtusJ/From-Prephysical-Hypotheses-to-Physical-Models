import Std
namespace TriangleFlux
structure Path where
  x : Int
  y : Int
  rail : Nat
  area : Int
  amp : Int
def advance (p : Path) (j : Nat) : Path :=
  let dx : Int := if j=0 then 1 else if j=1 then 0 else -1
  let dy : Int := if j=0 then 0 else if j=1 then 1 else -1
  ⟨p.x+dx,p.y+dy,j,p.area+(2*p.x+dx)*dy,p.amp*(if j=p.rail then -1 else 2)⟩
def paths : Nat → List Path
  | 0 => [⟨0,0,0,0,1⟩]
  | n+1 => (paths n).flatMap fun p => [0,1,2].map (advance p)
def coef (r : Nat) (e : Int) : Int :=
  ((paths 3).filter (fun p => p.x==0 && p.y==0 && p.rail==r && p.area==e)).map Path.amp |>.sum
theorem triangles :
    ([0,1,2].map fun r => (coef r 1,coef r (-1))) = [(8,8),(8,-4),(-4,8)] := by decide
theorem support : ((paths 3).filter fun p => p.x==0 && p.y==0).all
    (fun p => p.area==1 || p.area==(-1)) = true := by decide
-- Three rail probabilities times 729; c stands for cos(Phi), cleared here
-- for arbitrary rational c=a/b. Cancellation is a linear identity.
theorem summed (a b : Int) :
    (128*b+128*a)+(80*b-64*a)+(80*b-64*a)=288*b := by omega
#print axioms triangles
end TriangleFlux
