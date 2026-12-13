import Mathlib

namespace Star

/- Coordinate order 00, 10, 01, 11. The two dot products are for
   the X,Z means on each of the two effective planes. -/
theorem signs (a b c d e f g h : ℝ) :
    let A := 4*(a*b+c*d)*(e*f+g*h) +
      (a^2-b^2+c^2-d^2)*(e^2-f^2+g^2-h^2)
    let B := 4*(a*c+b*d)*(e*g+f*h) +
      (a^2+b^2-c^2-d^2)*(e^2+f^2-g^2-h^2)
    let L := (a-d)*(f+g)-(b+c)*(e-h)
    let K := (a+d)*(f-g)-(b-c)*(e+h)
    let S := 2*(b*c-a*d)
    let T := 2*(f*g-e*h)
    let m := a^2+b^2+c^2+d^2
    let n := e^2+f^2+g^2+h^2
    let o := a*e+b*f+c*g+d*h
    let w := b*g+c*f-a*h-d*e
    A+B = 2*(o^2-w^2) ∧ A-B = -2*L*K ∧
    L^2 = (m+S)*(n+T)-(o+w)^2 ∧
    K^2 = (m-S)*(n-T)-(o-w)^2 ∧
    (2*(a*b+c*d))^2+(a^2-b^2+c^2-d^2)^2=m^2-S^2 ∧
    (2*(a*c+b*d))^2+(a^2+b^2-c^2-d^2)^2=m^2-S^2 := by
  dsimp
  repeat' first | constructor | ring

/-- Take a = |(S+T)/2|, b = |(S-T)/2|, r = 2d and j the
    absolute half difference of the two conditional radii. -/
theorem loss (a b r j z : ℝ) (hz : 0 ≤ z) (hu : a+b ≤ 1)
    (hb : 0 ≤ b) (h : r^2+j^2+a^2+b^2 = 1)
    (p : r*j=a*b) (zdef : z^2+r^2=1) : a+b^2 ≤ z := by
  have jr : 0 ≤ j^2*(1-r^2) := mul_nonneg (sq_nonneg _)
    (by nlinarith [sq_nonneg z])
  have small : 0 ≤ b^2*((1-a)^2-b^2) := mul_nonneg (sq_nonneg _)
    (by nlinarith)
  have eq : z^2 - (a+b^2)^2 =
      j^2*(1-r^2)+b^2*((1-a)^2-b^2) := by
    linear_combination zdef - h + (r*j+a*b)*p
  nlinarith

/-- l and k are absolute determinants, ordered so l is the smaller.
    x and y are the squared Euclidean lengths of the two clue vectors. -/
theorem floorBound (a b w z l k x y E : ℝ)
    (small : 0 ≤ l) (large : l ≤ k)
    (det : l^2 = (1-a)^2-b^2-w^2)
    (gap : |x-y| = 4*l*k)
    (total : x+y = 4*(1-a^2-b^2+w^2))
    (clueA : x ≤ 16*E^2) (clueB : y ≤ 16*E^2)
    (bound : a+b^2 ≤ z) :
    1-z ≤ 4*E^2 := by
  have upper : |x-y| ≤ 32*E^2-(x+y) := by
    rw [abs_le]
    constructor <;> linarith
  nlinarith [mul_nonneg small (sub_nonneg.mpr large)]

theorem attained (c d E z : ℝ) (unit : c^2 ≤ 1)
    (full : 4*d^2=c^2*(2-c^2)) (localClue : 2*E=c)
    (root : z^2+4*d^2=1) (pos : 0 ≤ z) : 1-z=4*E^2 := by
  have eq : z^2=(1-c^2)^2 := by nlinarith
  have zz : z = 1-c^2 := by nlinarith
  rw [zz, ← localClue]
  ring

#print axioms signs
#print axioms loss
#print axioms floorBound
#print axioms attained
end Star
