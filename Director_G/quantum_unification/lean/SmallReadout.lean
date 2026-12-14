import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SmallReadout
open Set Filter Topology

abbrev Triple := ℝ × ℝ × ℝ

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem onto {d : E →L[ℝ] Triple} {x y z : E} {p m : ℝ}
    (neq : p ≠ m)
    (hx : d x = (p,m,1)) (hy : d y = (1,1,0)) (hz : d z = (0,0,1)) :
    Function.Surjective d := by
  rintro ⟨a,b,c⟩
  let t := (a-b)/(p-m)
  have ht : t * (p-m) = a-b := div_mul_cancel₀ _ (sub_ne_zero.mpr neq)
  refine ⟨t • x + (a-t*p) • y + (c-t) • z, ?_⟩
  simp only [map_add,map_smul,hx,hy,hz, Prod.smul_mk,Prod.mk_add_mk,smul_eq_mul]
  exact Prod.ext (by dsimp; ring) (Prod.ext (by dsimp; linarith) (by dsimp; ring))

theorem coverage [CompleteSpace E] {f : E → Triple} {d : E →L[ℝ] Triple}
    {x y z : E} {p m : ℝ} (neq : p ≠ m)
    (hx : d x = (p,m,1)) (hy : d y = (1,1,0)) (hz : d z = (0,0,1))
    (hd : HasStrictFDerivAt f d 0) (base : f 0 = 0)
    (U : Set E) (nbhd : U ∈ 𝓝 (0 : E)) :
    ∃ r > 0, Metric.ball (0 : Triple) r ⊆ f '' U := by
  have hr : LinearMap.range (d : E →ₗ[ℝ] Triple) = ⊤ :=
    LinearMap.range_eq_top.mpr (onto neq hx hy hz)
  have h : f '' U ∈ 𝓝 (0 : Triple) := by
    rw [← base, ← hd.map_nhds_eq_of_surj hr]
    exact Filter.image_mem_map nbhd
  exact Metric.mem_nhds_iff.mp h

theorem scaled [CompleteSpace E] {f : E → Triple} {d : E →L[ℝ] Triple}
    {x y z : E} {p m : ℝ} (neq : p ≠ m)
    (hx : d x = (p,m,1)) (hy : d y = (1,1,0)) (hz : d z = (0,0,1))
    (hd : HasStrictFDerivAt f d 0) (base : f 0 = 0)
    (U : Set E) (nbhd : U ∈ 𝓝 (0 : E)) {M : ℝ} (pos : 0 < M) :
    ∃ r > 0, ∀ δ : ℝ, 0 < δ → δ < r →
    ∀ v : Triple, ‖v‖ ≤ M → ∃ u ∈ U, f u = δ • v := by
  obtain ⟨r, hr, h⟩ := coverage neq hx hy hz hd base U nbhd
  refine ⟨r/M,div_pos hr pos,?_⟩
  intro δ hd' small v le
  apply h
  rw [Metric.mem_ball, dist_zero_right, norm_smul, Real.norm_of_nonneg hd'.le]
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left le hd'.le) ((lt_div_iff₀ pos).mp small)

#print axioms onto
#print axioms coverage
#print axioms scaled
end SmallReadout
