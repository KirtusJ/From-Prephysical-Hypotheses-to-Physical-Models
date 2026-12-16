import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FinCases
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.IntervalCases

namespace SplitTest

/-! Selected parts of the obstruction at Gram entry 195.
The first six columns are rational, with normalization roots of square two. -/

open Matrix
open scoped Matrix

theorem squares (x : ℤ) :
    (x%2=0 ∧ (x^2%16=0 ∨ x^2%16=4)) ∨
    (x%2=1 ∧ (x^2%16=1 ∨ x^2%16=9)) := by
  have hx : x = x%8 + 8*(x/8) := by omega
  have he : x^2 = (x%8)^2 + 16*((x%8)*(x/8)+4*(x/8)^2) := by
    linear_combination (x+(x%8)+8*(x/8))*hx
  have h0 : (x%8)^2 = 0 ∨ (x%8)^2 = 1 ∨ (x%8)^2 = 4 ∨
      (x%8)^2 = 9 ∨ (x%8)^2 = 16 ∨ (x%8)^2 = 25 ∨ (x%8)^2=36 ∨ (x%8)^2=49 := by
    have hr : ∀ a : ℤ, 0 ≤ a → a < 8 → a^2 = 0 ∨ a^2 = 1 ∨ a^2 = 4 ∨ a^2 = 9 ∨
        a^2 = 16 ∨ a^2=25 ∨ a^2=36 ∨ a^2=49 := by
      intro a ha hb
      interval_cases a <;> norm_num
    exact hr _ (by omega) (by omega)
  have hm : x^2 % 2 = x % 2 := by
    have he2 : x^2=x%2 + 2*((x%2)*(x/2)*2+2*(x/2)^2) := by
      have hr : x=x%2+2*(x/2) := by omega
      have hs : (x%2)^2=x%2 := by
        rcases (show x%2=0 ∨ x%2=1 by omega) with hh|hh <;> rw [hh] <;> norm_num
      linear_combination (x+x%2+2*(x/2))*hr+hs
    omega
  omega

set_option maxHeartbeats 1200000 in
theorem descent (x y z d : ℤ) (h : x^2+y^2+2*z^2=14*d^2) :
    x%2=0 ∧ y%2=0 ∧ z%2=0 ∧ d%2=0 := by
  have hx := squares x
  have hy := squares y
  have hz := squares z
  have hd := squares d
  omega

theorem impossible_int (d : ℤ) (hp : 0 < d) (x y z : ℤ)
    (h : x^2+y^2+2*z^2 = 14*d^2) : False := by
  obtain ⟨a,b,c,e⟩ := descent x y z d h
  have hx : x = 2*(x/2) := by omega
  have hy : y = 2*(y/2) := by omega
  have hz : z = 2*(z/2) := by omega
  have hd : d = 2*(d/2) := by omega
  rw [hx,hy,hz,hd] at h
  exact impossible_int (d/2) (by omega) (x/2) (y/2) (z/2) (by linarith)
termination_by d.toNat
decreasing_by omega

theorem impossible_rat (x y z : ℚ) (h : x^2+y^2+2*z^2=14) : False := by
  have px := x.den_pos
  have py := y.den_pos
  have pz := z.den_pos
  apply impossible_int ((x.den:ℤ)*y.den*z.den) (by positivity)
      (x.num*y.den*z.den) ((x.den:ℤ)*y.num*z.den) ((x.den:ℤ)*y.den*z.num)
  apply (Int.cast_injective : Function.Injective (fun a : ℤ => (a:ℚ)))
  push_cast
  rw [← x.mul_den_eq_num,← y.mul_den_eq_num,← z.mul_den_eq_num]
  linear_combination ((x.den:ℚ)*y.den*z.den)^2*h

abbrev V := Fin 8 → ℚ
abbrev Six := Matrix (Fin 6) (Fin 6) ℚ

theorem dot_pos (v : V) (h : v ≠ 0) : v ⬝ᵥ v ≠ 0 := by
  intro he
  have h0 := (Finset.sum_eq_zero_iff_of_nonneg
    (s:=Finset.univ) (f:=fun i => v i * v i)
    (fun i _ => mul_self_nonneg (v i))).mp he
  apply h
  ext i
  simpa using h0 i (Finset.mem_univ i)

def reflect (r v : V) : V := v - ((2 * (r ⬝ᵥ v)) / (r ⬝ᵥ r)) • r

theorem isometry (r v w : V) (h : r ≠ 0) :
    reflect r v ⬝ᵥ reflect r w = v ⬝ᵥ w := by
  have he := dot_pos r h
  simp only [reflect, sub_dotProduct, dotProduct_sub, smul_dotProduct,
             dotProduct_smul, smul_eq_mul, dotProduct_comm v r]
  field_simp
  ring

theorem align_one (u v : V) (h : u ⬝ᵥ u = v ⬝ᵥ v) :
    ∃ f : V → V, f u = v ∧ (∀ x y, f x ⬝ᵥ f y = x ⬝ᵥ y) ∧
      (∀ w, u ⬝ᵥ w = v ⬝ᵥ w → f w = w) := by
  by_cases huv : u=v
  · exact ⟨id,huv,fun _ _ => rfl,fun _ _ => rfl⟩
  have hne : u-v ≠ 0 := sub_ne_zero.mpr huv
  refine ⟨reflect (u-v), ?_, fun x y => isometry _ x y hne, ?_⟩
  · have hx : 2*((u-v) ⬝ᵥ u) = (u-v) ⬝ᵥ (u-v) := by
      simp only [sub_dotProduct,dotProduct_sub,dotProduct_comm v u,h]
      ring
    unfold reflect
    rw [hx,div_self (dot_pos _ hne), one_smul, sub_sub_cancel]
  · intro w hw
    simp [reflect,sub_dotProduct,hw]

def diag : Six :=
  !![1,0,0,0,0,0; 0,1,0,0,0,0; 0,0,1,0,0,0; 0,0,0,1,0,0;
     0,0,0,0,2,0; 0,0,0,0,0,14]

def axes : Fin 6 → V :=
  ![![1,0,0,0,0,0,0,0], ![0,1,0,0,0,0,0,0], ![0,0,1,0,0,0,0,0],
    ![0,0,0,1,0,0,0,0], ![0,0,0,0,1,1,0,0], ![0,0,0,0,0,0,0,0]]

theorem axes_dot : ∀ i j : Fin 6, i.val<5 → j.val<5 →
    axes i ⬝ᵥ axes j = diag i j := by
  decide +kernel

theorem align (A : Fin 6 → V) (h : ∀ i j, A i ⬝ᵥ A j = diag i j)
    (k : ℕ) (hk : k ≤ 5) :
    ∃ B : Fin 6 → V, (∀ i j, B i ⬝ᵥ B j = diag i j) ∧
      (∀ i : Fin 6, i.val < k → B i = axes i) := by
  induction k with
  | zero => exact ⟨A,h,fun i hi => by omega⟩
  | succ k ih =>
    obtain ⟨B,hb,he⟩ := ih (by omega)
    let p : Fin 6 := ⟨k,by omega⟩
    have hp : p.val < 5 := hk
    obtain ⟨f,hf,isom,fixes⟩ := align_one (B p) (axes p)
      ((hb p p).trans (axes_dot p p hp hp).symm)
    refine ⟨fun j => f (B j), fun i j => (isom _ _).trans (hb i j), ?_⟩
    intro i hi
    change f (B i) = axes i
    by_cases h0 : i=p
    · rw [h0,hf]
    have hlt : i.val ≠ k := fun eq => h0 (Fin.ext eq)
    have hi' : i.val < k := by omega
    rw [fixes (B i) (by rw [hb, he i hi', axes_dot p i hp (by omega)]),he i hi']

theorem perpendicular (w : V)
    (h : ∀ i : Fin 6, i.val < 5 → w ⬝ᵥ axes i = 0) (hn : w ⬝ᵥ w = 14) : False := by
  have a := h 0 (by decide)
  have b := h 1 (by decide)
  have c := h 2 (by decide)
  have d := h 3 (by decide)
  have e := h 4 (by decide)
  simp [axes,dotProduct,Fin.sum_univ_succ] at a b c d e hn
  apply impossible_rat (w 6) (w 7) (w 4)
  rw [show w 5 = -w 4 by linarith] at hn
  simp [a,b,c,d] at hn
  linarith

theorem no_axes (A : Fin 6 → V) (h : ∀ i j, A i ⬝ᵥ A j = diag i j) : False := by
  obtain ⟨B,hb,he⟩ := align A h 5 (by decide)
  apply perpendicular (B 5)
  · intro i hi
    rw [← he i hi,hb]
    fin_cases i <;> first | decide | contradiction
  · rw [hb]
    rfl

def exampleGram : Six :=
  !![6,-6,-6,0,1,2; -6,8,0,0,0,-2; -6,0,32,-3,-4,-2;
     0,0,-3,2,0,0; 1,0,-4,0,2,1; 2,-2,-2,0,1,2]

def T : Six :=
  !![1/2,0,0,0,0,-1/2; 0,0,0,1/2,1/2,0; 0,0,0,1/2,-1/2,0;
     1/2,1/2,0,0,-2/3,5/6; 1,1,0,0,-1/3,-1/3; 8,6,2,3,0,0]

def half : Six :=
  !![2,-2,-2,0,0,0;
     1/2,0,-7/2,1,1,1/2;
     -1/2,0,1/2,1,-1,-1/2;
     1,-2/3,-2,0,0,1;
     -1,8/3,-4,0,0,-1;
     0,0,7,0,0,0]

set_option maxHeartbeats 2000000 in
theorem first_half : T * exampleGram = half := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.mul_apply, T, exampleGram, half, Fin.sum_univ_succ]

set_option maxHeartbeats 2000000 in
theorem diagonalize : T * exampleGram * Tᵀ = diag := by
  rw [first_half]
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.mul_apply, T, half, diag, Fin.sum_univ_succ]

theorem no_visible (X : Matrix (Fin 8) (Fin 6) ℚ) (h : Xᵀ * X = exampleGram) : False := by
  let Y := X * Tᵀ
  have hy : Yᵀ * Y = diag := by
    unfold Y
    rw [transpose_mul,transpose_transpose,← Matrix.mul_assoc,Matrix.mul_assoc T,h]
    exact diagonalize
  apply no_axes Yᵀ
  intro i j
  change (Yᵀ*Y) i j = _
  rw [hy]
abbrev Frame := Matrix (Fin 8) (Fin 6) ℚ

theorem positive (v : V) (h : v ≠ 0) : 0 < v ⬝ᵥ v :=
  lt_of_le_of_ne (Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)) (dot_pos _ h).symm

theorem no_room (v w : V) (m n : ℕ)
    (hw : w ⬝ᵥ w = (m:ℚ)*n) (u : V) (hv : v ⬝ᵥ u ≠ 0)
    (h : (v ⬝ᵥ v) + (w ⬝ᵥ w) = m) : w = 0 := by
  have hn : v ≠ 0 := by intro e; apply hv; simp [e]
  have hv' := positive v hn
  have he : n = 0 := by
    by_contra ha
    have h1 : (1:ℚ) ≤ n := by exact_mod_cast (show 1 ≤ n by omega)
    nlinarith [show (0:ℚ) ≤ m by positivity]
  by_contra hne
  subst n
  simp at hw
  exact dot_pos w hne hw

theorem small_columns (X W : Frame)
    (h : Xᵀ * X + Wᵀ * W = exampleGram)
    (hr : ∀ i : Fin 6, 3 ≤ i.val → Wᵀ i = 0)
    (he : ∃ n : ℕ, Wᵀ 1 ⬝ᵥ Wᵀ 1 = 8*n)
    (hp : ∃ n : ℕ, (Wᵀ 0 + Wᵀ 1) ⬝ᵥ (Wᵀ 0 + Wᵀ 1) = 2*n) :
    Wᵀ 0 = 0 ∧ Wᵀ 1 = 0 := by
  have hg (i j : Fin 6) :
      (Xᵀ i ⬝ᵥ Xᵀ j) + (Wᵀ i ⬝ᵥ Wᵀ j) = exampleGram i j :=
    congrArg (fun D : Six => D i j) h
  obtain ⟨n,hn⟩ := he
  obtain ⟨m,hm⟩ := hp
  have hw : Wᵀ 1 = 0 := by
    apply no_room (Xᵀ 1) _ 8 n (by simpa using hn) (Xᵀ 5)
    · have h15 := hg 1 5
      rw [hr 5 (by decide), dotProduct_zero, add_zero] at h15
      rw [h15]
      decide
    · simpa [exampleGram] using hg 1 1
  have hs : Wᵀ 0 + Wᵀ 1 = 0 := by
    apply no_room (Xᵀ 0 + Xᵀ 1) _ 2 m (by simpa using hm) (Xᵀ 4)
    · have h04 := hg 0 4
      have h14 := hg 1 4
      rw [hr 4 (by decide), dotProduct_zero, add_zero] at h04 h14
      rw [add_dotProduct,h04,h14]
      change (1:ℚ)+0 ≠ 0
      norm_num
    · have h00 := hg 0 0
      have h01 := hg 0 1
      have h10 := hg 1 0
      have h11 := hg 1 1
      norm_num [exampleGram, add_dotProduct, dotProduct_add] at h00 h01 h10 h11 ⊢
      linarith
  exact ⟨by simpa [hw] using hs, hw⟩

def offset (u v w : V) : ℝ :=
  -12 - 2 * (((u ⬝ᵥ v) + (u ⬝ᵥ w) + (v ⬝ᵥ w) : ℚ) : ℝ)

theorem no_shift (X W : Frame) (d : V)
    (h : Xᵀ * X + Wᵀ * W = exampleGram)
    (hr : ∀ i : Fin 6, 3 ≤ i.val → Wᵀ i = 0)
    (he : ∃ n : ℕ, Wᵀ 1 ⬝ᵥ Wᵀ 1 = 8*n)
    (hp : ∃ n : ℕ, (Wᵀ 0 + Wᵀ 1) ⬝ᵥ (Wᵀ 0 + Wᵀ 1) = 2*n)
    (hn : ∀ i, 15 * Wᵀ 0 i + 12 * Wᵀ 1 i + 3 * Wᵀ 2 i + d i = 0)
    (x C : Fin 4 → ℝ) (s : ℝ) (hs : s ≠ 0)
    (hc : C 2 = offset (Wᵀ 0) (Wᵀ 1) d)
    (hd : C 3 = offset (Wᵀ 0) (Wᵀ 1) (Wᵀ 2))
    (hv : -3 * (x 2 - s*C 2) + 9 * (x 3 - s*C 3) = 0)
    (hj : ∀ i, (Wᵀ 0 i:ℝ)*(x 0+s*C 0) + (Wᵀ 1 i:ℝ)*(x 1+s*C 1) +
      (Wᵀ 2 i:ℝ)*(x 2+s*C 2) + (d i:ℝ)*(x 3+s*C 3) = 0) : False := by
  obtain ⟨ha,hb⟩ := small_columns X W h hr he hp
  simp [offset,ha,hb] at hc hd
  rw [hc,hd] at hv
  have hu : Wᵀ 2 = 0 := by
    ext i
    have h1 := hn i
    have h2 := hj i
    rw [ha,hb] at h1
    simp only [Pi.zero_apply, mul_zero,zero_add] at h1
    have h3 : d i = -3 * Wᵀ 2 i := by linarith
    rw [ha,hb,hc,hd,h3] at h2
    simp only [Pi.zero_apply, Rat.cast_zero, zero_mul, zero_add] at h2
    push_cast at h2
    have h4 : (Wᵀ 2 i:ℝ) * s = 0 := by
      linear_combination (Wᵀ 2 i:ℝ)/144 * hv + (1/48 : ℝ)*h2
    have hz := (mul_eq_zero.mp h4).resolve_right hs
    exact_mod_cast hz
  have hw : W = 0 := by
    have hh (i : Fin 6) : Wᵀ i = 0 := by
      by_cases hi : 3 ≤ i.val
      · exact hr i hi
      have h0 : i=0 ∨ i=1 ∨ i=2 := by omega
      rcases h0 with e|e|e <;> rw [e] <;> assumption
    ext i j
    exact congrFun (hh j) i
  rw [hw] at h
  exact no_visible X (by simpa using h)

/-- Residual identity for a pair of sector quadratics.
Here z = z₀ + e, r = z₀ᵀGz₀, l = eᵀGz₀, m = eᵀGe and a = CᵀBC. -/
theorem square_minimum (a r l m s : ℝ) :
    4*s^2*((r+2*l+m)-2*(r+l)+a) = 4*s^2*(a-r) + 4*s^2*m := by
  ring

theorem full_rank_case (s u w : ℝ) (hs : s ≠ 0)
    (h : w = s*u) (k : w = -s*u) : u = 0 := by
  exact (mul_eq_zero.mp (show s*u=0 by linarith)).resolve_left hs

theorem fixed_ray (s : ℝ) (hs : s ≠ 0) (u v : ℝ)
    (h : u - s*v = 0) (k : u + s*v = 0) : u = 0 ∧ v = 0 := by
  constructor
  · linarith
  exact (mul_eq_zero.mp (show s*v=0 by linarith)).resolve_left hs

#print axioms squares
#print axioms descent
#print axioms impossible_int
#print axioms impossible_rat
#print axioms dot_pos
#print axioms isometry
#print axioms align_one
#print axioms axes_dot
#print axioms align
#print axioms perpendicular
#print axioms no_axes
#print axioms first_half
#print axioms diagonalize
#print axioms no_visible
#print axioms positive
#print axioms no_room
#print axioms small_columns
#print axioms no_shift
#print axioms square_minimum
#print axioms full_rank_case
#print axioms fixed_ray

end SplitTest
