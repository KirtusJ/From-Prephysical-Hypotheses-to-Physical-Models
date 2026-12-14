import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace InverseBlank

-- g is the success probability as a decreasing function of angle.
-- In the application g(t) = cos² t and L = π/2. Theorem 2 of the paper
-- establishes attainability of the upper visibility in the allowed band.
def front (g : ℝ → ℝ) (w θ a : ℝ) :=
  w*g a + (1-w)*g (max 0 (a-θ))

theorem eliminate (g : ℝ → ℝ) (L a c θ w m : ℝ)
    (ha : 0 ≤ a) (hc : 0 ≤ c) (cl : c ≤ L)
    (ht : 0 ≤ θ) (hw : w ≤ 1)
    (dec : ∀ x y, 0 ≤ x → x ≤ y → y ≤ L → g y ≤ g x) :
    (∃ b, 0 ≤ b ∧ b ≤ c ∧ a-b ≤ θ ∧ b-a ≤ θ ∧ m ≤ w*g a+(1-w)*g b) ↔
      a ≤ c+θ ∧ m ≤ front g w θ a := by
  constructor
  · rintro ⟨b,hb,bc,ab,_,lo⟩
    have eq : max 0 (a-θ) ≤ b := max_le hb (by linarith)
    have ge := dec _ _ (le_max_left _ _) eq (le_trans bc cl)
    exact ⟨by linarith,le_trans lo (add_le_add le_rfl
      (mul_le_mul_of_nonneg_left ge (sub_nonneg.mpr hw)))⟩
  · rintro ⟨h,k⟩
    refine ⟨max 0 (a-θ),le_max_left _ _,max_le hc (by linarith),?_,?_,k⟩
    · linarith [le_max_right (0:ℝ) (a-θ)]
    · have f : max 0 (a-θ) ≤ a := max_le ha (by linarith)
      linarith

theorem strict (g : ℝ → ℝ) (L a b θ w : ℝ)
    (ha : 0 ≤ a) (ab : a < b) (bl : b ≤ L) (ht : 0 ≤ θ)
    (hw : 0 < w) (hw' : w ≤ 1)
    (dec : ∀ x y, 0 ≤ x → x < y → y ≤ L → g y < g x) :
    front g w θ b < front g w θ a := by
  apply add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_left (dec a b ha ab bl) hw)
  apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr hw')
  have h : max 0 (a-θ) ≤ max 0 (b-θ) :=
    max_le (le_max_left _ _) (le_trans (by linarith : a-θ ≤ b-θ) (le_max_right _ _))
  rcases eq_or_lt_of_le h with e | e
  · rw [e]
  · exact le_of_lt (dec _ _ (le_max_left _ _) e (max_le (by linarith) (by linarith)))

theorem rareBranch :
    (0.96:ℝ)^2 + 0.28^2 = 1 ∧
    ((2:ℝ)*0.96+0.28)^2/5 = 0.968 ∧
    (0.1:ℝ)*0.8+0.9*0.968 = 0.9512 ∧
    ((0.9512:ℝ)-0.9)/0.1 = 0.512 ∧
    (0.9512:ℝ)-0.9*0.28 = 0.6992 := by norm_num

#print axioms eliminate
#print axioms strict
#print axioms rareBranch
end InverseBlank
