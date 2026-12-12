import Std
namespace PairCeiling
-- Ascending coefficients of integer polynomials in t.
abbrev P := List Int
def plus : P → P → P
  | [], q => q
  | p, [] => p
  | a::p, b::q => (a+b)::plus p q
def scale (c : Int) (p : P) : P := p.map (c*·)
def times : P → P → P
  | [], _ => []
  | a::p, q => plus (scale a q) (0::times p q)
def factors : Nat → P → P → P → P → P
  | 0, _, _, num, den => plus den (scale (-20) num)
  | k+1, a, b, num, den =>
    let bb := times b b
    factors k (plus (scale 2 (times a a)) (scale (-1) bb)) bb
      (times num (plus a b)) (times den (scale 2 b))
def cuts : List Int := [-256,-136,-16,104,164,194,209,224]
def checked (lo hi : Int) : Bool :=
  let cs := factors 4 [lo,hi] [256,256] [1] [1]
  cs.head! > 0 && cs[15]! > 0 && cs.all (fun c => c ≥ 0)
set_option maxRecDepth 20000 in
set_option maxHeartbeats 12000000 in
theorem seven_positive_polynomials : (cuts.zipWith checked cuts.tail!).all id = true := by decide
#print axioms seven_positive_polynomials
end PairCeiling
