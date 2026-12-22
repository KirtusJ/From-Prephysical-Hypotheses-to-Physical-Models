import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Rat.Defs

/-!
Algebraic checks for the elliptic curve descent and the analytic parity argument.
The descent map, class-group bound and analytic integrals are proved in the text.
-/

namespace RankReview
variable {R : Type*} [CommRing R]

-- After adjoining the three square roots of the differences from the cubic roots.
theorem tangent_factor (r s t u : R) :
    (r^2 + u) * (s^2 + u) * (t^2 + u) -
      (r*s*t - (r+s+t)*u)^2 =
        u * (u - (r*s+s*t+t*r))^2 := by ring

-- The affine change of variables in the descent is integral before any division.
theorem completed_square (a₁ a₂ a₃ a₄ a₆ x y : R)
    (h : y^2+(a₁*x+a₃)*y = x^3+a₂*x^2+a₄*x+a₆) :
    (4*(2*y+a₁*x+a₃))^2 =
      (4*x)^3 + (a₁^2+4*a₂)*(4*x)^2 +
        8*(a₁*a₃+2*a₄)*(4*x)+16*(a₃^2+4*a₆) := by
  linear_combination 64*h

-- Linear elements of the cubic order yield the odd-prime class relations.
theorem norm_identity (a b A B C x : R) (h : x^3 + A*x^2 + B*x + C = 0) :
    (a+b*x)*(a^2 - a*b*(A+x) + b^2*(B+A*x+x^2)) =
      a^3 - A*a^2*b + B*a*b^2 - C*b^3 := by
  linear_combination b^3*h

-- Integral lattice discriminant reduction for the rank-four curve.
theorem integral_witness (x z : R)
    (p : x^3 - 3*x^2 - 1264*x + 18496 = 0)
    (hz : (x-3)*(x-8) = 16*z) :
    4096*(z^3 - 161*z^2 + 4332*z - 31246) = 0 := by
  let u := (x-3)*(x-8)
  have h : u^3 - 2576*u^2 + 1108992*u - 127983616 = 0 := by
    dsimp [u]
    linear_combination (x^3 - 30*x^2 - 967*x - 5560)*p
  rw [show u = 16*z from hz] at h
  linear_combination h

#print axioms tangent_factor
#print axioms completed_square
#print axioms norm_identity
#print axioms integral_witness
end RankReview
