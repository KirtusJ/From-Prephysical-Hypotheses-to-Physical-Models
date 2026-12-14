import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace EinsteinRates

-- Three directional rates; X,Y,Z are physical gradient squares,
-- V is the total kinetic square. Coupling G includes 8 pi.
def ham (G A B C V X Y Z : ℝ) :=
  (A+B+C)^2 - (A^2+B^2+C^2) - G*(V+X+Y+Z)

theorem waveEnergy {H A B C V P Q R X Y Z v x y z : ℝ}
    (hv : v = -2*H*V - 2*(P+Q+R))
    (hx : x = -2*A*X + 2*P) (hy : y = -2*B*Y + 2*Q)
    (hz : z = -2*C*Z + 2*R) :
    v+x+y+z = -2*H*V-2*(A*X+B*Y+C*Z) := by rw [hv,hx,hy,hz]; ring

theorem propagate {G A B C V X Y Z H a b c e : ℝ}
    (ht : H = A+B+C) (ha : a = G*X-H*A) (hb : b = G*Y-H*B)
    (hc : c = G*Z-H*C) (he : e = -2*H*V-2*(A*X+B*Y+C*Z)) :
    2*H*(a+b+c)-2*(A*a+B*b+C*c)-G*e =
      -2*H*ham G A B C V X Y Z := by
  unfold ham
  rw [ha,hb,hc,he,ht]; ring

theorem focus {G A B C V X Y Z H a b c : ℝ}
    (ht : H = A+B+C) (ha : a = G*X-H*A) (hb : b = G*Y-H*B)
    (hc : c = G*Z-H*C) (h : ham G A B C V X Y Z = 0) :
    a+b+c = -(A^2+B^2+C^2)-G*V := by
  unfold ham at h
  rw [ha,hb,hc,ht]
  linear_combination -h

theorem decay {G A B C V f : ℝ} (g : 0 ≤ G) (v : 0 ≤ V)
    (hf : f = -(A^2+B^2+C^2)-G*V) :
    3*f ≤ -(A+B+C)^2 := by
  nlinarith [mul_nonneg g v,sq_nonneg (A-B),sq_nonneg (B-C),sq_nonneg (C-A)]

-- The normalized fourth-to-metric conversion, with t an even order.
theorem onset {t s a z G : ℝ} (ha : (t+1)*a=G*s)
    (hz : (t+2)*z=2*a) :
    (t+1)*(t+2)*z = 2*G*s := by linear_combination 2*ha+(t+1)*hz

#print axioms waveEnergy
#print axioms propagate
#print axioms focus
#print axioms decay
#print axioms onset
end EinsteinRates
