import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Data.Matrix.ColumnRowPartitioned
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.ZMod.Defs
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace RootTriples

/-! A ternary obstruction for three marked roots. The ambient space consists of
eight coordinates, indexed with a grouping adapted to the determinant. -/
open Matrix
open scoped Matrix
abbrev F := ZMod 3
abbrev D := Fin 4 ⊕ (Fin 2 ⊕ Fin 2)
abbrev V := Matrix D (Fin 2) F
abbrev Four := Matrix D (Fin 4) F
abbrev Two := Matrix (Fin 2) (Fin 2) F

theorem swap_det :
    (fromBlocks (0 : Two) (1 : Two) (1 : Two) (0 : Two)).det = 1 := by
  have h : fromBlocks (0 : Two) (1 : Two) (1 : Two) (0 : Two) =
      fromBlocks (1 : Two) (-1 : Two) (0 : Two) (1 : Two) *
        fromBlocks (1 : Two) (1 : Two) (1 : Two) (0 : Two) := by
    rw [fromBlocks_multiply]
    simp
  rw [h, det_mul, det_fromBlocks_zero₂₁, det_fromBlocks_one₁₁]
  simp [det_neg]

theorem last_four (A B C : Two) :
    det (fromBlocks (0 : Two) A B C) = A.det * B.det := by
  rw [← mul_one (det _), ← swap_det, ← det_mul, fromBlocks_multiply]
  simp only [zero_mul, mul_zero, one_mul, mul_one, add_zero, zero_add]
  exact det_fromBlocks_zero₁₂ A C B

theorem block_diff (A B C D E : Two) :
    fromBlocks A B C D - fromBlocks (0 : Two) 0 0 E = fromBlocks A B C (D-E) := by
  ext i j
  cases i <;> cases j <;> simp

theorem ternary_square (a b : F) (hb : b ≠ 0) : a^2 ≠ 2 * (b*b) := by
  revert a b
  decide

variable {m : Type} [Fintype m] [DecidableEq m]

theorem residual_det (A : Matrix m m F)
    (B : Matrix m (Fin 2) F) (C : Matrix (Fin 2) m F)
    (R S T : Two) (h : A.det = 2) :
    det (fromBlocks A (fromCols 0 B) (fromRows 0 C) (fromBlocks 0 R S T))
      = 2 * (R.det * S.det) := by
  letI : Invertible A := invertibleOfIsUnitDet A (by
    rw [h]
    exact ⟨⟨2,2,by decide,by decide⟩, rfl⟩)
  rw [det_fromBlocks₁₁, fromRows_mul, fromRows_mul_fromCols]
  simp only [Matrix.zero_mul, Matrix.mul_zero]
  rw [block_diff, last_four, h]

theorem ternary_obstruction (P : Matrix (m ⊕ (Fin 2 ⊕ Fin 2)) m F)
    (X W : Matrix (m ⊕ (Fin 2 ⊕ Fin 2)) (Fin 2) F)
    (hP : (Pᵀ * P).det = 2) (hX : Xᵀ * X = 0)
    (hPX : Pᵀ * X = 0) (hw : (Xᵀ * W).det ≠ 0) : False := by
  have hXP : Xᵀ * P = 0 := by
    simpa using congrArg Matrix.transpose hPX
  have hWX : (Wᵀ * X).det = (Xᵀ * W).det := by
    rw [← det_transpose (Wᵀ * X), transpose_mul, transpose_transpose]
  let M : Matrix (m ⊕ (Fin 2 ⊕ Fin 2)) (m ⊕ (Fin 2 ⊕ Fin 2)) F := fromCols P (fromCols X W)
  have eq : (Mᵀ * M).det = (M.det)^2 := by
    rw [det_mul,det_transpose,sq]
  have hh : M.det^2 = 2 * ((Xᵀ * W).det * (Xᵀ * W).det) := by
    rw [← eq]
    unfold M
    rw [transpose_fromCols, transpose_fromCols, fromRows_mul_fromCols,
        mul_fromCols, fromRows_mul_fromCols, fromRows_mul, hX, hPX, hXP, residual_det _ _ _ _ _ _ hP, hWX]
  exact ternary_square _ _ hw hh


theorem nonzero_minor (X : V)
    (h : ∀ a b : F, (∀ i, a * X i 0 + b * X i 1 = 0) → a = 0 ∧ b = 0) :
    ∃ i j, X i 0 * X j 1 - X j 0 * X i 1 ≠ 0 := by
  by_contra! hn
  have allZero : ∀ i, X i 0 = 0 := by
    intro i
    have aux := h (-(X i 1)) (X i 0) (by
      intro j
      linear_combination hn i j)
    exact aux.2
  have h1 := h 1 0 (by intro i; simp [allZero])
  exact one_ne_zero h1.1

theorem dual_completion (X : V)
    (h : ∀ a b : F, (∀ i, a * X i 0 + b * X i 1 = 0) → a = 0 ∧ b = 0) :
    ∃ W : V, (Xᵀ * W).det ≠ 0 := by
  classical
  obtain ⟨i,j,hm⟩ := nonzero_minor X h
  let f : Fin 2 → D := ![i,j]
  let W : V := Matrix.of fun a k => if a = f k then (1:F) else 0
  have entry (k l : Fin 2) : (Xᵀ * W) k l = X (f l) k := by
    simp [W,Matrix.mul_apply]
  refine ⟨W, ?_⟩
  rw [det_fin_two]
  simp only [entry]
  exact hm

theorem no_radical_pair (P : Four) (X : V) (hP : (Pᵀ * P).det = 2)
    (hX : Xᵀ * X = 0) (hPX : Pᵀ * X = 0)
    (hi : ∀ a b : F, (∀ i, a * X i 0 + b * X i 1 = 0) → a = 0 ∧ b = 0) : False := by
  obtain ⟨W,hw⟩ := dual_completion X hi
  exact ternary_obstruction P X W hP hX hPX hw


abbrev VZ := Matrix D (Fin 2) ℤ
abbrev PZ := Matrix D (Fin 4) ℤ
def red : ℤ →+* F := Int.castRingHom F

theorem norm_eq (X : VZ) (hX : Xᵀ * X = !![120,-36; -36,120]) (a b : ℤ) :
    ∑ i, (a*X i 0+b*X i 1)^2 = 3 * (40*(a^2+b^2)-24*a*b) := by
  have e : ∀ j k, (∑ i, X i j * X i k) = (!![(120:ℤ),-36; -36,120]) j k := by
    intro j k
    simpa only [Matrix.mul_apply, transpose_apply] using congrFun (congrFun hX j) k
  calc
    _ = ∑ i, (a^2*(X i 0*X i 0) + b^2*(X i 1*X i 1) + 2*a*b*(X i 0*X i 1)) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
          ← Finset.mul_sum, ← Finset.mul_sum, e, e, e]
      change a^2*120 + b^2*120 + 2*a*b*(-36) = _
      ring

theorem ternary_sum (a b : F) (h : 40*(a^2+b^2)-24*a*b=0) : a=0 ∧ b=0 := by
  revert a b
  decide

theorem independent (X : VZ) (hX : Xᵀ * X = !![120,-36; -36,120])
    (a b : F) (hz : ∀ i, a * X.map red i 0 + b * X.map red i 1 = 0) : a = 0 ∧ b = 0 := by
  let u : ℤ := a.val
  let v : ℤ := b.val
  have hu : red u = a := by simp [red,u]
  have hv : red v = b := by simp [red,v]
  have hsq : (9:ℤ) ∣ ∑ i, (u*X i 0+v*X i 1)^2 := by
    apply Finset.dvd_sum
    intro i _
    have h0 : red (u*X i 0+v*X i 1) = 0 := by
      rw [map_add,map_mul,map_mul,hu,hv]
      exact hz i
    have h3 : (3:ℤ) ∣ u*X i 0+v*X i 1 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mp h0
    exact pow_dvd_pow_of_dvd h3 2
  rw [norm_eq X hX] at hsq
  obtain ⟨k,hk⟩ := hsq
  have hh : 40*(u^2+v^2)-24*u*v = 3*k := by
    apply mul_left_cancel₀ (show (3:ℤ) ≠ 0 by decide)
    linear_combination hk
  have hh' := congrArg red hh
  simp only [map_add, map_mul, map_pow, map_sub, map_ofNat, hu, hv] at hh'
  rw [show (3:F) = 0 by decide, zero_mul] at hh'
  exact ternary_sum a b hh'

theorem integral_obstruction (P : PZ) (X : VZ) (hP : (Pᵀ * P).det = 81920)
    (hX : Xᵀ * X = !![120,-36; -36,120]) (hPX : ∀ i j, (3:ℤ) ∣ (Pᵀ * X) i j) :
    False := by
  have pp : ((P.map red)ᵀ * P.map red).det = 2 := by
    change ((Pᵀ).map red * P.map red).det = 2
    rw [← Matrix.map_mul]
    refine (red.map_det _).symm.trans ?_
    rw [hP]
    decide
  have xx : (X.map red)ᵀ * X.map red = 0 := by
    change (Xᵀ).map red * X.map red = 0
    rw [← Matrix.map_mul,hX]
    ext i j
    fin_cases i <;> fin_cases j <;> decide
  have px : (P.map red)ᵀ * X.map red = 0 := by
    change (Pᵀ).map red * X.map red = 0
    rw [← Matrix.map_mul]
    ext i j
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr (hPX i j)
  exact no_radical_pair _ _ pp xx px (independent X hX)


/-- Twice each proposed vector lies in the standard integer eight-space.
The Gram is therefore four times the undoubled matrix. -/
def target : Matrix (Fin 6) (Fin 6) ℤ :=
  !![48,-32,-32,-8,-8,12;
    -32,48,16,-4,0,-8;
    -32,16,48,12,12,0;
    -8,-4,12,8,4,0;
    -8,0,12,4,8,0;
    12,-8,0,0,0,8]

def lead : Matrix (Fin 6) (Fin 4) ℤ :=
  !![1,0,0,0; 0,1,0,0; 0,0,1,0; 0,0,0,1; 0,0,0,0; 0,0,0,0]
def radical : Matrix (Fin 6) (Fin 2) ℤ :=
  !![0,1; 0,-1; 1,0; 1,0; 1,1; 0,-1]

theorem small_block :
    leadᵀ * target * lead =
      !![48,-32,-32,-8; -32,48,16,-4; -32,16,48,12; -8,-4,12,8] := by
  ext i j
  fin_cases i <;> fin_cases j <;> decide

theorem block_value : (leadᵀ * target * lead).det = 81920 := by
  rw [small_block, det_succ_row_zero]
  simp [Fin.sum_univ_succ,det_fin_three,Matrix.submatrix,Fin.succAbove]

theorem rad_pair : radicalᵀ * target * radical = !![120,-36; -36,120] := by
  ext i j
  fin_cases i <;> fin_cases j <;> decide

theorem cross_pair : ∀ i j, (3:ℤ) ∣ (leadᵀ * target * radical) i j := by
  intro i j
  fin_cases i <;> fin_cases j <;> decide

theorem no_triple (Y : Matrix D (Fin 6) ℤ) (h : Yᵀ * Y = target) : False := by
  apply integral_obstruction (Y * lead) (Y * radical)
  · rw [transpose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc _ Yᵀ, h]
    exact block_value
  · rw [transpose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc _ Yᵀ, h]
    exact rad_pair
  · rw [transpose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc _ Yᵀ, h]
    exact cross_pair


/-- The scalar conditions are the three order-five principal minors
of the Gram before multiplying its entries by four. -/
theorem forced (r s t : ℤ)
    (hr : 0 ≤ -512*r^2 + 1088*r - 228)
    (hs : 0 ≤ -512*s^2 - 128*s + 192)
    (ht : 0 ≤ -512*t^2 - 64*t + 348) : r = 1 ∧ s = 0 ∧ t = 0 := by
  have ha : r = 1 := by
    by_contra hn
    rcases lt_or_gt_of_ne hn with L | L
    · nlinarith [show r ≤ 0 by omega, sq_nonneg r]
    · have b : 2 ≤ r := by omega
      nlinarith [sq_nonneg (r-2)]
  have hb : s = 0 := by
    by_contra hn
    rcases lt_or_gt_of_ne hn with L | L
    · nlinarith [show s ≤ -1 by omega, sq_nonneg (s+1)]
    · nlinarith [show 1 ≤ s by omega, sq_nonneg (s-1)]
  have hc : t = 0 := by
    by_contra hn
    rcases lt_or_gt_of_ne hn with L | L
    · nlinarith [show t ≤ -1 by omega, sq_nonneg (t+1)]
    · nlinarith [show 1 ≤ t by omega, sq_nonneg (t-1)]
  exact ⟨ha,hb,hc⟩

/-- A four-square check used in the second, dyadic example. -/
theorem orthogonal_product (a b c d w x y z : ℚ) (h : a*w+b*x+c*y+d*z=0) :
    (a^2+b^2+c^2+d^2)*(w^2+x^2+y^2+z^2) =
    (a*x-b*w-c*z+d*y)^2+(a*y-c*w-d*x+b*z)^2+(a*z-d*w-b*y+c*x)^2 := by
  linear_combination (a*w+b*x+c*y+d*z)*h

#print axioms swap_det
#print axioms last_four
#print axioms block_diff
#print axioms ternary_square
#print axioms residual_det
#print axioms ternary_obstruction
#print axioms nonzero_minor
#print axioms dual_completion
#print axioms no_radical_pair
#print axioms norm_eq
#print axioms ternary_sum
#print axioms independent
#print axioms integral_obstruction
#print axioms small_block
#print axioms block_value
#print axioms rad_pair
#print axioms cross_pair
#print axioms no_triple
#print axioms forced
#print axioms orthogonal_product

end RootTriples
