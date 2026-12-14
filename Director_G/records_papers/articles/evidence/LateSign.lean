import Crossed
namespace LateSign

-- A support test for four shared random signs. After coordinate reflections
-- and sorting the test direction decreases. The candidate x need not.
theorem support (a b c d x y z w : ℝ)
    (ab : b ≤ a) (bc : c ≤ b) (cd : d ≤ c) (nn : 0 ≤ d)
    (xx : x ≤ 1) (xy : x+y ≤ 1) (xz : x+z ≤ 1) (xw : x+w ≤ 1)
    (yz : y+z ≤ 1) (all : x+y+z+w ≤ 3/2) :
    a*x+b*y+c*z+d*w ≤ max a (max ((3*a+b+c+d)/4) ((a+b+c)/2)) := by
  have nb : 0 ≤ b := by linarith
  have nc : 0 ≤ c := by linarith
  by_cases first : b+c+d ≤ a
  · apply le_trans _ (le_max_left _ _)
    linarith only [mul_le_mul_of_nonneg_left xx (show 0 ≤ a-b-c-d by linarith),
      mul_le_mul_of_nonneg_left xy nb, mul_le_mul_of_nonneg_left xz nc,
      mul_le_mul_of_nonneg_left xw nn]
  apply le_trans _ (le_max_right _ _)
  by_cases second : b+c ≤ a+d
  · apply le_trans _ (le_max_left _ _)
    let t := (b+c+d-a)/2
    have nt : 0 ≤ t := by dsimp [t]; linarith
    have td : t ≤ d := by dsimp [t]; linarith
    have v := mul_le_mul_of_nonneg_left all nt
    have i := mul_le_mul_of_nonneg_left xy (show 0 ≤ b-t by linarith)
    have j := mul_le_mul_of_nonneg_left xz (show 0 ≤ c-t by linarith)
    have k := mul_le_mul_of_nonneg_left xw (show 0 ≤ d-t by linarith)
    dsimp [t] at v i j k
    linarith only [v,i,j,k]
  · apply le_trans _ (le_max_right _ _)
    linarith only [mul_le_mul_of_nonneg_left all nn,
      mul_le_mul_of_nonneg_left xy (show 0 ≤ a+b-c-d by linarith),
      mul_le_mul_of_nonneg_left xz (show 0 ≤ a+c-b-d by linarith),
      mul_le_mul_of_nonneg_left yz (show 0 ≤ b+c-a-d by linarith)]

theorem fixedBudget (p q : ℝ) (hp : p ≤ 12375/100000) (hq : q ≤ 17725/100000) :
    15/2*(p + 2*(25311/6000000)) < 1 ∧
    15/2*(q + 4*(25311/6000000)) < 3/2 := by
  constructor <;> linarith

theorem pooledBudget (u : ℝ) (hu : u ≤ 3268/100000) :
    15/2*(2*(u+3/1000)) < 1 ∧ 15/2*(4*(u+3/1000)) < 3/2 := by
  constructor <;> linarith

theorem factors : (1:ℝ) ≤ 2*(13/15 * (5/6))^2 ∧
    (1:ℝ) ≤ 3*(13/15 * (2/3))^2 := by norm_num

theorem combine (b z c : ℝ) (hb : b ≠ 0) :
    (13/15)*(z/((13/15)*b)*b)+(2/15)*(15/2*(c-z)) = c := by
  have h : 13/15*b ≠ 0 := mul_ne_zero (by norm_num) hb
  have t := div_mul_cancel₀ z h
  linarith only [t]

-- Recover the four joint probabilities from the two zero means and product.
theorem fairLaw (a b c d r : ℝ) (total : a+b+c+d=1)
    (row : a+b-c-d=0) (col : a-b+c-d=0) (product : a-b-c+d=r) :
    a=(1+r)/4 ∧ b=(1-r)/4 ∧ c=(1-r)/4 ∧ d=(1+r)/4 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

#print axioms support
#print axioms fixedBudget
#print axioms pooledBudget
#print axioms factors
#print axioms combine
#print axioms fairLaw
end LateSign
