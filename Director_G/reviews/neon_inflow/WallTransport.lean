import Std
namespace WallTransport
-- Real coefficients preserve the conjugation relationship block by block.
theorem real_update (r s x y : Int) :
   r*(-x) + s*(-y) = -(r*x+s*y) := by
  simp [Int.mul_neg]
  omega
theorem equal_probability (x y : Int) :
    x*x+(-y)*(-y)=x*x+y*y := by simp [Int.neg_mul, Int.mul_neg]
theorem binary_current_does_not_fix_net :
    (5: Int)-(-5)=10 ∧ (10:Int)-0=10 ∧ 5+(-5: Int)≠10+0 := by decide
#print axioms real_update
#print axioms equal_probability
end WallTransport
