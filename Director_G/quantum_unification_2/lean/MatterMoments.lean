import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Group.ForwardDiff

namespace MatterMoments

/- U85. Traces and finite moments of common-mass gauge matter.
   The physical trace reductions and representation lifts are separate arguments. -/
open Finset

def defect (b w₁ w₂ w₃ : ℝ) : ℝ :=
  575906760*b + 61953*w₁ + 32741*w₂ + 17331*w₃

theorem universal (a h t : ℝ) :
    defect (120*t) (-39600*a+600*h*115)
      (-156600*a-600*h*333-6600*t*666)
      (437400*a+600*h*218+6600*t*654) = 0 := by
  unfold defect
  ring

theorem generators (w₁ w₂ w₃ b : ℝ) (h : defect b w₁ w₂ w₃ = 0) :
    ∃ a j t : ℝ, b=120*t ∧ w₁ = -39600*a+600*j*115 ∧
      w₂ = -156600*a-600*j*333-6600*t*666 ∧
      w₃ = 437400*a+600*j*218+6600*t*654 := by
  let t := b/120
  let a := -(333*w₁+115*(w₂+6600*t*666))/(333*39600+115*156600)
  let j := (w₁+39600*a)/(600*115)
  refine ⟨a,j,t,?_,?_,?_,?_⟩
  · unfold t; ring
  · unfold j; ring
  · unfold j a t; ring
  · have h₀ := universal a j t
    have ha : w₁ = -39600*a+600*j*115 := by unfold j; ring
    have hb : w₂ = -156600*a-600*j*333-6600*t*666 := by unfold j a t; ring
    have ht : b=120*t := by unfold t; ring
    unfold defect at *
    linarith

theorem projection_eliminates (k t x y z : ℝ) :
    115*(x+k+123*t) - 333*(y+k-95*t) + 218*(z+k-210*t)
      = 115*x-333*y+218*z := by ring

def diff : ℕ → (ℤ → ℤ) → ℤ → ℤ
  | 0,f,x => f x
  | n+1,f,x => diff n f (x+1) - diff n f x

theorem product (n : ℕ) (f : ℤ → ℤ) (x : ℤ) :
    diff (n+1) (fun y => y*f y) x =
      x * diff (n+1) f x + ((n:ℤ)+1) * diff n f (x+1) := by
  induction n generalizing x with
  | zero =>
    simp only [diff, Nat.cast_zero]
    ring
  | succ n ih =>
    have e : diff (n+1+1) f x = diff (n+1) f (x+1)-diff (n+1) f x := by rw [diff]
    have g : diff (n+1) f (x+1) = diff n f (x+1+1)-diff n f (x+1) := by rw [diff]
    rw [diff, ih, ih, e, g, Nat.cast_succ]
    ring

theorem zero_const (n : ℕ) (z x : ℤ) :
    diff (n+1) (fun _ => z) x = 0 := by
  induction n generalizing x with
  | zero => simp [diff]
  | succ n ih => rw [diff, ih, ih, sub_self]

theorem below_order {n k : ℕ} (h : k < n) (x : ℤ) :
    diff n (fun y => y^k) x = 0 := by
  induction k generalizing n x with
  | zero =>
    cases n with
    | zero => exact (Nat.lt_irrefl 0 h).elim
    | succ n => simp only [pow_zero, zero_const]
  | succ k ih =>
    cases n with
    | zero => exact (Nat.not_lt_zero _ h).elim
    | succ n =>
      have hh : k < n := Nat.lt_of_succ_lt_succ h
      simp only [pow_succ', product, ih hh, ih (Nat.lt_succ_of_lt hh), mul_zero, add_zero]

theorem at_order (n : ℕ) (x : ℤ) :
    diff n (fun y => y^n) x = (n.factorial : ℤ) := by
  induction n generalizing x with
  | zero => simp [diff]
  | succ n ih =>
    simp only [pow_succ', product, below_order (Nat.lt_succ_self n), ih,
      Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, mul_zero, zero_add]

theorem as_iterate (n : ℕ) (f : ℤ → ℤ) (x : ℤ) :
    diff n f x = (fwdDiff 1)^[n] f x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [diff, ih, ih, Function.iterate_succ_apply']
    rfl

theorem expansion (n k : ℕ) (x : ℤ) :
    diff n (fun y => y^k) x =
      ∑ j ∈ range (n+1), ((-1:ℤ)^(n-j)*n.choose j)*(x+j)^k := by
  rw [as_iterate, fwdDiff_iter_eq_sum_shift]
  simp [zsmul_eq_mul,nsmul_eq_mul]

theorem nine_defects :
    defect 600 (-1841760) (-27302400) (33804000) ≠ 0 ∧
    defect 1200 (1998000) (-45954000) (55224000) ≠ 0 ∧
    defect 240 (449280) (-12787200) (11044800) ≠ 0 ∧
    defect 480 (-1919520) (-22593600) (24026400) ≠ 0 ∧
    defect 1920 (8873280) (-88171200) (57060000) ≠ 0 ∧
    defect 2160 (719280) (-88419600) (90720000) ≠ 0 ∧
    defect 2160 (7173360) (-91400400) (90720000) ≠ 0 ∧
    defect 3600 (16880400) (-145314000) (117720000) ≠ 0 ∧
    defect 3600 (3972240) (-139352400) (117720000) ≠ 0 := by
  norm_num [defect]

theorem first_unmatched (n : ℕ) :
    (∀ j : ℕ, j < 2*n →
      (∑ r ∈ range (2*n+1),
        ((-1:ℤ)^(2*n-r)*(2*n).choose r)*(-(n:ℤ)+r)^j) = 0) ∧
      (∑ r ∈ range (2*n+1),
        ((-1:ℤ)^(2*n-r)*(2*n).choose r)*(-(n:ℤ)+r)^(2*n)) = ((2*n).factorial:ℤ) := by
  constructor
  · intro j hj
    rw [← expansion]
    exact below_order hj _
  · rw [← expansion, at_order]

theorem sixth_moment :
    ∀ j ∈ ({0,2,4,6} : Finset ℕ),
      (2:ℤ)*(15*1^j-6*2^j+3^j)-20*0^j = (if j=6 then 720 else 0) := by
  intro j h
  simp only [Finset.mem_insert,Finset.mem_singleton] at h
  rcases h with rfl|rfl|rfl|rfl <;> norm_num

theorem single_measurement (p q r a b c : ℝ) (h : p ≠ 0 ∨ q ≠ 0) :
    ∃ x y : ℝ, (x ≠ a ∨ y ≠ b) ∧ p*x+q*y+r*c=p*a+q*b+r*c := by
  refine ⟨a+q,b-p,?_,by ring⟩
  rcases h with hp|hq
  · right; intro hz; apply hp; linarith
  · left; intro hz; apply hq; linarith

theorem sm_determinant (b₁ b₂ b₃ : ℝ) :
    (-95*b₃ + 210*b₂) - (123*b₃+210*b₁) + (123*b₂ +95*b₁)
      = -(115*b₁-333*b₂+218*b₃) := by ring


/- For an arbitrary finite number of mass thresholds with sum t = 0. -/
theorem projection_capacity {ι : Type} (s : Finset ι) (t y : ι → ℝ)
    (lo hi : ℝ) (h : ∀ i ∈ s, lo ≤ y i ∧ y i ≤ hi) (hz : ∑ i ∈ s, t i = 0) :
    |∑ i ∈ s, t i*y i| ≤ (∑ i ∈ s, |t i|) * ((hi-lo)/2) := by
  let m := (hi+lo)/2
  have he : ∑ i ∈ s, t i*y i = ∑ i ∈ s, t i*(y i-m) := by
    simp_rw [mul_sub]
    rw [Finset.sum_sub_distrib, ← Finset.sum_mul,hz,zero_mul,sub_zero]
  rw [he,Finset.sum_mul]
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  apply Finset.sum_le_sum
  intro i hi'
  rw [abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  obtain ⟨h1,h2⟩ := h i hi'
  apply abs_le.mpr
  unfold m
  constructor <;> linarith

theorem threshold_translation {ι : Type} (s : Finset ι) (t y : ι → ℝ)
    (m : ℝ) (hz : ∑ i ∈ s, t i = 0) :
    ∑ i ∈ s, t i*(y i-m) = ∑ i ∈ s, t i*y i := by
  simp_rw [mul_sub]
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul,hz,zero_mul,sub_zero]

theorem case_nine {T u v f : ℝ} (h : T=138969/31000+(8/155)*(u-v))
    (h1 : u ≤ T-f) (h2 : 0 ≤ v) : T ≤ (138969/31000-(8/155)*f)/(1-8/155) := by
  have hd : 0 < (1:ℝ)-8/155 := by norm_num
  rw [le_div_iff₀ hd]
  linarith

theorem endpoint_bound (p q t : ℝ) (s : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hp : s ≤ p) (hq : s ≤ q) : s ≤ (1-t)*p + t*q := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht') (sub_nonneg.mpr hp),
    mul_nonneg ht (sub_nonneg.mpr hq)]

#print axioms universal
#print axioms generators
#print axioms projection_eliminates
#print axioms product
#print axioms zero_const
#print axioms below_order
#print axioms at_order
#print axioms as_iterate
#print axioms expansion
#print axioms nine_defects
#print axioms first_unmatched
#print axioms sixth_moment
#print axioms single_measurement
#print axioms sm_determinant
#print axioms projection_capacity
#print axioms threshold_translation
#print axioms case_nine
#print axioms endpoint_bound

end MatterMoments
