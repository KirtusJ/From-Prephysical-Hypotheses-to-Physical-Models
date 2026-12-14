import Mathlib.Topology.Algebra.Ring.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace LimitStencil
open Finset Filter Topology
variable {K ι : Type*} [CommRing K] [DecidableEq ι]

-- There is one row per point and one factor per point in a monomial.
-- v i j evaluates the j-th factor at the i-th point. The weights may diverge.
def moment (s : Finset ι) (v : ι → ι → K) (b : ι → K) (t : Finset ι) : K :=
  ∑ i ∈ s, b i * ∏ j ∈ t, v i j

theorem annihilator (s : Finset ι) (v : ι → ι → K) (b : ι → K) :
    ∑ t ∈ s.powerset, moment s v b t * (∏ j ∈ s \ t, -v j j) = 0 := by
  unfold moment
  simp_rw [sum_mul,mul_assoc]
  rw [sum_comm]
  refine sum_eq_zero fun i hi => ?_
  rw [← mul_sum,← prod_add (v i) (fun j => -v j j) s,
      prod_eq_zero hi (add_neg_cancel _),mul_zero]

theorem reduce (s : Finset ι) (v : ι → ι → K) (b : ι → K) :
    moment s v b s = - ∑ t ∈ s.powerset.erase s,
      moment s v b t * (∏ j ∈ s \ t, -v j j) := by
  have h := annihilator s v b
  rw [← sum_erase_add _ _ (mem_powerset.mpr (Subset.refl s))] at h
  simp only [show s \ s = ∅ by simp, prod_empty, mul_one] at h
  exact eq_neg_of_add_eq_zero_right h

variable [TopologicalSpace K] [IsTopologicalRing K]

theorem collapse (s : Finset ι) (v : ℕ → ι → ι → K) (b : ℕ → ι → K)
    (zeros : ∀ j ∈ s, Tendsto (fun n => v n j j) atTop (𝓝 0))
    (lower : ∀ t ⊂ s, ∃ a, Tendsto (fun n => moment s (v n) (b n) t) atTop (𝓝 a)) :
    Tendsto (fun n => moment s (v n) (b n) s) atTop (𝓝 0) := by
  let u (t : Finset ι) (n : ℕ) := moment s (v n) (b n) t * ∏ j ∈ s \ t, -v n j j
  have h : ∀ t ∈ s.powerset.erase s, Tendsto (u t) atTop (𝓝 0) := by
    intro t ht
    obtain ⟨ne,sub⟩ := mem_erase.mp ht
    have proper : t ⊂ s := Finset.ssubset_iff_subset_ne.mpr ⟨mem_powerset.mp sub,ne⟩
    obtain ⟨j,hj⟩ := sdiff_nonempty.mpr proper.2
    obtain ⟨a,ha⟩ := lower t proper
    have q := tendsto_finset_prod (a:=fun _ => (0:K)) (f:=fun i n => -v n i i) (s \ t)
      (fun i hi => by simpa using (zeros i (mem_sdiff.mp hi).1).neg)
    rw [prod_eq_zero hj rfl] at q
    simpa [u] using ha.mul q
  have p := (tendsto_finset_sum (a:=fun _ => (0:K)) (f:=u) (s.powerset.erase s) h).neg
  simp only [sum_const_zero, neg_zero] at p
  exact p.congr' (Eventually.of_forall fun n => (reduce s (v n) (b n)).symm)

#print axioms annihilator
#print axioms reduce
#print axioms collapse
end LimitStencil
