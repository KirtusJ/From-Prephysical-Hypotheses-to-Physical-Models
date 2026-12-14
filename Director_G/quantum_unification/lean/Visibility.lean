import GaussMove

/- Algebraic checks of the controlled-sign entanglement and visibility bounds.
   X, Y are the diagonal entries of an unscaled parity block. The off-diagonal
   has Cartesian parts u,v. The spin flip has signs +,- in this basis. -/
namespace Visibility

theorem spin_squares (X Y u v : ℝ) :
    let t := X^2 + Y^2 - 2*(u^2-v^2)
    let d := X*Y - (u^2+v^2)
    t + 2*d = (X+Y)^2 - 4*u^2 ∧ t - 2*d = (X-Y)^2 + 4*v^2 := by
  dsimp
  constructor <;> ring

/- a,b = single flips, l,r = the two double flips, p=x+iy, q=z+iw.
   The sign change for the second parity sector is included explicitly. -/
theorem crossed (l r x y z w : ℝ) :
    ((l-r)^2+4*(y+w)^2)-((2-l-r)^2-4*(x-z)^2) =
       -4*((1-l)*(1-r) - ((x-z)^2+(y+w)^2)) ∧
    ((l-r)^2+4*(y-w)^2)-((2+l+r)^2-4*(x+z)^2) =
       -4*((1+l)*(1+r) - ((x+z)^2+(y-w)^2)) := by
  constructor <;> ring

theorem low_bound {a b l r x y z w s : ℝ}
    (p : x^2+y^2=b^2) (q : z^2+w^2=a^2)
    (h : l*r=(a*b)^2) (phase : x*z-y*w=a*b*(1-2*s^2))
    (base : l+r-2*a*b ≤ (1-a^2)*(1-b^2)) :
    -4*a*b*s^2 ≤ (1-l)*(1-r) - ((x-z)^2+(y+w)^2) := by
  linarith only [p,q,h,phase,base]

theorem witness_bound {diff sum negDet a b s : ℝ}
    (hs : 0 ≤ sum) (ent : sum ≤ diff)
    (id : diff^2-sum^2 = negDet/4)
    (det : negDet ≤ 4*a*b*s^2) :
    (diff-sum)^2 ≤ a*b*s^2 := by
  nlinarith only [id,det,mul_nonneg hs (sub_nonneg.mpr ent)]

theorem filter {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (up : p ≤ 1) (uq : q ≤ 1) :
    0 ≤ 16*p*(1-p)*q*(1-q) ∧ 16*p*(1-p)*q*(1-q) ≤ 1 := by
  have hx : 0 ≤ 4*p*(1-p) := by
    exact mul_nonneg (by positivity) (sub_nonneg.mpr up)
  have hy : 0 ≤ 4*q*(1-q) := by
    exact mul_nonneg (by positivity) (sub_nonneg.mpr uq)
  have a : 4*p*(1-p) ≤ 1 := by nlinarith [sq_nonneg (2*p-1)]
  have b : 4*q*(1-q) ≤ 1 := by nlinarith [sq_nonneg (2*q-1)]
  constructor
  · linarith only [mul_nonneg hx hy]
  · linarith only [mul_le_mul a b hy (by norm_num : (0 : ℝ) ≤ 1)]

theorem loop (s t u v : ℝ) : (s+u)+(t+v)-(u+v)=s+t := by ring

#print axioms spin_squares
#print axioms crossed
#print axioms low_bound
#print axioms witness_bound
#print axioms filter
#print axioms loop
end Visibility
