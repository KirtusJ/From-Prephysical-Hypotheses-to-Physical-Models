import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import GaussMove

/- Finite readout witness in Q4. Each real vector records the imaginary parts
   of T times the two local excited amplitudes times the conjugate ground
   amplitude. Their lengths are fixed by the two local weights. -/
namespace ProbeWitness
set_option maxHeartbeats 800000

theorem scalar {a b c d r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hr : r^2 ≤ (a*c)*(b*d)) :
    0 ≤ b*c+a*d+2*r := by
  have p : 0 ≤ b*c+a*d := by positivity
  have v : (2*r)^2 ≤ (b*c+a*d)^2 := by
    linarith only [hr,sq_nonneg (b*c-a*d)]
  nlinarith only [v,p]

theorem complement {a b c d r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hr : r^2 ≤ (a*c)*(b*d)) :
    b*c+a*d+2*r ≤ (a+c)*(b+d) := by
  have h : (-r)^2 ≤ (a*d)*(c*b) := by
    linarith only [hr]
  linarith only [scalar ha hc hd hb h]

theorem product {ι : Type} [Fintype ι] {a b c d : ℝ} (x y : ι → ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hx : ∑ i, x i ^ 2 = a*c) (hy : ∑ i, y i ^ 2 = b*d) :
    0 ≤ b*c+a*d+2*∑ i, x i * y i := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ x y
  rw [hx,hy] at h
  exact scalar ha hb hc hd h

theorem ensemble {ι : Type} [Fintype ι] (p f : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (h : ∀ i, 0 ≤ f i) : 0 ≤ ∑ i, p i * f i :=
  Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (h i)

theorem conjugate_norm (u v x y z w : ℝ) :
    (u*x+v*y)^2+(u*y-v*x)^2+(u*z+v*w)^2+(u*w-v*z)^2 =
      (u^2+v^2)*(x^2+y^2+z^2+w^2) := by ring

theorem four (x y z w p q r s : ℝ) :
    (-y*q-z*p+w*s-x*r)^2 ≤
      (x^2+y^2+z^2+w^2)*(p^2+q^2+r^2+s^2) := by
  linarith only [sq_nonneg (y*p-z*q),sq_nonneg (-y*s-w*q),
    sq_nonneg (y*r-x*q),sq_nonneg (z*s+w*p),
    sq_nonneg (z*r-x*p),sq_nonneg (w*r+x*s)]

/- Row order on each party is (Re 1, Im 1, Re 2, Im 2) after multiplication
   by the conjugate ground amplitude. Populations a,b are ground and c,d
   excited. Normalization is unnecessary. -/
theorem five_settings {a b c d x y z w p q r s : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hx : x^2+y^2+z^2+w^2=a*c) (hy : p^2+q^2+r^2+s^2=b*d) :
    0 ≤ ((a+c)*(b+d)-(a-c)*(b-d)-(2*y)*(2*q)-(2*x)*(2*r)-
           (2*z)*(2*p)+(2*w)*(2*s))/2 := by
  have h := four x y z w p q r s
  rw [hx,hy] at h
  linarith only [scalar ha hb hc hd h]

theorem score_mean (a b c d e : ℝ) :
    (((1-5*a)/2+(1-5*b)/2+(1-5*c)/2+(1-5*d)/2+(1+5*e)/2)/5) =
       (1-a-b-c-d+e)/2 := by ring

theorem mean_bounds (z : ℝ) (l : -1 ≤ z) (h : z ≤ 1) :
    -2 ≤ (1+5*z)/2 ∧ (1+5*z)/2 ≤ 3 := by constructor <;> linarith

theorem calibration (a b c d e t : ℝ) (ha : |a| ≤ 2*t)
    (hb : |b| ≤ 2*t) (hc : |c| ≤ 2*t) (hd : |d| ≤ 2*t) (he : |e| ≤ 2*t) :
    |(-a-b-c-d+e)/2| ≤ 5*t := by
  rw [abs_le] at *
  constructor <;> linarith

#print axioms complement
#print axioms scalar
#print axioms product
#print axioms ensemble
#print axioms conjugate_norm
#print axioms four
#print axioms five_settings
#print axioms score_mean
#print axioms mean_bounds
#print axioms calibration
end ProbeWitness
