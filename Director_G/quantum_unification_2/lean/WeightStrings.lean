import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open Finset
namespace WeightStrings

/- Bounds for the number of Gelfand–Tsetlin strings, and how the
   resulting charge estimate enters the three inclusive measurements.
   The branching and Weyl dimension formulae and analytic estimates
   are mathematical inputs, not axioms added to the Lean environment. -/

noncomputable def half (j : ℕ) : ℝ := (j:ℝ)+1/2
noncomputable def wt (u q x : ℝ) : ℝ := (x+u)*(x+u+q)
noncomputable def shift (m : ℕ) (u q x : ℝ) : ℝ :=
  x-3*(m:ℝ)/4+(2*u+q)/8

lemma half_pos (j : ℕ) : 0 < half j := by
  unfold half
  positivity

lemma wt_pos (i : ℕ) {u q : ℝ} (hu : 1/2 ≤ u) (hq : 1 ≤ q) :
    0 ≤ wt u q (half i) := by
  have hi := half_pos i
  unfold wt
  exact mul_nonneg (by linarith) (by linarith)

lemma weight_sum (m : ℕ) (u q : ℝ) :
    (∑ i ∈ range m, wt u q (half i)) =
      m*((m:ℝ)^2/3-1/12+(2*u+q)*m/2+u*(u+q)) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    unfold wt half
    push_cast
    ring

lemma weight_moment (m : ℕ) (u q : ℝ) :
    (∑ i ∈ range m, wt u q (half i) * shift m u q (half i)) =
      m*(m*(q^2-1)/16 + (2*u+q)*(4*u*(u+q)-3)/32) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have step (i : ℕ) : wt u q (half i) * shift (m+1) u q (half i) =
        wt u q (half i) * shift m u q (half i) - wt u q (half i) * (3/4) := by
      unfold shift
      push_cast
      ring
    rw [sum_range_succ]
    simp_rw [step]
    rw [sum_sub_distrib, ih, ← sum_mul, weight_sum]
    unfold shift wt half
    push_cast
    ring

lemma tilt (m : ℕ) {u q : ℝ} (hu : 1/2 ≤ u) (hq : 1 ≤ q) :
    0 ≤ ∑ i ∈ range m, wt u q (half i) * shift m u q (half i) := by
  rw [weight_moment]
  have hn : (0:ℝ) ≤ m := by positivity
  have h₀ : 0 ≤ q^2-1 := by nlinarith
  have h₁ : 0 ≤ 2*u+q := by linarith
  have h₂ : 0 ≤ 4*u*(u+q)-3 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hu)
      (show 0 ≤ u+q by linarith),hu,hq]
  positivity

/- q is the gap of the two middle entries of row four. u and v encode
   their offsets from the edges of the two middle top intervals.
   In this parameterization p=x+u, r=y+v, M=u+v+q. -/
noncomputable def trunc4 (p q r : ℝ) : ℝ :=
  p*q*r*((p+q)*(q+r)/4-(q^2-1)/12)
noncomputable def full4 (p q r : ℝ) : ℝ :=
  p*q*r*(p+q)*(q+r)*(p+q+r)/12

lemma split_row (p q r : ℝ) :
    trunc4 p q r + p*q*r*(q^2-1)/12 =
      p*q*r*(p+q)*(q+r)/4 := by
  unfold trunc4
  ring

lemma count_identity (m l : ℕ) (u q v x y : ℝ) :
    let L := m+(l:ℝ)+u+v+q
    4*full4 (x+u) q (y+v) - L*trunc4 (x+u) q (y+v) =
      q/3 * (wt u q x * shift m u q x * wt v q y +
             wt u q x * (wt v q y * shift l v q y)) +
      L*((x+u)*q*(y+v)*(q^2-1))/12 := by
  dsimp only
  unfold full4 trunc4 wt shift
  ring

theorem two_ends (m l : ℕ) {u q v : ℝ}
    (hu : 1/2 ≤ u) (hq : 1 ≤ q) (hv : 1/2 ≤ v) :
    let L := (m:ℝ)+l+u+v+q
    L * ∑ i ∈ range m, ∑ j ∈ range l,
          trunc4 (half i+u) q (half j+v) ≤
    4 * ∑ i ∈ range m, ∑ j ∈ range l,
          full4 (half i+u) q (half j+v) := by
  intro L
  have hp : 0 ≤ L := by
    have hm : (0:ℝ) ≤ m := by positivity
    have hl : (0:ℝ) ≤ l := by positivity
    unfold L
    linarith
  have hq' : 0 ≤ q := by linarith
  have hq2 : 0 ≤ q^2-1 := by nlinarith
  have X := tilt m hu hq
  have Y := tilt l hv hq
  have U : 0 ≤ ∑ i ∈ range m, wt u q (half i) := sum_nonneg fun i _ => wt_pos i hu hq
  have V : 0 ≤ ∑ j ∈ range l, wt v q (half j) := sum_nonneg fun j _ => wt_pos j hv hq
  have h := mul_nonneg (show 0 ≤ q/3 by linarith)
    (add_nonneg (mul_nonneg X V) (mul_nonneg U Y))
  rw [sum_mul_sum, sum_mul_sum, ← sum_add_distrib, mul_sum] at h
  rw [← sub_nonneg, mul_sum, mul_sum, ← sum_sub_distrib]
  apply h.trans
  apply sum_le_sum
  intro i _
  rw [← sum_add_distrib, mul_sum, mul_sum, mul_sum, ← sum_sub_distrib]
  apply sum_le_sum
  intro j _
  have id := count_identity m l u q v (half i) (half j)
  dsimp only at id
  unfold L
  rw [id]
  have hx : 0 ≤ half i+u := by linarith [half_pos i]
  have hy : 0 ≤ half j+v := by linarith [half_pos j]
  exact le_add_of_nonneg_right (div_nonneg
    (mul_nonneg hp (mul_nonneg (mul_nonneg (mul_nonneg hx hq') hy) hq2)) (by norm_num))

theorem pattern_sum {ι : Type*} (s : Finset ι) {n : ℝ}
    (D R : ι → ℝ) (h : ∀ i ∈ s, (n+4)*R i ≤ 4*D i) :
    (n+4)*(∑ i ∈ s, R i) ≤ 4*(∑ i ∈ s, D i) := by
  rw [mul_sum, mul_sum]
  exact sum_le_sum h

lemma charged_strings {n R D N : ℝ} (count : (n+4)*R ≤ 4*D) (zero : D-N ≤ R) :
    n*R ≤ 4*N := by
  linarith

/- The analytic bound uses the periodized Cauchy kernel and the derivative
   enclosure. 4 is the original spacing between adjacent pattern charges. -/
lemma strip_constant {h p : ℝ} (hh : 398/100 ≤ h) (hp : 0 ≤ p) (hp' : p ≤ 22/7) :
    8*(1+p^2/(3*h^2)) < 10 := by
  have ha : 0 < h := by linarith
  have hb : 0 < 3*h^2 := by positivity
  have h1 : p^2 ≤ (22/7:ℝ)^2 := pow_le_pow_left₀ hp hp' 2
  have h2 : (398/100:ℝ)^2 ≤ h^2 := pow_le_pow_left₀ (by norm_num) hh 2
  have : p^2/(3*h^2) < 1/4 := by
    rw [div_lt_iff₀ hb]
    linarith only [h1,h2]
  linarith

lemma directional {d n R N X : ℝ} (hd : 0 ≤ d) (h : n*R ≤ 4*N)
    (w : |X| ≤ R * (2*n*d) * (3/10) * (5/4)) :
    |X| ≤ 3*d*N := by
  linarith only [w,mul_le_mul_of_nonneg_left h hd]

/- Shifted rows have strictly decreasing entries, and a lower entry fills
   the half-open interval between its two parents. Count the scalar
   completions of the last two rows for consecutive gaps A and B. -/
lemma sum_forward (m : ℕ) (c : ℝ) :
    (∑ i ∈ range m, (c+(i:ℝ))) = m*(c+((m:ℝ)-1)/2) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

lemma sum_backward (m : ℕ) (c : ℝ) :
    (∑ i ∈ range m, (c-(i:ℝ))) = m*(c-((m:ℝ)-1)/2) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

noncomputable def vari (k : ℝ) : ℝ := (k^2-1)/12

lemma square_forward (m : ℕ) (c : ℝ) :
    (∑ i ∈ range m, (c+(i:ℝ))^2) =
      m*((c+((m:ℝ)-1)/2)^2+vari m) := by
  unfold vari
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

lemma square_backward (m : ℕ) (c : ℝ) :
    (∑ i ∈ range m, (c-(i:ℝ))^2) =
      m*((c-((m:ℝ)-1)/2)^2+vari m) := by
  unfold vari
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

lemma product_mid (m : ℕ) (a b : ℝ) :
    (∑ i ∈ range m, (a-(i:ℝ))*(b+i)) =
      m*((a-((m:ℝ)-1)/2)*(b+((m:ℝ)-1)/2)-vari m) := by
  unfold vari
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

noncomputable def full3 (a b : ℝ) := a*b*(a+b)/2
theorem completions_three (A B : ℕ) :
    (∑ i ∈ range A, ∑ k ∈ range B, ((B:ℝ)+i-k)) = full3 A B := by
  simp_rw [sum_backward]
  rw [← mul_sum]
  have regroup (i : ℕ) : (B:ℝ)+i-(B-1)/2 = (B+1)/2+(i:ℝ) := by ring
  simp_rw [regroup, sum_forward]
  unfold full3
  ring

/- For a four-row with three consecutive gaps p,q,r the entries of
   the next row are offsets i,j,k above their lower endpoints. -/
theorem truncated_completions (p q r : ℕ) :
    (∑ j ∈ range q, ∑ i ∈ range p, ∑ k ∈ range r,
      ((q:ℝ)-j+i)*((r:ℝ)+j-k)) = trunc4 p q r := by
  have h (j : ℕ) :
      (∑ i ∈ range p, ∑ k ∈ range r, ((q:ℝ)-j+i)*((r:ℝ)+j-k)) =
       (p:ℝ)*r*((q+(p-1)/2-j)*((r+1)/2+j)) := by
    simp_rw [← mul_sum, sum_backward]
    rw [← sum_mul, sum_forward]
    ring
  simp_rw [h]
  rw [← mul_sum, product_mid]
  unfold trunc4 vari
  ring

lemma full_block (p r : ℕ) (a b : ℝ) :
    let A := a+((p:ℝ)-1)/2
    let B := b-((r:ℝ)-1)/2
    (∑ i ∈ range p, ∑ k ∈ range r, full3 (a+i) (b-k)) =
       (p:ℝ)*r/2*(A*B*(A+B)+vari p*B+vari r*A) := by
  dsimp only
  have norm (x y : ℝ) : full3 x y = (x^2*y + x*y^2)*(1/2) := by
    unfold full3
    ring
  simp_rw [norm, ← sum_mul, sum_add_distrib, ← mul_sum, sum_backward, square_backward,
    ← sum_mul, sum_forward, square_forward]
  ring

set_option maxHeartbeats 1000000 in
theorem full_completions (p q r : ℕ) :
    (∑ j ∈ range q, ∑ i ∈ range p, ∑ k ∈ range r,
      full3 ((q:ℝ)-j+i) ((r:ℝ)+j-k)) = full4 p q r := by
  let a := (q:ℝ)+(p-1)/2
  let b := ((r:ℝ)+1)/2
  have h (j : ℕ) :
      (∑ i ∈ range p, ∑ k ∈ range r, full3 ((q:ℝ)-j+i) ((r:ℝ)+j-k)) =
       (p:ℝ)*r/2*((a-j)*(b+j)*(a+b)+vari p*(b+j)+vari r*(a-j)) := by
    rw [full_block]
    unfold a b
    ring
  simp_rw [h]
  rw [← mul_sum, sum_add_distrib, sum_add_distrib, ← sum_mul, product_mid,
    ← mul_sum, ← mul_sum, sum_forward, sum_backward]
  unfold full4 vari a b
  ring

/- The shifted top-row gaps are m,a,b,l. The two middle entries of
   row four are indexed upward from their lower bounds. At the right
   end we enumerate the same finite interval downwards. -/
noncomputable def patterns (m a b l : ℕ) (fun4 : ℝ → ℝ → ℝ → ℝ) : ℝ :=
  ∑ i ∈ range a, ∑ j ∈ range b, ∑ k ∈ range m, ∑ t ∈ range l,
    fun4 (half k+((a:ℝ)-i-1/2)) ((b:ℝ)+i-j) (half t+((j:ℝ)+1/2))

theorem five_rows (m a b l : ℕ) :
    ((m:ℝ)+a+b+l) * patterns m a b l trunc4 ≤ 4 * patterns m a b l full4 := by
  unfold patterns
  rw [mul_sum, mul_sum]
  apply sum_le_sum
  intro i hi
  rw [mul_sum, mul_sum]
  apply sum_le_sum
  intro j hj
  have ha : (i:ℝ)+1 ≤ a := by
    exact_mod_cast Nat.succ_le_of_lt (mem_range.mp hi)
  have hb : (j:ℝ)+1 ≤ b := by
    exact_mod_cast Nat.succ_le_of_lt (mem_range.mp hj)
  have hi' : (0:ℝ) ≤ i := by positivity
  have hj' : (0:ℝ) ≤ j := by positivity
  have hh := two_ends m l (u:=(a:ℝ)-i-1/2) (q:=(b:ℝ)+i-j) (v:=(j:ℝ)+1/2)
    (by linarith) (by linarith) (by linarith)
  dsimp only at hh
  rw [show (m:ℝ)+l+(a-i-1/2)+(j+1/2)+(b+i-j) = m+a+b+(l:ℝ) by ring] at hh
  exact hh

theorem per_top (m a b l : ℕ) {n N : ℝ}
    (hn : n+4 = (m:ℝ)+a+b+l)
    (z : patterns m a b l full4 - N ≤ patterns m a b l trunc4) :
    n * patterns m a b l trunc4 ≤ 4*N := by
  have h := five_rows m a b l
  rw [← hn] at h
  exact charged_strings h z

/- Sort the five weight entries, permuting the displacements with them.
   The median kills one term. p,q,r,s,t are the traceless displacement. -/
lemma median_bound {a b c d e p q r s t n δ : ℝ}
    (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d)
    (hde : d ≤ e) (he : e ≤ n) (hsum : p+q+r+s+t = 0)
    (hp : |p| ≤ δ) (hq : |q| ≤ δ) (hs : |s| ≤ δ) (ht : |t| ≤ δ) :
    |a*p+b*q+c*r+d*s+e*t| ≤ 2*n*δ := by
  have hδ := (abs_nonneg _).trans hp
  have h : |a*p+b*q+c*r+d*s+e*t| ≤
      (c-a)*δ+(c-b)*δ+(d-c)*δ+(e-c)*δ := by
    rw [show a*p+b*q+c*r+d*s+e*t = (c-a)*(-p)+(c-b)*(-q)+(d-c)*s+(e-c)*t by
      linarith only [congrArg (fun x : ℝ => c*x) hsum]]
    apply (abs_add_le _ _).trans
    apply add_le_add
    · apply (abs_add_le _ _).trans
      apply add_le_add
      · apply (abs_add_le _ _).trans
        apply add_le_add
        · rw [abs_mul, abs_neg, abs_of_nonneg (show 0 ≤ c-a by linarith)]
          exact mul_le_mul_of_nonneg_left hp (by linarith)
        · rw [abs_mul, abs_neg, abs_of_nonneg (show 0 ≤ c-b by linarith)]
          exact mul_le_mul_of_nonneg_left hq (by linarith)
      · rw [abs_mul, abs_of_nonneg (show 0 ≤ d-c by linarith)]
        exact mul_le_mul_of_nonneg_left hs (by linarith)
    · rw [abs_mul, abs_of_nonneg (show 0 ≤ e-c by linarith)]
      exact mul_le_mul_of_nonneg_left ht (by linarith)
  apply h.trans
  rw [← add_mul, ← add_mul, ← add_mul]
  exact mul_le_mul_of_nonneg_right (by linarith) hδ

lemma neutral_shape {d n R N y : ℝ} (hd : 0 ≤ d) (hy : 0 ≤ y)
    (h : n*R ≤ 4*N) (hN : 0 ≤ N) :
    (101/50)*(2*n*d)*R*y ≤ 17*d*N*y := by
  have v := mul_le_mul_of_nonneg_right h (mul_nonneg hd hy)
  have z := mul_nonneg (mul_nonneg hd hN) hy
  linarith only [v,z]

noncomputable def eta (d y : ℝ) := 3*d+(8/3+17*d)*y

theorem whole_error {d y n R N C M E : ℝ} (hd : 0 ≤ d) (hy : 0 ≤ y) (hN : 0 ≤ N)
    (count : n*R ≤ 4*N)
    (hC : |C| ≤ R*(2*n*d)*(3/10)*(5/4))
    (hM : |M| ≤ (8/3)*N*y)
    (hE : |E| ≤ (101/50)*(2*n*d)*R*y) :
    |C+M+E| ≤ eta d y*N := by
  have v := add_le_add (add_le_add (directional hd count hC) hM)
    (hE.trans (neutral_shape hd hy count hN))
  apply (abs_add_le _ _).trans
  apply (add_le_add (abs_add_le C M) (le_refl |E|)).trans
  apply v.trans
  unfold eta
  exact le_of_eq (by ring)

theorem total_error {ι : Type*} (f t : ι → ℝ) (s : Finset ι)
    {e : ℝ} (h : ∀ i ∈ s, |f i| ≤ e*t i) :
    |∑ i ∈ s, f i| ≤ e*∑ i ∈ s, t i := by
  rw [mul_sum]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum h)

/- Y₁,Y₂ are the ideal sums before the two field changes.
   F₁,F₂ are the corresponding perturbed vacuum sums. -/
theorem restore {a b j e Y₁ Y₂ F₁ F₂ C N : ℝ}
    (ha : 0 ≤ a) (hj : 0 ≤ j) (hN : 0 ≤ N)
    (hy : Y₁ ≤ a*Y₂+b*C)
    (hf : 92/1000*N ≤ Y₂)
    (one : |F₁-Y₁| ≤ e*N) (two : |F₂-Y₂| ≤ e*N)
    (budget : (1+a+j)*e ≤ 92/1000*j) :
    F₁ ≤ (a+j)*F₂+b*C := by
  have v := mul_le_mul_of_nonneg_left (abs_le.mp two).1 (add_nonneg ha hj)
  have x := mul_le_mul_of_nonneg_right budget hN
  have y := mul_le_mul_of_nonneg_left hf hj
  linarith only [hy, (abs_le.mp one).2, v, x, y]

lemma joint_budget {a d y : ℝ} (ha : a ≤ 1064633/1000000)
    (hd : 0 ≤ d) (hd' : d ≤ 50/1000000)
    (hy : 0 ≤ y) (hy' : y ≤ 20/1000000) :
    (1+a+47/10000)*eta d y ≤ 92/1000*(47/10000) := by
  have hp : 0 ≤ eta d y := by unfold eta; positivity
  have ht : eta d y ≤ eta (50/1000000) (20/1000000) := by
    have one := mul_le_mul_of_nonneg_left hy' (show 0 ≤ 8/3+17*d by positivity)
    unfold eta
    linarith
  exact (mul_le_mul_of_nonneg_right
      (show 1+a+47/10000 ≤ 1+1064633/1000000+(47:ℝ)/10000 by linarith) hp).trans
    ((mul_le_mul_of_nonneg_left ht (by norm_num)).trans (by unfold eta; norm_num))

lemma alt_error {d y : ℝ} (hd : d ≤ 50/1000000) (hy : y ≤ 20/1000000) :
    (3/10)*92*d+240*y ≤ (618:ℝ)/100000 := by
  linarith

/- Sufficient gain-normalized budget from an observed control cap,
   conditional on the alternative's ideal off response. -/
lemma control_cap {K R z : ℝ} (h : z ≤ 158/1000)
    (hR : R ≤ (51/50)*((100001/100000)*z+(1001/1000)*K))
    (hc : K ≤ R/100) : K ≤ 2/1000 := by
  linarith only [h,hR,hc]

/- Express the gain-normalized hypotheses in the same form as
   ModeCounts. This file can be checked by itself. -/
def compatible (K F R : ℝ) : Prop :=
  (49/50)*((99999/100000)*F - (1001/1000)*K) ≤ R ∧
  R ≤ (51/50)*((100001/100000)*F + (1001/1000)*K)

noncomputable def excess (a b K X Y Z : ℝ) : ℝ :=
  99999/100000 * (50/51*X - (1001/1000)*K) -
  100001/100000 * (a*(50/49*Y + (1001/1000)*K) + b*(50/49*Z + (1001/1000)*K))

theorem prepared_comoving {K X Y Z x y z : ℝ}
    (vk : K ≤ 2/1000)
    (lo : 8769015/1000000 - 618/100000 ≤ x)
    (hi : y ≤ 7507080/1000000 + 618/100000)
    (off : z ≤ 156646/1000000)
    (f : compatible K x X) (g : compatible K y Y) (h : compatible K z Z) :
    34/1000 < excess (1068559/1000000) (119520/1000000) K X Y Z := by
  unfold excess
  linarith only [vk, lo, hi, off, f.1, g.2, h.2]

theorem prepared_physical {K X Y Z x y z : ℝ}
    (vk : K ≤ 2/1000)
    (lo : 8762953/1000000 - 618/100000 ≤ x)
    (hi : y ≤ 7511610/1000000 + 618/100000)
    (off : z ≤ 157568/1000000)
    (f : compatible K x X) (g : compatible K y Y) (h : compatible K z Z) :
    15/1000 < excess (1069333/1000000) (132798/1000000) K X Y Z := by
  unfold excess
  linarith only [vk, lo, hi, off, f.1, g.2, h.2]

#print axioms half_pos
#print axioms wt_pos
#print axioms weight_sum
#print axioms weight_moment
#print axioms tilt
#print axioms split_row
#print axioms count_identity
#print axioms two_ends
#print axioms pattern_sum
#print axioms charged_strings
#print axioms strip_constant
#print axioms directional
#print axioms sum_forward
#print axioms sum_backward
#print axioms square_forward
#print axioms square_backward
#print axioms product_mid
#print axioms completions_three
#print axioms truncated_completions
#print axioms full_block
#print axioms full_completions
#print axioms five_rows
#print axioms per_top
#print axioms median_bound
#print axioms neutral_shape
#print axioms whole_error
#print axioms total_error
#print axioms restore
#print axioms joint_budget
#print axioms alt_error
#print axioms control_cap
#print axioms prepared_comoving
#print axioms prepared_physical

end WeightStrings
