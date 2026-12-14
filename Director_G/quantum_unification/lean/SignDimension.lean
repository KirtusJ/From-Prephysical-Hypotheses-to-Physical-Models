import Mathlib.Topology.MetricSpace.HausdorffDimension
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/- Summability selects a subsequence even in the harmonic boundary case.
The geometric inputs are the Taylor diameter estimate and the volume budget. -/
open scoped MeasureTheory ENNReal NNReal Topology
open Filter MeasureTheory MeasureTheory.Measure
namespace SignDimension

theorem small_volume {v w : ℕ → ℝ} (hw : ∀ n, 0 ≤ w n)
    (pack : Summable v) (diverges : ¬ Summable w)
    {a : ℝ} (ha : 0 < a) (N : ℕ) : ∃ j ≥ N, v j < a * w j := by
  by_contra! h
  apply diverges
  apply (summable_nat_add_iff N).mp
  have S := (summable_nat_add_iff N).mpr pack
  apply Summable.of_nonneg_of_le (fun j => hw (j+N)) _ (S.mul_left a⁻¹)
  intro j
  rw [le_inv_mul_iff₀ ha]
  exact h (j+N) (by omega)

theorem choose_scales {r b : ℕ → ℝ} {d : ℕ}
    (hb : ∀ n, 0 < b n)
    (pack : Summable (fun n => (r n)^d)) (diverges : ¬ Summable (fun n => (b n)^d))
    {A q : ℝ} (hA : 0 < A) (hq : 0 < q) (N : ℕ) :
    ∃ j ≥ N, A * r j / b j < q := by
  have ha : 0 < (q/A)^d := by positivity
  obtain ⟨j,hj,h⟩ := small_volume (fun n => pow_nonneg (hb n).le d) pack diverges ha N
  refine ⟨j,hj,?_⟩
  rw [← mul_pow] at h
  have h' : r j < (q/A)*b j := by
    by_contra! bad
    exact (not_le_of_gt h) (pow_le_pow_left₀ (mul_nonneg (div_nonneg hq.le hA.le) (hb j).le) bad d)
  rw [div_lt_iff₀ (hb j)]
  rw [div_mul_eq_mul_div] at h'
  exact (lt_div_iff₀' hA).mp h'

theorem halfstep {u : ℝ} (hu : 0 < u) (j : ℕ) :
    (2:ℝ≥0∞)^j * (ENNReal.ofReal (((1/2:ℝ)^u⁻¹)^j))^u = 1 := by
  have hx : 0 ≤ (1/2:ℝ) := by norm_num
  rw [ENNReal.ofReal_pow (Real.rpow_nonneg hx _), ← ENNReal.rpow_natCast_mul,
      mul_comm (j:ℝ) u, ENNReal.rpow_mul, ENNReal.rpow_natCast,
      ENNReal.ofReal_rpow_of_nonneg (Real.rpow_nonneg hx _) hu.le,
      Real.rpow_inv_rpow hx hu.ne', ← mul_pow, ENNReal.ofReal_div_of_pos (by norm_num)]
  norm_num
  rw [ENNReal.mul_inv_cancel (by simp) (by simp), one_pow]

theorem zero_dimension {X : Type*} [EMetricSpace X] [MeasurableSpace X] [BorelSpace X]
    (s : Set X) {r b : ℕ → ℝ} {d : ℕ}
    (hp : ∀ n, 0 ≤ r n) (hb : ∀ n, 0 < b n)
    (pack : Summable (fun n => (r n)^d)) (diverges : ¬ Summable (fun n => (b n)^d))
    {A : ℝ} (hA : 0 < A)
    (t : (j : ℕ) → Fin (2^j) → Set X)
    (cover : ∀ j ≥ 1, s ⊆ ⋃ i, t j i)
    (flat : ∀ j ≥ 1, ∀ i, EMetric.diam (t j i) ≤ ENNReal.ofReal ((A * r j / b j)^j)) :
    dimH s = 0 := by
  apply le_antisymm _ bot_le
  apply dimH_le
  intro u bad
  by_cases hu : u = 0
  · simp [hu]
  have hu' : 0 < (u:ℝ) := NNReal.coe_pos.mpr (pos_of_ne_zero hu)
  let q : ℝ := (1/2:ℝ)^(u:ℝ)⁻¹
  have hq : 0 < q := Real.rpow_pos_of_pos (by norm_num) _
  have h1 : q < 1 := Real.rpow_lt_one (by norm_num) (by norm_num) (inv_pos.mpr hu')
  choose k hk hscale using fun n : ℕ => choose_scales hb pack diverges hA hq (n+1)
  have hk' : ∀ n, k n ≥ 1 := fun n => by have := hk n; omega
  have kt : Tendsto k atTop atTop := tendsto_atTop_mono (f := id)
    (fun n => show n ≤ k n from le_trans (Nat.le_succ n) (hk n)) tendsto_id
  have small : Tendsto (fun n => ENNReal.ofReal (q^(k n))) atTop (𝓝 0) := by
    simpa using ENNReal.tendsto_ofReal ((tendsto_pow_atTop_nhds_zero_of_lt_one hq.le h1).comp kt)
  have bound : ∀ n i, EMetric.diam (t (k n) i) ≤ ENNReal.ofReal (q^(k n)) := by
    intro n i
    exact (flat _ (hk' n) i).trans (ENNReal.ofReal_le_ofReal (pow_le_pow_left₀
      (div_nonneg (mul_nonneg hA.le (hp _)) (hb _).le) (hscale n).le _))
  have upper := hausdorffMeasure_le_liminf_sum (u:ℝ) s _ small (fun n => t (k n))
    (Eventually.of_forall bound) (Eventually.of_forall (fun n => cover _ (hk' n)))
  have fin : μH[(u:ℝ)] s ≤ 1 := by
    refine upper.trans ?_
    refine liminf_le_of_le (h := ?_)
    intro c hc
    obtain ⟨n,hn⟩ := hc.exists
    refine hn.trans ?_
    calc
      _ ≤ ∑ _i : Fin (2^(k n)), (ENNReal.ofReal (q^(k n)))^(u:ℝ) :=
        Finset.sum_le_sum (fun i _ => ENNReal.rpow_le_rpow (bound n i) hu'.le)
      _ = 1 := by
        rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat]
        exact halfstep hu' _
  exact False.elim ((fin.trans_lt ENNReal.one_lt_top).ne bad)

#print axioms small_volume
#print axioms choose_scales
#print axioms halfstep
#print axioms zero_dimension
end SignDimension
