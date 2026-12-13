import Std
namespace Moire
-- s=3 alpha^2=n/d. All numerators share the denominator d+2*n.
theorem separated (d n : Int) :
    3*(d+n) = 2*(d+2*n)+(d-n) := by omega
theorem cancellation (d n : Int) (positive : d>0) (zero : d-n=0) :
    3*(d+n) = 2*(d+2*n) ∧ d+2*n>0 := by omega
#print axioms cancellation
end Moire
