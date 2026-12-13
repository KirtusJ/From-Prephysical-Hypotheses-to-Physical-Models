import Mathlib

/-! Coherent compression of two real, single-label arms.
    The sign functions are a proof device. No physical relabeling is required. -/
namespace Retention
open Finset

variable {T L : Type*} [Fintype T] [Fintype L] [DecidableEq L]

def sign (s : L → Bool) (l : L) : ℝ := if s l then 1 else -1

omit [Fintype L] [DecidableEq L] in
theorem signsq (s : L → Bool) (l : L) : (sign s l)^2 = 1 := by
  unfold sign
  split <;> norm_num

def flip (i : L) (s : L → Bool) := fun k => if k=i then !(s k) else s k

theorem signmean (i j : L) :
    ∑ s : L → Bool, sign s i * sign s j =
    if i=j then (Fintype.card (L → Bool) : ℝ) else 0 := by
  by_cases h : i=j
  · subst j
    simp [← sq, signsq]
  rw [if_neg h]
  have inv : Function.Involutive (flip i) := by
    intro s
    funext k
    by_cases hk : k=i <;> simp [flip,hk]
  let e : Equiv.Perm (L → Bool) := Function.Involutive.toPerm _ inv
  have he := Equiv.sum_comp e (fun s => sign s i * sign s j)
  have hn : ∀ s, sign (e s) i * sign (e s) j = -(sign s i * sign s j) := by
    intro s
    change sign (flip i s) i * sign (flip i s) j = _
    cases hi : s i <;> cases hj : s j <;> simp [sign,flip, Ne.symm h, hi,hj]
  simp only [hn, sum_neg_distrib] at he
  linarith

def cross (a b : T → ℝ) (i j : T → L) :=
  ∑ t, if i t=j t then a t*b t else 0

def collapse (s : L → Bool) (a : T → ℝ) (i : T → L) :=
  fun t => a t * sign s (i t)

def modes (a h : T → ℝ) (i : T → L) :=
  ∑ l : L, (∑ t, if i t=l then a t*h t else 0)^2

theorem cmean (a b : T → ℝ) (i j : T → L) :
    ∑ s : L → Bool, (∑ t, collapse s a i t * collapse s b j t) =
      (Fintype.card (L → Bool) : ℝ) * cross a b i j := by
  rw [sum_comm, cross, mul_sum]
  refine sum_congr rfl fun t _ => ?_
  have hr : ∀ s, collapse s a i t * collapse s b j t =
      (a t*b t)*(sign s (i t)*sign s (j t)) := by
    intro s; unfold collapse; ring
  simp only [hr, ← mul_sum, signmean]
  split <;> ring

theorem projectmean (a h : T → ℝ) (i : T → L) :
    ∑ s : L → Bool, (∑ t, collapse s a i t * h t)^2 =
      (Fintype.card (L → Bool) : ℝ) * modes a h i := by
  let v := fun l : L => ∑ t, if i t=l then a t*h t else 0
  have aux : ∀ s, (∑ t, collapse s a i t * h t) =
                         ∑ l, collapse s v id l := by
    intro s
    unfold collapse
    simp only [v, id, sum_mul, ite_mul, zero_mul]
    rw [sum_comm (s := (univ : Finset L))]
    simp [mul_right_comm]
  have hc := cmean (T := L × L) (fun r => v r.1) (fun r => v r.2) Prod.fst Prod.snd
  rw [show cross (fun r : L × L => v r.1) (fun r => v r.2) Prod.fst Prod.snd = modes a h i by simp [cross,Fintype.sum_prod_type,modes,v,sq]] at hc
  simp only [aux, sq, sum_mul_sum]
  simpa only [Fintype.sum_prod_type, collapse,id] using hc


omit [Fintype L] [DecidableEq L] in
theorem scalar (a b h : T → ℝ)
    (ha : ∑ t, a t ^ 2 = 1) (hb : ∑ t, b t ^ 2 = 1) (hh : ∑ t, h t ^ 2 = 1) :
    (∑ t, a t*h t)^2 + (∑ t, b t*h t)^2 ≤ 1+|∑ t, a t*b t| := by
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
  have hr : ∑ t, (x*a t+y*b t)^2 = x^2+y^2+2*x*y*g := by
    calc
      _ = x^2*(∑ t, a t^2)+y^2*(∑ t, b t^2)+2*x*y*(∑ t, a t*b t) := by
        simp only [mul_sum, ← sum_add_distrib]
        apply sum_congr rfl; intros; ring
      _ = _ := by rw [ha,hb,mul_one,mul_one]
  rw [hl,hr,hh,mul_one] at h1
  have crossle : 2*x*y*g ≤ (x^2+y^2)*|g| := by
    rcases le_total 0 g with hp|hn
    · rw [abs_of_nonneg hp]
      linarith only [mul_nonneg hp (sq_nonneg (x-y))]
    · rw [abs_of_nonpos hn]
      linarith only [mul_nonpos_of_nonpos_of_nonneg hn (sq_nonneg (x+y))]
  by_contra! hbad
  have pos : 0 < x^2+y^2 := by linarith [abs_nonneg g]
  linarith only [h1,crossle,mul_lt_mul_of_pos_left hbad pos]

omit [Fintype L] in
theorem signed_score (a b h : T → ℝ) (i j : T → L)
    (ha : ∑ t, a t^2=1) (hb : ∑ t, b t^2=1) (hh : ∑ t, h t^2=1)
    (s : L → Bool) :
    let g := ∑ t, collapse s a i t * collapse s b j t;
    let d := (∑ t, collapse s a i t * h t)^2 + (∑ t, collapse s b j t * h t)^2;
    -1 ≤ g ∧ g ≤ 1 + 2*cross a b i j ∧ d ≤ 1 + |g| := by
  have na : ∑ t, collapse s a i t ^2 = 1 := by simp [collapse,mul_pow,signsq,ha]
  have nb : ∑ t, collapse s b j t ^2 = 1 := by simp [collapse,mul_pow,signsq,hb]
  refine ⟨?_,?_,scalar _ _ _ na nb hh⟩
  · have hn := sum_mul_sq_le_sq_mul_sq univ (collapse s a i) (collapse s b j)
    rw [na,nb] at hn
    nlinarith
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
    rw [← mul_sum, sum_add_distrib, sum_add_distrib, ← mul_sum, ha, hb] at ht
    unfold cross
    linarith

omit [Fintype T] [Fintype L] [DecidableEq L] in
theorem combine {S : Type*} [Fintype S] (d g : S → ℝ) (r m : ℝ)
    (hn : 0 < (Fintype.card S : ℝ))
    (hg : ∑ s, g s = -((Fintype.card S : ℝ)*r))
    (hd : ∑ s, d s = (Fintype.card S : ℝ)*m)
    (all : ∀ s, -1 ≤ g s ∧ g s ≤ 1-2*r ∧ d s ≤ 1+|g s|) :
    m ≤ 3/2 + |1/2-r| := by
  rcases le_total (1/2) r with hi|lo
  · rw [abs_of_nonpos (by linarith : 1/2-r ≤ 0)]
    have he : ∀ s, d s ≤ 1 - g s := by
      intro s
      obtain ⟨_,u,v⟩ := all s
      rw [abs_of_nonpos (by linarith : g s ≤ 0)] at v
      linarith
    have ht := sum_le_sum (s := (univ : Finset S)) (fun s _ => he s)
    rw [sum_sub_distrib,hd,hg,sum_const,card_univ,nsmul_eq_mul,mul_one] at ht
    change (Fintype.card S : ℝ)*m ≤ (Fintype.card S : ℝ) - -((Fintype.card S : ℝ)*r) at ht
    apply le_of_mul_le_mul_left _ hn
    linarith
  · rw [abs_of_nonneg (by linarith : 0 ≤ 1/2-r)]
    have he : ∀ s, (1-r)*d s ≤ (2-3*r)-r*g s := by
      intro s
      obtain ⟨w,u,v⟩ := all s
      have hw := mul_le_mul_of_nonneg_left v (show 0 ≤ 1-r by linarith)
      rcases le_total 0 (g s) with he|he
      · rw [abs_of_nonneg he] at hw
        linarith
      · rw [abs_of_nonpos he] at hw
        linarith only [hw,mul_nonneg (show 0 ≤ 1-2*r by linarith)
          (show 0 ≤ 1+g s by linarith)]
    have ht := sum_le_sum (s := (univ : Finset S)) (fun s _ => he s)
    rw [← mul_sum,sum_sub_distrib,← mul_sum,hd,hg,sum_const,card_univ,nsmul_eq_mul] at ht
    change (1-r)*((Fintype.card S : ℝ)*m) ≤ (Fintype.card S : ℝ)*(2-3*r)-r*(-((Fintype.card S : ℝ)*r)) at ht
    apply le_of_mul_le_mul_left _ (mul_pos hn (show 0 < 1-r by linarith))
    linarith

theorem retained (a b h : T → ℝ) (i j : T → L)
    (ha : ∑ t, a t^2=1) (hb : ∑ t, b t^2=1) (hh : ∑ t, h t^2=1) :
    modes a h i + modes b h j ≤ 3/2 + |cross a b i j + 1/2| := by
  let r := -(cross a b i j)
  let g := fun s : L → Bool => ∑ t, collapse s a i t * collapse s b j t
  let d := fun s : L → Bool =>
    (∑ t, collapse s a i t*h t)^2 + (∑ t, collapse s b j t*h t)^2
  let m := modes a h i + modes b h j
  let n : ℝ := Fintype.card (L → Bool)
  have hn : 0 < n := by unfold n; positivity
  have hg : ∑ s, g s = -(n*r) := by unfold g r; rw [cmean,mul_neg,neg_neg]
  have hd : ∑ s, d s = n*m := by
    unfold d
    rw [sum_add_distrib,projectmean,projectmean,← mul_add]
  have all : ∀ s, -1 ≤ g s ∧ g s ≤ 1-2*r ∧ d s ≤ 1+|g s| := by
    intro s
    simpa only [r, mul_neg,sub_neg_eq_add] using signed_score a b h i j ha hb hh s
  change m ≤ 3/2+|cross a b i j + 1/2|
  rw [show cross a b i j + 1/2 = 1/2-r by unfold r; ring]
  exact combine d g r m hn hg hd all

section Cyclic
variable {G : Type*} [Fintype G] [AddGroup G]

omit [DecidableEq L] in
/-- For arbitrary time-indexed real label arrays the sum of all cyclic
    overlaps equals the sum over labels of squared time sums. -/
theorem totalOverlap (a : G → L → ℝ) :
    ∑ d, (∑ t, ∑ l, a t l * a (t+d) l) =
      ∑ l, (∑ t, a t l)^2 := by
  rw [sum_comm]
  simp only [sq, sum_mul]
  rw [sum_comm (s := (univ : Finset L))]
  refine sum_congr rfl fun t _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun l _ => ?_
  rw [← mul_sum]
  exact congrArg (fun y : ℝ => a t l*y)
    (Equiv.sum_comp (Equiv.addLeft t) (fun x => a x l))

def overlap (a : G → ℝ) (i : G → L) (d : G) :=
  ∑ t, ∑ l, (if i t = l then a t else 0) *
                  (if i (t+d) = l then a (t+d) else 0)

theorem flat (a : G → ℝ) (i : G → L) (q : ℝ) :
    modes a (fun _ => q) i = q^2 * ∑ d, overlap a i d := by
  have he := totalOverlap (fun t l => if i t=l then a t else 0)
  unfold modes overlap
  rw [he, mul_sum]
  refine sum_congr rfl fun l _ => ?_
  rw [← mul_pow,mul_comm q,sum_mul]
  simp only [ite_mul, zero_mul]

theorem cyclicBound (a b : G → ℝ) (i j : G → L)
    (ha : ∑ t, a t^2=1) (hb : ∑ t, b t^2=1)
    (hc : cross a b i j = -(1/2)) :
    (∑ d, (overlap a i d + overlap b j d)) ≤
      (Fintype.card G : ℝ) * (3/2) := by
  let n : ℝ := Fintype.card G
  have hn : 0 < n := by unfold n; positivity
  let q := Real.sqrt n⁻¹
  have hq : q^2 = n⁻¹ := Real.sq_sqrt (by positivity)
  have hh : (∑ _ : G, q^2) = 1 := by
    rw [sum_const,card_univ,nsmul_eq_mul,hq]
    exact mul_inv_cancel₀ hn.ne'
  have hi := retained a b (fun _ => q) i j ha hb hh
  rw [flat, flat, ← mul_add,hq,hc,neg_add_cancel,abs_zero,add_zero] at hi
  rw [sum_add_distrib]
  exact (inv_mul_le_iff₀ hn).mp hi

end Cyclic
/-- Any calibrated bound on the mean contribution of the nonconstant
    spectrum transfers to the overlap. The Fourier step is external. -/
theorem spectral (zero rest r beta : ℝ) (hz : zero ≤ 3/4)
    (ht : zero + rest = 1) (hb : beta ≤ 1) (hr : r ≤ zero + beta*rest) :
    r ≤ (3+beta)/4 := by
  linarith only [hr,ht,mul_nonneg (sub_nonneg.mpr hz) (sub_nonneg.mpr hb),
    congrArg (fun z : ℝ => beta*z) ht]

#print axioms spectral
#print axioms cyclicBound
#print axioms retained
end Retention
