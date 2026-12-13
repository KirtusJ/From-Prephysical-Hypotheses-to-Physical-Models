import Retention

/-! Three raw energy windows. Build Retention.olean first, as in review.md. -/
namespace Retention
open Finset
variable {T : Type*} [Fintype T]

theorem raw_scalar (a b h : T → ℝ)
    (U : ℝ) (ha : ∑ t, a t ^ 2 ≤ U) (hb : ∑ t, b t ^ 2 ≤ U) (hh : ∑ t, h t ^ 2 = 1) :
    (∑ t, a t*h t)^2 + (∑ t, b t*h t)^2 ≤ U+|∑ t, a t*b t| := by
  set x := ∑ t, a t*h t
  set y := ∑ t, b t*h t
  set g := ∑ t, a t*b t
  have h1 := sum_mul_sq_le_sq_mul_sq univ (fun t => x*a t+y*b t) h
  have hl : ∑ t, (x*a t+y*b t)*h t = x^2+y^2 := by
    calc
      _ = x*(∑ t, a t*h t)+y*(∑ t, b t*h t) := by
        rw [mul_sum, mul_sum, ← sum_add_distrib]
        apply sum_congr rfl; intros; ring
      _ = _ := by change x*x+y*y=x^2+y^2; ring
  have hr : ∑ t, (x*a t+y*b t)^2 ≤ (x^2+y^2)*U+2*x*y*g := by
    calc
      _ = x^2*(∑ t, a t^2)+y^2*(∑ t, b t^2)+2*x*y*(∑ t, a t*b t) := by
        simp only [mul_sum, ← sum_add_distrib]
        apply sum_congr rfl; intros; ring
      _ ≤ _ := by
        linarith only [mul_le_mul_of_nonneg_left ha (sq_nonneg x),
          mul_le_mul_of_nonneg_left hb (sq_nonneg y)]

  rw [hl,hh,mul_one] at h1
  have hu : 0 ≤ U := le_trans (sum_nonneg (fun _ _ => sq_nonneg _)) ha
  have crossle : 2*x*y*g ≤ (x^2+y^2)*|g| := by
    rcases le_total 0 g with hp|hn
    · rw [abs_of_nonneg hp]
      linarith only [mul_nonneg hp (sq_nonneg (x-y))]
    · rw [abs_of_nonpos hn]
      linarith only [mul_nonpos_of_nonpos_of_nonneg hn (sq_nonneg (x+y))]
  by_contra! hbad
  have pos : 0 < x^2+y^2 := by linarith [abs_nonneg g]
  linarith only [h1,hr,crossle,mul_lt_mul_of_pos_left hbad pos]


variable {L : Type*} [DecidableEq L]

theorem raw_overlap (a b : T → ℝ) (i j : T → L) (s : L → Bool) (z C : ℝ)
    (hz : (∑ t, a t ^ 2) + (∑ t, b t ^ 2) = 2*z)
    (hc : C = 2*z+2*cross a b i j) :
    let g := ∑ t, collapse s a i t * collapse s b j t;
    -z ≤ g ∧ g ≤ C-z := by
  dsimp only
  have ha : ∑ t, collapse s a i t ^2 = ∑ t, a t^2 := by simp [collapse,mul_pow,signsq]
  have hb : ∑ t, collapse s b j t ^2 = ∑ t, b t^2 := by simp [collapse,mul_pow,signsq]
  constructor
  · have hn := sum_mul_sq_le_sq_mul_sq univ (collapse s a i) (collapse s b j)
    rw [ha,hb] at hn
    have hnn : 0 ≤ z := by
      have hh : 0 ≤ (∑ t, a t ^ 2) + (∑ t, b t ^ 2) := by positivity
      linarith
    have hsq : (∑ t, a t ^ 2) * (∑ t, b t ^ 2) ≤ z^2 := by
      rw [show z = ((∑ t, a t ^ 2) + (∑ t, b t ^ 2))/2 by linarith]
      linarith only [sq_nonneg ((∑ t, a t ^ 2) - (∑ t, b t ^ 2))]
    nlinarith only [hn.trans hsq,hnn]
  · have he : ∀ t, 2*(collapse s a i t*collapse s b j t) ≤ a t^2+b t^2+
          4*(if i t=j t then a t*b t else 0) := by
      intro t
      split
      next hij =>
        unfold collapse
        rw [hij,show a t*sign s (j t)*(b t*sign s (j t)) =
          a t*b t*(sign s (j t))^2 by ring, signsq]
        linarith only [sq_nonneg (a t+b t)]
      next =>
        have hn := sq_nonneg (collapse s a i t - collapse s b j t)
        rw [sub_sq] at hn
        have ea : (collapse s a i t)^2=a t^2 := by simp [collapse,mul_pow,signsq]
        have eb : (collapse s b j t)^2=b t^2 := by simp [collapse,mul_pow,signsq]
        rw [ea,eb] at hn
        linarith
    have ht := sum_le_sum (s := univ) (fun t _ => he t)
    rw [← mul_sum, sum_add_distrib, sum_add_distrib, ← mul_sum, hz] at ht
    unfold cross at hc
    linarith


theorem chord {S : Type*} [Fintype S] (g : S → ℝ) (z C : ℝ)
    (hz : 0 ≤ z) (hc : 0 < C)
    (hm : ∑ s, g s = (Fintype.card S : ℝ)*(C/2-z))
    (hi : ∀ s, -z ≤ g s ∧ g s ≤ C-z) :
    ∑ s, |g s| ≤ (Fintype.card S : ℝ) * max (C/2) (z-C/2) := by
  rcases le_total C z with h|h
  · rw [max_eq_right (by linarith : C/2 ≤ z-C/2)]
    simp_rw [show ∀ s, |g s| = -g s from fun s =>
      abs_of_nonpos (by linarith only [h,(hi s).2]), sum_neg_distrib, hm]
    exact le_of_eq (by ring)
  · rw [max_eq_left (by linarith : z-C/2 ≤ C/2)]
    have ht : ∀ s, C * |g s| ≤ (C-2*z)*g s + 2*z*(C-z) := by
      intro s
      rcases le_total 0 (g s) with ha|ha
      · rw [abs_of_nonneg ha]
        linarith only [mul_nonneg hz (sub_nonneg.mpr (hi s).2)]
      · rw [abs_of_nonpos ha]
        linarith only [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (hi s).1)]
    have hx := sum_le_sum (s := univ) (fun s _ => ht s)
    rw [← mul_sum,sum_add_distrib,← mul_sum,hm,sum_const,card_univ,nsmul_eq_mul] at hx
    apply le_of_mul_le_mul_left _ hc
    linarith only [hx]

variable [Fintype L]
theorem raw_window (a b h : T → ℝ) (i j : T → L) (U z C : ℝ)
    (ha : ∑ t, a t ^ 2 ≤ U) (hb : ∑ t, b t ^ 2 ≤ U) (hh : ∑ t, h t ^ 2 = 1)
    (hz : (∑ t, a t ^ 2) + (∑ t, b t ^ 2) = 2*z)
    (hc : C = 2*z+2*cross a b i j) (hp : 0 < C) :
    modes a h i + modes b h j ≤ U + max (C/2) (z-C/2) := by
  let g := fun s : L → Bool => ∑ t, collapse s a i t * collapse s b j t
  let d := fun s : L → Bool =>
    (∑ t, collapse s a i t*h t)^2 + (∑ t, collapse s b j t*h t)^2
  let n : ℝ := Fintype.card (L → Bool)
  have hn : 0 < n := by unfold n; positivity
  have hg : ∑ s, g s = n*(C/2-z) := by
    unfold g n
    rw [cmean, hc]
    ring
  have hd : ∑ s, d s = n*(modes a h i + modes b h j) := by
    unfold d
    rw [sum_add_distrib,projectmean,projectmean,← mul_add]
  have hnn : 0 ≤ z := by
    have hh' : 0 ≤ (∑ t, a t ^ 2) + (∑ t, b t ^ 2) := by positivity
    linarith
  have ht := chord g z C hnn hp hg (fun s => raw_overlap a b i j s z C hz hc)
  have he : ∀ s, d s ≤ U+|g s| := by
    intro s
    exact raw_scalar _ _ h U (by simpa [collapse,mul_pow,signsq] using ha)
      (by simpa [collapse,mul_pow,signsq] using hb) hh
  have hx := sum_le_sum (s := univ) (fun s _ => he s)
  rw [hd,sum_add_distrib,sum_const,card_univ,nsmul_eq_mul] at hx
  apply le_of_mul_le_mul_left _ hn
  rw [mul_add n U]
  exact hx.trans (add_le_add le_rfl ht)

theorem box (U z C L : ℝ) (hl : L ≤ U) (hz : z ≤ U)
    (hc : L ≤ C) (hu : C ≤ U) : U + max (C/2) (z-C/2) ≤ 2*U-L/2 := by
  rw [add_max]
  exact max_le (by linarith) (by linarith)

theorem crossing (p q e : ℝ) (hp : 0 < p) (hq : q ≤ p) :
    (2*(1+e)-(1-e)/2)*p+(1-e)/2*q < 2*(1-e)*p ↔
    e < (p-q)/(9*p-q) := by
  rw [lt_div_iff₀ (by linarith : 0 < 9*p-q)]
  constructor <;> intro h <;> linarith only [h]

#print axioms raw_window
#print axioms box
#print axioms crossing
end Retention
