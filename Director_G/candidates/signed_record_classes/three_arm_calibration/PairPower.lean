import Mathlib

/-! Two isolated powers and their combined power. A dual lower certificate.
    No independence of the powers or of the class choice is assumed. -/
namespace PairPower

def score (m k j a b c : ℝ) := m*(a+b+c) + k*(a+b-2*c) + j*(a-b)

def Fits (m k j : ℝ) : Prop :=
  0 ≤ m ∧ m ≤ 1 ∧ 3*k^2 + j^2 ≤ 3*(1-m)^2 ∧ (2*m-k)^2 + 3*j^2 ≤ 3

theorem single (m k j a b c : ℝ) (hf : Fits m k j)
    (law : (c-a-b)^2 = 4*a*b ∨ c = a+b) :
    score m k j a b c ^ 2 ≤ 2*(a^2 + b^2 + c^2) := by
  obtain ⟨hm, hm', h1, h2⟩ := hf
  unfold score
  rcases law with h | h
  · have circ : (a+b-2*c)^2 + 3*(a-b)^2 = (a+b+c)^2 := by
      linarith
    have ht : (a+b+c)^2 = 2*(a^2+b^2+c^2) := by linarith
    have h3 := mul_le_mul_of_nonneg_right h1 (sq_nonneg (a+b+c))
    rw [← circ] at h3
    have hb : (k*(a+b-2*c)+j*(a-b))^2 ≤ ((1-m)*(a+b+c))^2 := by
      linarith only [h3, sq_nonneg (3*k*(a-b)-j*(a+b-2*c)),
        congrArg (fun z : ℝ => 3*(1-m)^2*z) circ]
    rw [← ht]
    have ha := (sq_le_sq.mp hb)
    have hma : |m*(a+b+c)| = m*|a+b+c| := by rw [abs_mul, abs_of_nonneg hm]
    rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr hm')] at ha
    rw [← sq_abs, ← sq_abs (a+b+c)]
    apply pow_le_pow_left₀ (abs_nonneg _) _ 2
    rw [add_assoc]
    exact (abs_add_le _ _).trans (by rw [hma]; linarith only [ha])
  · subst c
    have h3 := mul_le_mul_of_nonneg_right h2 (show 0 ≤ 3*(a+b)^2+(a-b)^2 by positivity)
    linarith only [h3, sq_nonneg ((2*m-k)*(a-b)-3*j*(a+b))]

theorem pooled {ι : Type*} [Fintype ι] (p a b c : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    (law : ∀ i, (c i-a i-b i)^2 = 4*a i*b i ∨ c i = a i+b i)
    (m k j : ℝ) (hf : Fits m k j) :
    score m k j (∑ i, p i*a i) (∑ i, p i*b i) (∑ i, p i*c i) ^ 2 ≤
      2*∑ i, p i*(a i^2+b i^2+c i^2) := by
  let f := fun i => score m k j (a i) (b i) (c i)
  let u := ∑ i, p i*f i
  have hu : score m k j (∑ i, p i*a i) (∑ i, p i*b i) (∑ i, p i*c i) = u := by
    unfold u f score
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intros
    ring
  rw [hu]
  have hi : ∀ i, 2*u*(p i*f i) - u^2*p i ≤ 2*(p i*(a i^2+b i^2+c i^2)) := by
    intro i
    have hv : (f i)^2 ≤ _ := single m k j (a i) (b i) (c i) hf (law i)
    linarith only [mul_le_mul_of_nonneg_left hv (hp i),
      mul_nonneg (hp i) (sq_nonneg (f i-u))]
  have ht := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hi i)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum, hs] at ht
  change 2*u*u - u^2*1 ≤ _ at ht
  linarith only [ht]

theorem family (r p j z t : ℝ) (hr : r^2 = 3) (hr0 : 0 ≤ r)
    (hp : r ≤ 2*p) (hp1 : p ≤ 1) (hc : p^2+j^2 = 1)
    (ht : t = 2-r*p) (hz : z^2 = (2*p-r)^2) :
    Fits (1-(2*t-z)/3) ((2*z-t)/3) j := by
  have ht1 : t ≤ 1/2 := by linarith only [mul_le_mul_of_nonneg_left hp hr0, hr, ht]
  have ht0 : 0 ≤ t := by
    have hr2 : r ≤ 2 := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left hp1 hr0, hr2, ht]
  have htz : z^2+j^2 = t^2 := by
    rw [ht]
    linarith only [hz, hc, hr, congrArg (fun a : ℝ => a*p^2) hr]
  have hz' : |z| ≤ t := by
    rw [← abs_of_nonneg ht0, ← sq_le_sq] -- compare the squares
    linarith [sq_nonneg j]
  obtain ⟨hl, hu⟩ := abs_le.mp hz'
  unfold Fits
  refine ⟨by linarith, by linarith, ?_, ?_⟩
  · linarith only [htz]
  · rw [ht]
    linarith only [hc, congrArg (fun a : ℝ => a*p^2) hr]

/-- Range of the average coefficient of the supporting plane. -/
theorem middle (r p z t : ℝ) (hr : r^2 = 3) (hr0 : 0 ≤ r)
    (hp : r ≤ 2*p) (hp1 : p ≤ 1)
    (ht : t = 2-r*p) (hz : z^2 = (2*p-r)^2) :
    2/3 ≤ 1-(2*t-z)/3 ∧ 1-(2*t-z)/3 ≤ (1+r)/3 := by
  have hr1 : 1 ≤ r := by nlinarith
  have hzz : |z| ≤ 2*p-r := by
    have h : |z| ≤ |2*p-r| := sq_le_sq.mp hz.le
    rwa [abs_of_nonneg (sub_nonneg.mpr hp)] at h
  obtain ⟨hl,hu⟩ := abs_le.mp hzz
  constructor
  · linarith only [hl, ht, hr, mul_nonneg (sub_nonneg.mpr hr1) (sub_nonneg.mpr hp)]
  · linarith only [hu, ht, mul_nonneg (show 0 ≤ r+1 by positivity) (sub_nonneg.mpr hp1)]

/-- No such supporting plane gives a larger ratio than the equal-arm example. -/
theorem ratio (m k j r a b c : ℝ) (hf : Fits m k j) (hr : r^2 = 3)
    (lo : 2/3 ≤ m) (hi : m ≤ (1+r)/3) :
    score m k j a b c ^ 2 ≤ 2*(3-r)*(a^2+b^2+c^2) := by
  obtain ⟨_,_,hk,_⟩ := hf
  have hn : (m+k+j)^2+(m+k-j)^2+(m-2*k)^2 ≤ 2*(3-r) := by
    have hx := mul_nonneg (sub_nonneg.mpr hi)
      (show 0 ≤ m+(1+r)/3-4/3 by linarith)
    linarith only [hr,hk,hx]
  unfold score
  linarith only [mul_le_mul_of_nonneg_right hn
      (show 0 ≤ a^2+b^2+c^2 by positivity),
    sq_nonneg ((m+k+j)*b-(m+k-j)*a),
    sq_nonneg ((m+k-j)*c-(m-2*k)*b),
    sq_nonneg ((m-2*k)*a-(m+k+j)*c)]

/-- Half of each legal triple. They have equal squared lengths and attain the
    lower bound and the largest ratio. -/
theorem example_at_peak (r : ℝ) (hr : r^2=3) :
    let x := 3-r
    let y := r-1
    (x+y)/2=1 ∧ (0-x-x)^2=4*x*x ∧ 2*y=y+y ∧
    2*x^2=6*y^2 ∧ 2*x^2=(3-r)*(2+y^2) ∧
    (2+y*y)^2=2*(2*x^2) := by
  dsimp
  refine ⟨by ring, by ring, by ring, ?_, ?_, ?_⟩
  · linarith
  · linarith only [hr, congrArg (fun v : ℝ => r*v) hr]
  · linarith only [hr, congrArg (fun v : ℝ => r*v) hr, congrArg (fun v : ℝ => r^2*v) hr]

#print axioms middle
#print axioms ratio
#print axioms example_at_peak
#print axioms family
#print axioms pooled
end PairPower
