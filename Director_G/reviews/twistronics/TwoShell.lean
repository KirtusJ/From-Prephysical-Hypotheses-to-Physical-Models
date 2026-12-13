import Std
namespace TwoShell
-- Homogeneous numerator for u=p/q. Positive q clears the denominator.
theorem square_identity (p q : Int) :
   28*(7*(p*p)-5*(p*q)+q*q) = (14*p-5*q)*(14*p-5*q)+3*(q*q) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm q 14,
    Int.mul_left_comm p 14, Int.mul_left_comm p 5, Int.mul_left_comm q 5, Int.mul_comm q p]
  omega
#print axioms square_identity
end TwoShell
