import Std
namespace WallRead
-- In a common eigenbasis of a two-level avoided crossing, the trace sees
-- the mean phase; a beat between levels sees the difference. Integer
-- variables are cleared-denominator responses.
theorem equal_slopes (a b : Int) (same : a=b) :
    a-b=0 ∧ a+b=2*a := by omega
-- A real symmetric generator evaluated on a conjugate pair x +/- i*y.
-- Per matrix entry, the real parts agree and the imaginary parts reverse.
def reTerm (x y u v : Int) := x*u+y*v
def imTerm (x y u v : Int) := x*v-y*u
theorem conjugate_pair (x y u v : Int) :
    reTerm x (-y) u (-v) = reTerm x y u v ∧
    imTerm x (-y) u (-v) = -imTerm x y u v := by
  simp [reTerm, imTerm, Int.neg_mul, Int.mul_neg]
  omega
theorem imaginary_cancels (x y u v : Int) :
    imTerm x y u v + imTerm u v x y = 0 := by
  unfold imTerm
  rw [Int.mul_comm u y, Int.mul_comm v x]
  omega
#print axioms conjugate_pair
end WallRead
