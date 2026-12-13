import Std
namespace SignRead
-- Entrywise conjugation leaves this squared norm invariant.
theorem real_port (x y : Int) : x*x+(-y)*(-y) = x*x+y*y := by simp [Int.neg_mul, Int.mul_neg]
-- Twice each port probability is a squared norm with the beam splitter omitted.
theorem split_contrast (a b c d : Int) :
    (a-d)*(a-d)+(b+c)*(b+c)-((a+d)*(a+d)+(c-b)*(c-b)) = 4*(b*c-a*d) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add]
  rw [Int.mul_comm d a, Int.mul_comm c b]
  omega
#print axioms split_contrast
end SignRead
