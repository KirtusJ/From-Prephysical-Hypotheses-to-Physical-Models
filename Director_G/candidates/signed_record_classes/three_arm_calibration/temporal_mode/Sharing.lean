import Mathlib
namespace Sharing
open Finset

/-- x,z and w,y are the two pairs of entries for each arm in distinct selected labels.
    Sum-mode energy <= 1 and difference-mode energy <= 3 follow from
    the full arm Gram and orthogonal projection. -/
theorem distinct (x z w y r : ℝ) (hr : r^2=3) (hp : 0≤r)
    (hu : (x+z)^2+(w+y)^2 ≤ 1)
    (hv : (x-z)^2+(y-w)^2 ≤ 3) :
    (x^2+y^2)/2 ≤ (2+r)/4 := by
  have ht : ((x+z)*(x-z)+(w+y)*(y-w))^2 ≤ 3 := by
    have ha := mul_le_mul hu hv (by positivity) (by norm_num)
    linarith only [ha, sq_nonneg ((x+z)*(y-w)-(w+y)*(x-z))]
  have hd : (x+z)*(x-z)+(w+y)*(y-w) ≤ r := by
    have hu' : |(x+z)*(x-z)+(w+y)*(y-w)| ≤ |r| :=
      sq_le_sq.mp (by linarith only [hr,ht])
    rw [abs_of_nonneg hp] at hu'
    exact (abs_le.mp hu').2
  linarith only [hu,hv,hd]

/-- A fixed-frame, two-label attaining construction. -/
theorem attain (r t : ℝ) (hr : r^2=3) (ht : t^2=2) :
    let a := t*(r+1)/4
    let b := t*(r-1)/4
    a^2+b^2=1 ∧ a*(-b)+b*(-a)= -(1/2) ∧ b^2=(2-r)/4 ∧ a^2=(2+r)/4 := by
  dsimp
  have h1 := congrArg (fun v : ℝ => v*r) ht
  have h2 := congrArg (fun v : ℝ => v*r^2) ht
  refine ⟨?_,?_,?_,?_⟩ <;> ring_nf at h1 h2 ⊢ <;> linarith only [hr, ht, h1, h2]

/-- Pulse-normalized weights. For the chosen single label at each
    cell, u is the norm of the missed component of the temporal projection.
    v bounds its directional cancellation by the temporal residual. -/
theorem near (r f u v d : ℝ) (hr : r^2=3) (hf : 99/100 ≤ f)
    (hu : 0≤u) (hu' : f - (2+r)/4 ≤ u^2)
    (hv : v^2*f ≤ (1-f)*((2+r)/4)) (hmax : f ≤ 1)
    (hd : u-v ≤ Real.sqrt d) : 1/50 < d := by
  have hr' : r ≤ 1732052/1000000 := by nlinarith
  have hu1 : 2387/10000 ≤ u := by nlinarith
  have hv1 : v ≤ 971/10000 := by
    have h := mul_le_mul_of_nonneg_left hf (sq_nonneg v)
    have k := mul_le_mul_of_nonneg_left hr' (sub_nonneg.mpr hmax)
    nlinarith only [h,k,hv,hf]
  have hk : 1416/10000 ≤ Real.sqrt d := by linarith
  by_contra! hb
  have hs := Real.sqrt_le_sqrt hb
  have ha : Real.sqrt (1/50) < 1416/10000 := by
    rw [Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  linarith
/-- Directional cancellation. q is the temporal projection of a unit
    input r, z is its part outside the chosen label axes. This controls
    the cross term by centering z along q before Cauchy-Schwarz. -/
theorem cancellation {ι : Type*} [Fintype ι] (r q z : ι → ℝ)
    (f w : ℝ) (hf : 0 < f)
    (hq : ∑ i, q i ^ 2 = f)
    (hz : ∑ i, z i ^ 2 = w)
    (hp : ∑ i, z i*q i = w)
    (he : ∑ i, (r i-q i)*q i = 0)
    (hn : ∑ i, (r i-q i)^2 = 1-f) :
    (∑ i, (r i-q i)*z i)^2 * f ≤ (1-f)*w*(f-w) := by
  have h := sum_mul_sq_le_sq_mul_sq univ (fun i => r i-q i)
      (fun i => f*z i-w*q i)
  have h1 : ∑ i, (r i-q i)*(f*z i-w*q i) = f*(∑ i, (r i-q i)*z i) := by
    calc
      _ = f*(∑ i, (r i-q i)*z i) - w*(∑ i, (r i-q i)*q i) := by
        rw [mul_sum,mul_sum,← sum_sub_distrib]
        apply sum_congr rfl; intros; ring
      _ = _ := by rw [he]; ring
  have h2 : ∑ i, (f*z i-w*q i)^2 = f*w*(f-w) := by
    calc
      _ = f^2*(∑ i, z i^2)+w^2*(∑ i, q i^2)-2*f*w*(∑ i,z i*q i) := by
        simp only [mul_sum,← sum_add_distrib,← sum_sub_distrib]
        apply sum_congr rfl; intros; ring
      _ = _ := by rw [hp,hq,hz]; ring
  rw [h1,hn,h2] at h
  apply le_of_mul_le_mul_left _ hf
  linarith only [h]
/-- General normalized real overlap c. The coordinate norm retained
    on distinct labels is at most (1+sqrt(1-c^2))/2. -/
theorem general (x z w y c r : ℝ) (hr : r^2=1-c^2) (hp : 0≤r)
    (hu : (x+z)^2+(w+y)^2 ≤ 2+2*c)
    (hv : (x-z)^2+(y-w)^2 ≤ 2-2*c) :
    (x^2+y^2)/2 ≤ (1+r)/2 := by
  have ht : ((x+z)*(x-z)+(w+y)*(y-w))^2 ≤ (2*r)^2 := by
    have ha := mul_le_mul hu hv (by positivity)
      (show 0 ≤ 2+2*c from le_trans (by positivity) hu)
    linarith only [ha,hr,sq_nonneg ((x+z)*(y-w)-(w+y)*(x-z))]
  have hd : (x+z)*(x-z)+(w+y)*(y-w) ≤ 2*r := by
    have hu' := sq_le_sq.mp ht
    rw [abs_of_nonneg (by positivity : 0≤2*r)] at hu'
    exact (abs_le.mp hu').2
  linarith only [hu,hv,hd]

/-- Minimax lower bound with an additive overlap tolerance e.
    At the balanced setting b both endpoint constraints are tight. -/
theorem minimax (x e b r : ℝ) (_he : 0 ≤ e) (hx : e ≤ x)
    (hb : b^2+e^2=1/2) (hr : r^2=1-(x-e)^2) (hrp : 0 ≤ r) :
    (b+e)^2=1-(b-e)^2 ∧ b+e ≤ max (x+e) r := by
  constructor
  · linarith
  rcases le_total x b with h|h
  · apply le_max_of_le_right
    have hsq := pow_le_pow_left₀ (sub_nonneg.mpr hx) (show x-e ≤ b-e by linarith) 2
    have hle : |b+e| ≤ |r| := sq_le_sq.mp (by linarith)
    rw [abs_of_nonneg hrp] at hle
    exact (abs_le.mp hle).2
  · exact le_max_of_le_left (by linarith : b + e ≤ x + e)

#print axioms general
#print axioms minimax
#print axioms cancellation
#print axioms distinct
#print axioms attain
#print axioms near
end Sharing
