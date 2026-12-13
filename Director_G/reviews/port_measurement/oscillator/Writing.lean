import Mathlib

/- Finite records. The probabilities are conditional on known branch inputs.
   See Records.md for the map to measurements and the role of each premise. -/
namespace Writing
noncomputable section

theorem cell (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    Real.sqrt (p*q) ^ 2 + ((p-q)/2)^2 = ((p+q)/2)^2 := by
  rw [Real.sq_sqrt (mul_nonneg hp hq)]
  ring

/-- Secant extended across a gap in the support of x². -/
theorem gap (x a b c d l : ℝ) (h : 0 ≤ (x^2-a)*(x^2-b))
    (hc : c^2 = 1+d^2*a*b) (hd : 2*c*d = l^2-d^2*(a+b)) :
    1+(l*x)^2 ≤ (c+d*x^2)^2 := by
  have t : (c+d*x^2)^2-(1+(l*x)^2)=d^2*((x^2-a)*(x^2-b)) := by
    linear_combination hc + x^2 * hd
  apply sub_nonneg.mp
  rw [t]
  exact mul_nonneg (sq_nonneg d) h

theorem project (z h u t r : ℝ) (hu : 0 ≤ u) (hr : 0 ≤ r)
    (mass : z^2+h^2 = u^2) (line : 1+t^2 ≤ r^2) :
    z+t*h ≤ r*u := by
  have g : (z+t*h)^2 ≤ (r*u)^2 := by
    calc
      _ ≤ (1+t^2)*(z^2+h^2) := by nlinarith only [sq_nonneg (t*z-h)]
      _ ≤ _ := by rw [mass, mul_pow]; exact mul_le_mul_of_nonneg_right line (sq_nonneg _)
  by_contra! H
  exact (not_lt_of_ge g) (sq_lt_sq' (by linarith [mul_nonneg hr hu]) H)

/-- Complete dual upper bound over an arbitrary finite pointer alphabet. -/
theorem ceiling {ι : Type} [Fintype ι] (P Q x : ι → ℝ) (a b c d l : ℝ)
    (p : ∀ i, 0 ≤ P i) (q : ∀ i, 0 ≤ Q i)
    (p1 : ∑ i, P i = 1) (q1 : ∑ i, Q i = 1)
    (grid : ∀ i, 0 ≤ (x i ^ 2-a)*(x i ^ 2-b))
    (hc : c^2 = 1+d^2*a*b) (hd : 2*c*d = l^2-d^2*(a+b))
    (hr : ∀ i, 0 ≤ c+d*x i ^ 2) :
    (∑ i, Real.sqrt (P i*Q i)) + l*(∑ i, x i*((P i-Q i)/2)) ≤
    c + d*(∑ i, x i ^ 2*((P i+Q i)/2)) := by
  have total : ∑ i, (P i+Q i)/2 = 1 := by
    rw [← Finset.sum_div, Finset.sum_add_distrib, p1, q1]; norm_num
  calc
    _ ≤ ∑ i, (c+d*x i ^ 2)*((P i+Q i)/2) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_le_sum
      intro i _
      rw [← mul_assoc l]
      exact project _ _ _ _ _ (div_nonneg (add_nonneg (p i) (q i)) (by norm_num)) (hr i)
        (cell _ _ (p i) (q i)) (gap _ _ _ _ _ _ (grid i) hc hd)
    _ = _ := by
      simp_rw [add_mul, mul_assoc d]
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, total, mul_one]

/-- Saturating cell for the dual. -/
theorem tight (u t r : ℝ) (pos : 0 < r) (h : r^2 = 1+t^2) :
    (u/r)^2 + (t*u/r)^2 = u^2 ∧ u/r+t*(t*u/r) = r*u := by
  constructor
  · field_simp
    nlinarith only [congrArg (fun v => u^2*v) h]
  · field_simp
    nlinarith only [congrArg (fun v => u*v) h]

/-- Vanishing of every one-coordinate deletion leaves only full parity.
    A set is the set of coordinates with negative sign. -/
theorem parity {ι : Type} [DecidableEq ι] (g : Finset ι → ℝ)
    (erase : ∀ S i, i ∉ S → g (insert i S) + g S = 0) (S : Finset ι) :
    g S = (-1) ^ S.card * g ∅ := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    rw [Finset.card_insert_of_not_mem hi, pow_succ]
    linarith [erase S i hi]

theorem invisible {ι : Type} [DecidableEq ι] (S : Finset ι) (i : ι) (hi : i ∉ S)
    (w : ℝ) : (-1:ℝ) ^ (insert i S : Finset ι).card * w + (-1:ℝ) ^ S.card * w = 0 := by
  rw [Finset.card_insert_of_not_mem hi, pow_succ]; ring

/-- The signed binomial sum giving the slope of the overlap. -/
theorem factor (n : ℕ) (u v : ℝ) :
    (∑ k ∈ Finset.range (n+1), (-v)^k * u^(n-k) * (n.choose k : ℝ)) = (u-v)^n := by
  rw [← add_pow, sub_eq_add_neg, add_comm]

/-- Rational separation once the two overlap formulae have been supplied. -/
theorem three (D x y v w : ℝ) (hd : D = 9971/50000)
    (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ax : x^2 = (1+3*D^2)^2-(3*D)^2)
    (ay : y^2 = (1-D^2)^2-D^2)
    (av : v^2 = (1-D^2)^3) (aw : w = (x+3*y)/4) :
    v < 940945/1000000 ∧ 940973/1000000 < w := by
  subst D
  have a : 9460066/10000000 < x := by nlinarith only [hx,ax]
  have b : 9392957/10000000 < y := by nlinarith only [hy,ay]
  exact ⟨by nlinarith only [av], by linarith only [a,b,aw]⟩

/-- A uniform bound on the overlap of the next block holds after
    each pair of matching prefixes. This does not assume iid. -/
theorem block {ι κ : Type} [Fintype ι] [Fintype κ]
    (w : ι → ℝ) (r : ι → κ → ℝ) (b : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hr : ∀ i, ∑ j, r i j ≤ b) :
    (∑ i, ∑ j, w i * r i j) ≤ (∑ i, w i)*b := by
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i _
  rw [← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left (hr i) (hw i)

/-- A vanishing calibrated block error plus a constant finite-memory
    domination ratio forces an exponential bound for a single device. -/
theorem decay (A : ℕ → ℝ) (b : ℝ) (pos : 0 ≤ b) (init : A 0 ≤ 1)
    (step : ∀ n, A (n+1) ≤ A n * b) (n : ℕ) : A n ≤ b^n := by
  induction n with
  | zero => simpa using init
  | succ n ih => rw [pow_succ]; exact (step n).trans (mul_le_mul_of_nonneg_right ih pos)

/-- Split by the majority test. The two regional overlaps have been
    bounded by Cauchy-Schwarz, with the correct masses at most one. -/
theorem regional (x y r : ℝ) (hr : 0 ≤ r)
    (hx : x^2 ≤ r^2) (hy : y^2 ≤ r^2) : x+y ≤ 2*r := by
  have a : x ≤ r := by nlinarith
  have b : y ≤ r := by nlinarith
  linarith

/-- Assign the two probabilities according to the majority decision. -/
theorem root_budget (x y r : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    2*r*Real.sqrt (x*y) ≤ r^2*x + y := by
  have h : Real.sqrt (x*y) = Real.sqrt x * Real.sqrt y := Real.sqrt_mul hx y
  rw [h]
  nlinarith only [sq_nonneg (r*Real.sqrt x-Real.sqrt y),
    congrArg (fun a => r^2*a) (Real.sq_sqrt hx), Real.sq_sqrt hy]

/-- The combined error masses control the overlap, including cells of mass zero. -/
theorem majority {ι : Type} [Fintype ι] (x y : ι → ℝ) (r : ℝ)
    (hr : 0 < r) (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (right : ∑ i, x i ≤ 2) (wrong : ∑ i, y i ≤ 2*r^2) :
    ∑ i, Real.sqrt (x i*y i) ≤ 2*r := by
  apply le_of_mul_le_mul_left _ (show 0 < 2*r by positivity)
  rw [Finset.mul_sum]
  refine (Finset.sum_le_sum (fun i _ => root_budget (x i) (y i) r (hx i) (hy i))).trans ?_
  rw [Finset.sum_add_distrib, ← Finset.mul_sum]
  nlinarith only [mul_le_mul_of_nonneg_left right (sq_nonneg r), wrong]

/-- Conditional block overlaps can vary with the entire matching history.
    x and y store the correct and wrong branch masses for each decision.
    The prefix overlap decomposition is an explicit premise. -/
theorem repeated {ι κ : ℕ → Type} [∀ n, Fintype (ι n)] [∀ n, Fintype (κ n)]
    (A : ℕ → ℝ) (w : ∀ n, ι n → ℝ) (x y : ∀ n, ι n → κ n → ℝ)
    (r : ℝ) (hr : 0 < r) (hw : ∀ n i, 0 ≤ w n i)
    (hx : ∀ n i j, 0 ≤ x n i j) (hy : ∀ n i j, 0 ≤ y n i j)
    (right : ∀ n i, ∑ j, x n i j ≤ 2) (wrong : ∀ n i, ∑ j, y n i j ≤ 2*r^2)
    (init : A 0 ≤ 1) (total : ∀ n, ∑ i, w n i = A n)
    (step : ∀ n, A (n+1) = ∑ i, ∑ j, w n i * Real.sqrt (x n i j*y n i j))
    (n : ℕ) : A n ≤ (2*r)^n := by
  apply decay A _ (by positivity) init _ n
  intro m
  rw [step m, ← total m]
  exact block (w m) _ _ (hw m) (fun i =>
    majority (x m i) (y m i) r hr (hx m i) (hy m i) (right m i) (wrong m i))

/-- A union over all sets of block failures. Each nominated set has
    probability bounded by successive conditioning, without independence. -/
theorem votes {Ω : Type} [Fintype Ω] (n h : ℕ) (w : Ω → ℝ) (hw : ∀ x, 0 ≤ w x)
    (fail : Ω → Finset (Fin n) → Prop) [∀ x, DecidablePred (fail x)]
    (bad : Ω → Prop) [DecidablePred bad] (e : ℝ)
    (cover : ∀ x, bad x → ∃ s, fail x s)
    (cap : ∀ s, (∑ x, if fail x s then w x else 0) ≤ e^h) :
    (∑ x, if bad x then w x else 0) ≤ 2^n * e^h := by
  calc
    _ ≤ ∑ x, ∑ s, if fail x s then w x else 0 := by
      apply Finset.sum_le_sum
      intro x _
      have nn : ∀ s ∈ Finset.univ, 0 ≤ (if fail x s then w x else 0) := by
        intro s _
        split <;> simp [hw x]
      split
      next hb =>
        obtain ⟨s,hs⟩ := cover x hb
        have a := Finset.single_le_sum nn (Finset.mem_univ s)
        rwa [if_pos hs] at a
      next => exact Finset.sum_nonneg nn
    _ ≤ _ := by
      rw [Finset.sum_comm]
      have t := Finset.sum_le_sum (s := Finset.univ) (fun s _ => cap s)
      simpa using t

theorem observerNumbers :
    let u : ℝ := 2^32 * (1172009/33554432)^16
    100*u < 211/10^14 ∧ 101*u < (146/10^8)^2 := by
  norm_num

end
#print axioms votes
#print axioms observerNumbers
#print axioms root_budget
#print axioms majority
#print axioms repeated
#print axioms block
#print axioms decay
#print axioms regional
#print axioms cell
#print axioms gap
#print axioms project
#print axioms ceiling
#print axioms tight
#print axioms parity
#print axioms invisible
#print axioms factor
#print axioms three
end Writing
