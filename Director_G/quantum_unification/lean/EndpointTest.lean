import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A short propagation before and after a long experiment.
A and B are the two short propagators. V and W have the same
time ratio. P tests emptiness of one fixed frequency. The
commutator estimate only needs to hold on the indicated input. -/
namespace EndpointTest
open scoped ComplexInnerProductSpace
open Filter Topology
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem split (P : H → H) (hp : ∀ x y, ⟪P x,y⟫ = ⟪x,P y⟫)
    (v w : H) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1) :
    ‖⟪v,w⟫‖ ≤ ‖P v‖ + ‖w-P w‖ := by
  have eq : ⟪v,w⟫ = ⟪P v,w⟫ + ⟪v,w-P w⟫ := by
    rw [hp,inner_sub_right,add_sub_cancel]
  calc
    _ = ‖⟪P v,w⟫ + ⟪v,w-P w⟫‖ := congrArg norm eq
    _ ≤ ‖⟪P v,w⟫‖ + ‖⟪v,w-P w⟫‖ := norm_add_le _ _
    _ ≤ ‖P v‖*‖w‖ + ‖v‖*‖w-P w‖ :=
      add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _)
    _ = _ := by rw [hv,hw,one_mul,mul_one]

theorem change (B : H →ₗᵢ[ℂ] H) (P : H → H) (x : H) :
    ‖B x - P (B x)‖ ≤ ‖x-P x‖ + ‖B (P x) - P (B x)‖ := by
  have h := norm_add_le (B (x-P x)) (B (P x)-P (B x))
  rw [B.norm_map,map_sub,sub_add_sub_cancel] at h
  exact h

theorem window (A B V W : H →ₗᵢ[ℂ] H)
    (P : H → H) (hp : ∀ x y, ⟪P x,y⟫ = ⟪x,P y⟫)
    (v w : H) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1)
    (matchup : W (A v) = B (V v)) :
    ‖⟪w,A v⟫‖ ≤ ‖P (W w)‖ + ‖V v - P (V v)‖ +
      ‖B (P (V v)) - P (B (V v))‖ := by
  rw [← W.inner_map_map,matchup,add_assoc]
  exact (split P hp _ _ (by rw [W.norm_map,hw])
    (by rw [B.norm_map,V.norm_map,hv])).trans
    (add_le_add le_rfl (change B P (V v)))

theorem lower {x y m z : ℝ} (h : m ≤ x+y+z) (hz : z ≤ m) :
    (m-z)^2 / 4 ≤ max (x^2) (y^2) := by
  have le : (m-z)^2 ≤ (x+y)^2 := by
    exact pow_le_pow_left₀ (by linarith) (by linarith) _
  nlinarith [sq_nonneg (x-y), le_max_left (x^2) (y^2), le_max_right (x^2) (y^2)]

theorem noJointReturn {x y m z : ℕ → ℝ} {α β : ℝ}
    (test : ∀ k, m k ≤ x k + y k + z k)
    (hm : Tendsto m atTop (𝓝 α)) (hz : Tendsto z atTop (𝓝 β))
    (gap : β < α) :
    ¬ (Tendsto x atTop (𝓝 0) ∧ Tendsto y atTop (𝓝 0)) := by
  rintro ⟨hx,hy⟩
  have h := le_of_tendsto_of_tendsto hm ((hx.add hy).add hz) (Eventually.of_forall test)
  linarith

#print axioms split
#print axioms change
#print axioms window
#print axioms lower
#print axioms noJointReturn
end EndpointTest
