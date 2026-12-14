import GaussMove

/- Selected real-component identities for the disjoint-source model.
   Fourier identities are polynomial and extend by bilinearity. -/
namespace FieldCross

theorem null_pair (u v w x y z a b c d e f : ℝ) :
   z*f-2*(x*d+y*e+z*f)+u*a+v*b+z*f+2*(w*c+x*d+y*e)
    -(-z+u+v+z)*(-f+a+b+f)/2
      = (u-v)*(a-b)/2+2*w*c := by ring

theorem axial (s t : ℝ) :
    s^4-2*s^2*t^2+t^4-(-s^2+t^2)^2/2 = (s^2-t^2)^2/2 := by ring

theorem contact (s t v : ℝ) :
   (s^2-t^2)^2 - v^2 = (s^2+v-t^2)*(s^2-t^2-v) := by ring

theorem shell (p q : ℝ) (h : p ≠ 0) :
    ((p+q^2/p)/2)^2 - ((p-q^2/p)/2)^2 = q^2 := by
  rw [show ((p+q^2/p)/2)^2 - ((p-q^2/p)/2)^2=p*(q^2/p) by ring,
    mul_div_cancel₀ _ h]

theorem transverse (x y w k : ℝ) (h : x^2+y^2=1) :
    (w*x-k*y)^2 + (w*y+k*x)^2=w^2+k^2 := by
  rw [show (w*x-k*y)^2 + (w*y+k*x)^2=(w^2+k^2)*(x^2+y^2) by ring, h, mul_one]

theorem directions {x y z w a b c d : ℝ}
    (p : x^2+y^2 ≤ a*b) (q : z^2+w^2 ≤ c*d)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    (x+z)^2+(y-w)^2 ≤ (a+c)*(b+d) := by
  have e := mul_le_mul p q (by positivity) (mul_nonneg ha hb)
  have k : (x*z-y*w)^2 ≤ ((a*d+b*c)/2)^2 := by
    linarith only [e,sq_nonneg (x*w+y*z),sq_nonneg (a*d-b*c)]
  have h : 0 ≤ (a*d+b*c)/2 := by positivity
  have l : x*z-y*w ≤ (a*d+b*c)/2 := by nlinarith only [k,h]
  linarith only [p,q,l]

theorem block_low (a b c d t : ℝ) (h : c*d=(a*b)^2) :
   (1-c)*(1-d)-(a^2+b^2-2*a*b*t)
     = (1-a^2)*(1-b^2)-(c+d-2*a*b*t) := by linarith

theorem block_high (a b c d t : ℝ) (h : c*d=(a*b)^2) :
   (1+c)*(1+d)-(a^2+b^2+2*a*b*t)
     = (1-a^2)*(1-b^2)+(c+d-2*a*b*t) := by linarith

#print axioms null_pair
#print axioms axial
#print axioms contact
#print axioms shell
#print axioms transverse
#print axioms directions
#print axioms block_low
#print axioms block_high
end FieldCross
