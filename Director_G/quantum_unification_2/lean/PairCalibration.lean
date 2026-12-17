import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

open scoped BigOperators
open Matrix
namespace PairCalibration

abbrev Ix := Fin 5
abbrev V := Ix → ℤ
abbrev Perm := Equiv.Perm Ix
abbrev Mat := Matrix Ix Ix ℤ

/-! A direction is specified by its two weak positions. Scaling the rational
    matrix PJ_c by 25 gives integral entries. Permutations always act on rows.
    The result applies simultaneously to every nonzero integer k. -/

def axis (a b : Ix) : V := fun i =>
  2 - (if i = a then 5 else 0) - (if i = b then 5 else 0)

def binary (v : V) : Prop := ∀ i, v i = 2 ∨ v i = -3

def root (i j : Ix) : V := fun l =>
  (if l = i then 1 else 0) - (if l = j then 1 else 0)

def twist (p : Perm) (v : V) (k : ℤ) : Mat :=
  Matrix.of fun i j => (if p i = j then 25 else 0) + k * v (p i) * v j

lemma axis_values {a b : Ix} (h : a ≠ b) : binary (axis a b) := by
  intro i
  by_cases ha : i = a
  · subst i
    simp [axis, h]
  by_cases hb : i = b <;> simp [axis, ha, hb, Ne.symm h]

lemma axis_sum (a b : Ix) : (∑ i, axis a b i) = 0 := by
  simp [axis, Finset.sum_sub_distrib, Ix]

lemma axis_neg {a b i : Ix} (h : a ≠ b) (hi : i = a ∨ i = b) :
    axis a b i = -3 := by
  rcases hi with rfl | rfl <;> simp [axis, h, Ne.symm h]

lemma axis_dot (a b : Ix) (x : V) :
    x ⬝ᵥ axis a b = 2 * (∑ i, x i) - 5 * (x a + x b) := by
  simp [dotProduct, axis, mul_sub, mul_ite, Finset.sum_sub_distrib,
    ← Finset.sum_mul]
  ring

lemma axis_square {a b : Ix} (hab : a ≠ b) :
    axis a b ⬝ᵥ axis a b = 30 := by
  rw [axis_dot, axis_sum, axis_neg hab (Or.inl rfl), axis_neg hab (Or.inr rfl)]
  norm_num

lemma root_dot (i j : Ix) (x : V) : x ⬝ᵥ root i j = x i - x j := by
  simp [dotProduct, root, mul_sub, mul_ite, Finset.sum_sub_distrib]

lemma twist_apply (p : Perm) (v x : V) (k : ℤ) (i : Ix) :
    (twist p v k *ᵥ x) i = 25 * x (p i) + k * v (p i) * (v ⬝ᵥ x) := by
  simp [twist, Matrix.mulVec, dotProduct, add_mul, ite_mul,
    Finset.sum_add_distrib, Finset.mul_sum, mul_assoc]

lemma twist_dot (p : Perm) (v w x : V) (k : ℤ) :
    w ⬝ᵥ (twist p v k *ᵥ x) =
      25 * ((w ∘ p.symm) ⬝ᵥ x) + k * ((w ∘ p.symm) ⬝ᵥ v) * (v ⬝ᵥ x) := by
  rw [show w ⬝ᵥ (twist p v k *ᵥ x) =
      ∑ i, w (p.symm i) * ((twist p v k *ᵥ x) (p.symm i)) from
    (p.symm.sum_comp (fun i => w i * ((twist p v k *ᵥ x) i))).symm]
  simp only [twist_apply, Equiv.apply_symm_apply]
  generalize v ⬝ᵥ x = z
  simp only [dotProduct, Function.comp_apply, Finset.mul_sum, Finset.sum_mul,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

def factor (k : ℤ) : ℤ := 50 * k + 30 * k^2

lemma factor_ne {k : ℤ} (hk : k ≠ 0) : factor k ≠ 0 := by
  rw [show factor k = k * (50 + 30*k) by unfold factor; ring]
  exact mul_ne_zero hk (by omega)

lemma twist_norm (p : Perm) {v : V} (x : V) (k : ℤ)
    (hv : v ⬝ᵥ v = 30) :
    (twist p v k *ᵥ x) ⬝ᵥ (twist p v k *ᵥ x) =
      625 * (x ⬝ᵥ x) + factor k * (v ⬝ᵥ x)^2 := by
  let t := v ⬝ᵥ x
  calc
    _ = ∑ i, (25 * x i + k * v i * t)^2 := by
      rw [← Equiv.sum_comp p (fun i => (25 * x i + k * v i * t)^2)]
      unfold dotProduct
      apply Finset.sum_congr rfl
      intro i _
      rw [twist_apply, pow_two]
    _ = ∑ i, (625*(x i * x i) + 50*k*t*(v i * x i) + (k*t)^2*(v i * v i)) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = 625 * (x ⬝ᵥ x) + 50*k*t*(v ⬝ᵥ x) + (k*t)^2*(v ⬝ᵥ v) := by
      simp only [Finset.sum_add_distrib, ← Finset.mul_sum]
      rfl
    _ = _ := by rw [hv]; unfold factor t; ring

/- A root in a single w block can compare any negative v position
    against a positive one in the same block whenever v and w differ. -/
lemma mixed_indices {v w : V} (hv : binary v) (hw : binary w)
    (sv : (∑ i, v i) = 0) (sw : (∑ i, w i) = 0) (hne : v ≠ w)
    (i : Ix) : ∃ j, v j = 2 ∧ w j = w i := by
  by_contra hh
  have no : ∀ j, v j = 2 → w j ≠ w i := fun j h q => hh ⟨j,h,q⟩
  rcases hw i with hi | hi
  · have h : (∑ j, (v j + w j)) ≤ (∑ _j : Ix, (-1 : ℤ)) := by
      apply Finset.sum_le_sum
      intro j _
      have u := no j
      have a := hv j
      have b := hw j
      omega
    rw [Finset.sum_add_distrib,sv,sw] at h
    norm_num [Ix] at h
  · have h : (∑ j, v j) < ∑ j, w j := by
      have le : ∀ j, v j ≤ w j := by
        intro j
        have u := no j
        have a := hv j
        have b := hw j
        omega
      obtain ⟨j,hj⟩ := Function.ne_iff.mp hne
      exact Finset.sum_lt_sum (fun j _ => le j) ⟨j,Finset.mem_univ j,lt_of_le_of_ne (le j) hj⟩
    omega

lemma gram {p q : Perm} {k : ℤ} {v w : V} (hk : k ≠ 0)
    (hv : v ⬝ᵥ v = 30) (hw : w ⬝ᵥ w = 30)
    (h : twist p v k * twist q w k = twist q w k * twist p v k) (x : V) :
    625 * (w ⬝ᵥ x)^2 + (v ⬝ᵥ (twist q w k *ᵥ x))^2 =
    625 * (v ⬝ᵥ x)^2 + (w ⬝ᵥ (twist p v k *ᵥ x))^2 := by
  have eq : twist p v k *ᵥ twist q w k *ᵥ x = twist q w k *ᵥ twist p v k *ᵥ x := by
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, h]
  have z := congrArg (fun y : V => y ⬝ᵥ y) eq
  dsimp only at z
  rw [twist_norm p _ _ hv, twist_norm q x _ hw,
    twist_norm q _ _ hw, twist_norm p x _ hv] at z
  apply mul_left_cancel₀ (factor_ne hk)
  linear_combination z

lemma difference_square {v : V} (h : binary v) (i j : Ix) :
    (v i - v j)^2 ≤ 25 := by
  rcases h i with hi | hi <;> rcases h j with hj | hj <;> norm_num [hi,hj]

lemma forced {a b i j : Ix} {p q : Perm} {k : ℤ} {w : V} (hk : k ≠ 0)
    (hab : a ≠ b) (hw : w ⬝ᵥ w = 30) (sw : (∑ l, w l) = 0)
    (h : twist p (axis a b) k * twist q w k = twist q w k * twist p (axis a b) k)
    (hi : axis a b i = -3) (hj : axis a b j = 2) (hw' : w j = w i) :
    w (p.symm i) - w (p.symm j) + k * (w (p.symm a) + w (p.symm b)) = 0 := by
  have eq := gram hk (axis_square hab) hw h (root i j)
  rw [twist_dot, twist_dot, root_dot, root_dot, root_dot, root_dot, hi, hj, hw'] at eq
  have h0 : (∑ l, (w ∘ p.symm) l) = 0 := (Equiv.sum_comp p.symm w).trans sw
  rw [axis_dot, h0] at eq
  simp only [sub_self, mul_zero, add_zero, Function.comp_apply] at eq
  have s := difference_square (axis_values hab) (q.symm i) (q.symm j)
  have t : (w (p.symm i) - w (p.symm j) + k * (w (p.symm a) + w (p.symm b)))^2 ≤ 0 := by
    nlinarith only [s,eq]
  exact sq_eq_zero_iff.mp (le_antisymm t (sq_nonneg _))

lemma arithmetic {A B C D k : ℤ} (hk : k ≠ 0)
    (a : A = 2 ∨ A = -3) (b : B = 2 ∨ B = -3)
    (c : C = 2 ∨ C = -3) (d : D = 2 ∨ D = -3)
    (f : A - C + k * (A+B) = 0) (g : B - D + k * (A+B) = 0) : False := by
  rcases a with rfl | rfl <;> rcases b with rfl | rfl <;>
    norm_num at f g <;> omega

/-- No search over the permutations or the size of the determinant twist. -/
theorem obstruction {a b c d : Ix} (hab : a ≠ b) (hcd : c ≠ d)
    (hne : axis a b ≠ axis c d) (p q : Perm) {k : ℤ} (hk : k ≠ 0) :
    twist p (axis a b) k * twist q (axis c d) k ≠
    twist q (axis c d) k * twist p (axis a b) k := by
  intro h
  have e := mixed_indices (axis_values hab) (axis_values hcd) (axis_sum _ _) (axis_sum _ _) hne
  obtain ⟨i,hi,wi⟩ := e a
  obtain ⟨j,hj,wj⟩ := e b
  have f := forced hk hab (axis_square hcd) (axis_sum _ _) h
    (axis_neg hab (Or.inl rfl)) hi wi
  have g := forced hk hab (axis_square hcd) (axis_sum _ _) h
    (axis_neg hab (Or.inr rfl)) hj wj
  have hw := axis_values hcd
  exact arithmetic hk (hw _) (hw _) (hw _) (hw _) f g

/- The separation hypothesis is expressed only on the integer root lattice.
   Clearing a common denominator gives the rational formulation. -/
def separates (X : Ix → ℝ) : Prop :=
  ∀ t : V, (∑ i, t i) = 0 → (∑ i, (t i : ℝ) * X i) = 0 → ∀ i, t i = 0

def toReal (A : Mat) : Matrix Ix Ix ℝ := A.map (Int.castRingHom ℝ)

lemma row_sum (p : Perm) (a b : Ix) (k : ℤ) :
    twist p (axis a b) k *ᵥ (fun _ => 1) = fun _ => 25 := by
  funext i
  rw [twist_apply]
  simp [dotProduct, axis_sum]

lemma toReal_mul (A B : Mat) : toReal (A * B) = toReal A * toReal B :=
  Matrix.map_mul

lemma eigen_commute {X : Ix → ℝ} {A B : Mat} {x y : ℝ}
    (hs : separates X) (ha : A *ᵥ (fun _ => 1) = fun _ => 25)
    (hb : B *ᵥ (fun _ => 1) = fun _ => 25)
    (hx : toReal A *ᵥ X = x • X) (hy : toReal B *ᵥ X = y • X) :
    A * B = B * A := by
  have h₁ : (A * B - B * A) *ᵥ (fun _ => 1) = 0 := by
    rw [Matrix.sub_mulVec, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, ha,hb]
    have h25 : (fun _ : Ix => (25 : ℤ)) = (25 : ℤ) • (fun _ => (1 : ℤ)) := by
      funext i
      simp
    rw [h25, Matrix.mulVec_smul, Matrix.mulVec_smul,ha,hb,sub_self]
  have h₂ : toReal (A * B - B * A) *ᵥ X = 0 := by
    rw [show toReal (A*B-B*A) = toReal (A*B) - toReal (B*A) from
          Matrix.map_sub (Int.castRingHom ℝ) (map_sub _) _ _]
    rw [toReal_mul, toReal_mul, Matrix.sub_mulVec,
      ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hy, hx,
      Matrix.mulVec_smul, Matrix.mulVec_smul, hx, hy, smul_comm y x, sub_self]
  apply sub_eq_zero.mp
  apply Matrix.ext
  intro i j
  have h₃ : (∑ l, (A * B - B * A) i l) = 0 := by
    simpa only [Matrix.mulVec, dotProduct, mul_one, Pi.zero_apply] using congrFun h₁ i
  apply hs ((A*B-B*A) i) h₃ _ j
  simpa only [toReal, Matrix.mulVec, dotProduct, Matrix.map_apply,
    Int.coe_castRingHom, Pi.zero_apply] using congrFun h₂ i

/-- Common eigenvectors are excluded at every pair of distinct partitions
    and every pair of real eigenvalues for one shared admissible twist. -/
theorem two_partitions {a b c d : Ix} (hab : a ≠ b) (hcd : c ≠ d)
    (hne : axis a b ≠ axis c d) (p q : Perm) {k : ℤ} (hk : k ≠ 0)
    {X : Ix → ℝ} (hs : separates X) (x y : ℝ)
    (hx : toReal (twist p (axis a b) k) *ᵥ X = x • X)
    (hy : toReal (twist q (axis c d) k) *ᵥ X = y • X) : False :=
  obstruction hab hcd hne p q hk
    (eigen_commute hs (row_sum p a b k) (row_sum q c d k) hx hy)

#print axioms axis_values
#print axioms axis_sum
#print axioms axis_neg
#print axioms axis_dot
#print axioms axis_square
#print axioms root_dot
#print axioms twist_apply
#print axioms twist_dot
#print axioms factor_ne
#print axioms twist_norm
#print axioms mixed_indices
#print axioms gram
#print axioms difference_square
#print axioms forced
#print axioms arithmetic
#print axioms obstruction
#print axioms row_sum
#print axioms toReal_mul
#print axioms eigen_commute
#print axioms two_partitions

end PairCalibration
