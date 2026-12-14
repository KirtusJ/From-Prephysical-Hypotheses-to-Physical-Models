import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith

open Filter Topology Set
namespace TailSelection

theorem tail_max (a : ℝ → ℝ) (x : ℝ) (hx : 0 < a x)
    (h : ContinuousOn a (Ici x)) (lim : Tendsto a atTop (𝓝 0)) :
    ∃ u ≥ x, ∀ t ≥ u, a t ≤ a u := by
  obtain ⟨w,hw⟩ := eventually_atTop.1 (lim.eventually (gt_mem_nhds hx))
  let y := max w x
  have hxy : x ≤ y := le_max_right _ _
  have hm : ContinuousOn a (Icc x y) := h.mono Icc_subset_Ici_self
  obtain ⟨u,hu,hmx⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.mpr hxy) hm
  refine ⟨u,hu.1,fun t ht => ?_⟩
  by_cases hy : t ≤ y
  · exact hmx (show t ∈ Icc x y from ⟨hu.1.trans ht,hy⟩)
  have ht' := (le_max_left w x).trans (le_of_not_ge hy)
  exact (hw t ht').le.trans (hmx (left_mem_Icc.mpr hxy))

-- q is the excess of the tilted mean plus 1/s over its limit.
-- a = -q', b = a', d = a''. The argument needs no integral estimate.
theorem choose (q a b d : ℝ → ℝ) (x e : ℝ) (ep : 0 < e)
    (lq : Tendsto q atTop (𝓝 0)) (la : Tendsto a atTop (𝓝 0))
    (lb : Tendsto b atTop (𝓝 0))
    (dq : ∀ s ≥ x, HasDerivAt q (-a s) s)
    (da : ∀ s ≥ x, HasDerivAt a (b s) s)
    (db : ∀ s ≥ x, HasDerivAt b (d s) s)
    (pos : ∀ s ≥ x, 0 < a s)
    (small : ∀ s ≥ x, q s < e / 32)
    (slow : ∀ s ≥ x, -e * a s / 8 < b s) :
    ∃ s ≥ x, d s + 4 * (a s)^2 < e * (-b s / 2) := by
  obtain ⟨u,hu,top⟩ := tail_max a x (pos x le_rfl)
    (fun t ht => (da t ht).continuousAt.continuousWithinAt) la
  by_contra! no
  let f := fun s => b s - (4 * a u) * q s + (e / 2) * a s
  have lf : Tendsto f atTop (𝓝 0) := by
    simpa [f] using (lb.sub (lq.const_mul (4 * a u))).add (la.const_mul (e/2))
  have df : ∀ s ≥ u, HasDerivAt f
      (d s - (4 * a u) * -a s + (e / 2) * b s) s := by
    intro s hs
    have h := hu.trans hs
    exact ((db s h).sub ((dq s h).const_mul _)).add ((da s h).const_mul _)
  have mono : MonotoneOn f (Ici u) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici u)
    · exact fun t ht => (df t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (df t (interior_subset ht)).differentiableAt.differentiableWithinAt
    intro t ht
    have h : u ≤ t := interior_subset ht
    rw [(df t h).deriv]
    nlinarith [no t (hu.trans h), mul_le_mul_of_nonneg_right (top t h) (pos t (hu.trans h)).le]
  have h : f u ≤ 0 := ge_of_tendsto lf
    ((eventually_ge_atTop u).mono fun t ht => mono (mem_Ici.mpr le_rfl) ht ht)
  unfold f at h
  nlinarith [slow u hu, mul_lt_mul_of_pos_left (small u hu) (pos u hu), mul_pos ep (pos u hu)]

theorem separation (a b d e : ℝ) (ha : 0 < a) (he : 0 < e)
    (lo : a^2 ≤ d + 4 * a^2) (hi : d + 4 * a^2 < e * (-b / 2)) :
    0 < -b / 2 ∧ a^2 < e * (-b / 2) :=
  ⟨pos_of_mul_pos_right (lt_of_le_of_lt (sq_pos_of_pos ha).le (lo.trans_lt hi)) he.le, lo.trans_lt hi⟩

#print axioms tail_max
#print axioms choose
#print axioms separation
end TailSelection
