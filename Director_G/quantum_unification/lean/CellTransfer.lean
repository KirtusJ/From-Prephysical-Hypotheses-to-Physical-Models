import GaussMove

/- Algebra of an ordered-pair interpolation on two nested cells.
   alpha(j,u) is the parent interpolation weight of child corner j.
   Off-diagonal G is the real inner product. Positivity for the actual
   affine cells and exactness on coordinates are geometric premises. -/
namespace CellTransfer
open Finset
noncomputable section
variable {ι κ : Type*} [Fintype ι] [Fintype κ]

def crossSum (p q : ι → ℝ) (g : ι → ι → ℝ) : ℝ :=
  ∑ i, ∑ j, p i * q j * g i j

def inherit (α : κ → ι → ℝ) (g : ι → ι → ℝ) (j k : κ) : ℝ :=
  crossSum (α j) (α k) g

theorem compose (p : ι → ℝ) (q : κ → ℝ) (α : κ → ι → ℝ) (g : ι → ι → ℝ)
    (h : ∀ i, ∑ j, q j * α j i = p i) :
    crossSum q q (inherit α g) = crossSum p p g := by
  unfold crossSum inherit
  simp only [crossSum,mul_sum]
  simp_rw [show ∀ i, p i = ∑ j, q j * α j i from fun i => (h i).symm]
  simp only [sum_mul_sum, sum_mul]
  conv_lhs =>
    arg 2; ext; rw [sum_comm]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  conv_lhs =>
    arg 2; ext; rw [sum_comm]
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  apply sum_congr rfl
  intro a _
  rw [mul_sum,sum_mul]
  apply sum_congr rfl
  intro b _
  ring

def conditional (α : κ → ι → ℝ) (g h : ι → ι → ℝ) (j k : κ) : ℝ :=
  inherit α (fun u v => g u v * h u v) j k / inherit α g j k

omit [Fintype κ] in
theorem unit_row (α : κ → ι → ℝ) (g : ι → ι → ℝ)
    (j k : κ) (good : 0 < inherit α g j k) :
    conditional α g (fun _ _ => 1) j k = 1 := by
  simp only [conditional, mul_one, div_self good.ne']

theorem mean_parent (p : ι → ℝ) (q : κ → ℝ) (α : κ → ι → ℝ) (g h : ι → ι → ℝ)
    (interp : ∀ i, ∑ j, q j * α j i = p i)
    (good : ∀ j k, 0 < inherit α g j k) :
    crossSum q q (fun j k => inherit α g j k * conditional α g h j k) =
    crossSum p p (fun u v => g u v*h u v) := by
  refine Eq.trans ?_ (compose p q α (fun u v => g u v*h u v) interp)
  apply congrArg (crossSum q q)
  funext j k
  simp only [conditional, mul_div_cancel₀ _ (good j k).ne']

theorem real_part {g a b d : ℝ} (ha : 1 ≤ a) (hb : 1 ≤ b)
    (small : d ≤ 1) (id : 2*g = a+b-d) : 1/2 ≤ g := by linarith

theorem signed_cross {x y m M d g h : ℝ}
    (gap : 1 ≤ 2*g) (sq : 0 ≤ d)
    (upper : x+y ≤ 2*g*M+d)
    (lower : 2*g*m ≤ x+y) (cut : 0 ≤ h) (cost : h ≤ d) :
    m-d ≤ (x+y-h)/(2*g) ∧ (x+y-h)/(2*g) ≤ M+d := by
  have pos : 0 < 2*g := by linarith
  rw [le_div_iff₀ pos, div_le_iff₀ pos]
  constructor <;> nlinarith

#print axioms compose
#print axioms unit_row
#print axioms mean_parent
#print axioms real_part
#print axioms signed_cross
end
end CellTransfer
