import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- Sampled real kernels. An order proof for the Gaussian majorizer.
   No sign restriction on the sampled coordinates or on off-diagonal entries. -/
namespace GaussianOrder
open Finset Filter Topology
noncomputable section

variable {ι : Type} [Fintype ι]
def cost (K : ι → ι → ℝ) (u : ι → ℝ) : ℝ :=
  ∑ i, ∑ j, (u i * u j) * K i j
def good (K : ι → ι → ℝ) : Prop := ∀ u, 0 ≤ cost K u

def part (n : ℕ) (t : ℝ) : ℝ := ∑ k ∈ range n, t^k / k.factorial

theorem series (t : ℝ) :
    Tendsto (fun n => part n t) atTop (𝓝 (Real.exp t)) := by
  rw [Real.exp_eq_exp_ℝ]
  exact (NormedSpace.expSeries_div_hasSum_exp ℝ t).tendsto_sum_nat

theorem positive_step {K : ι → ι → ℝ} (hk : good K) (u y : ι → ℝ) (n : ℕ) :
    cost (fun i j => K i j * part n (y i*y j)) u ≤
      cost (fun i j => K i j * part (n+1) (y i*y j)) u := by
  let v := fun i => u i * y i ^ n
  have e : cost (fun i j => K i j * part (n+1) (y i*y j)) u =
      cost (fun i j => K i j * part n (y i*y j)) u + cost K v / n.factorial := by
    unfold cost
    rw [div_eq_mul_inv,sum_mul,← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    rw [sum_mul,← sum_add_distrib]
    apply sum_congr rfl
    intro j _
    simp only [part,v,sum_range_succ,mul_pow]
    ring
  rw [e]
  exact le_add_of_nonneg_right (div_nonneg (hk v) (by positivity))

theorem exp_one {K : ι → ι → ℝ} (hk : good K) (u y : ι → ℝ) :
    cost K u ≤ cost (fun i j => K i j * Real.exp (y i*y j)) u := by
  let f := fun n => cost (fun i j => K i j * part n (y i*y j)) u
  have mon : Monotone f := monotone_nat_of_le_succ (positive_step hk u y)
  have ef : cost K u = f 1 := by simp [cost,f,part]
  have lim : Tendsto f atTop (𝓝 (cost (fun i j => K i j * Real.exp (y i * y j)) u)) := by
    unfold f cost
    apply tendsto_finset_sum
    intro i _
    apply tendsto_finset_sum
    intro j _
    exact (tendsto_const_nhds.mul (tendsto_const_nhds.mul (series _)))
  rw [ef]
  exact ge_of_tendsto lim ((eventually_ge_atTop 1).mono fun _ hn => mon hn)

theorem exp_gram {K : ι → ι → ℝ} (hk : good K) (u : ι → ℝ)
    {α : Type} (s : Finset α) (z : α → ι → ℝ) :
    cost K u ≤ cost (fun i j => K i j * Real.exp (∑ k ∈ s, z k i * z k j)) u := by
  classical
  induction s using Finset.induction_on generalizing u with
  | empty => simp
  | @insert a s hn ih =>
    let L := fun i j => K i j * Real.exp (∑ k ∈ s, z k i * z k j)
    have hl : good L := fun t => le_trans (hk t) (ih t)
    apply (ih u).trans
    have t := exp_one hl u (z a)
    simp only [sum_insert hn, Real.exp_add]
    convert t using 1
    congr 1
    funext i j
    unfold L
    ring

theorem price {v : ℝ} (hv : 0 < v) (hl : v ≤ 1) :
    (1:ℝ)/v - 1 - (1-v) = (1-v)^2/v ∧ 0 ≤ 1-v ∧ 1-v ≤ 1/v-1 := by
  have t : (1:ℝ)/v - 1 - (1-v) = (1-v)^2/v := by
    field_simp
    ring
  exact ⟨t,sub_nonneg.mpr hl,by linarith [div_nonneg (sq_nonneg (1-v)) hv.le]⟩

theorem kernel_ratio (x y a b f : ℝ) :
    Real.exp (-(a-f)*(x+y)^2/8-(b+f)*(x-y)^2/8) =
      Real.exp (-a*(x+y)^2/8-b*(x-y)^2/8) * Real.exp (f*x*y/2) := by
  rw [← Real.exp_add]
  congr 1
  ring

#print axioms positive_step
#print axioms exp_one
#print axioms exp_gram
#print axioms price
#print axioms kernel_ratio
end
end GaussianOrder
