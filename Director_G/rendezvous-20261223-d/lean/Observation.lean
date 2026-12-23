import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Thermal

/-- Each component of a two-mode exposure is the same scaled time substitution. -/
theorem shutter (a b z u v : ℝ) (hu : 0 < u) (hv : 0 < v) :
    a * z * u + b * z^2 * v =
    (u^2/v) * (a * (z*v/u) + b*(z*v/u)^2) := by
  field_simp
  ring

/-- First detection in a sampled chain. The error is a false departure
    to the counted destination on a frame with true label unchanged. -/
theorem falseDeparture (d p q : ℝ) (hd : 0 < d) (he : d < 1)
    (hq : q < 1) (hp : p < q) :
    let e := d*(q-p)/((1-d)*(1-q))
    0 < e ∧ (d*p+(1-d)*e)/(d+(1-d)*e) = q := by
  let e := d*(q-p)/((1-d)*(1-q))
  have ho := sub_pos.mpr he
  have ht := sub_pos.mpr hq
  have pos : 0 < e := div_pos (mul_pos hd (sub_pos.mpr hp)) (mul_pos ho ht)
  refine ⟨pos, ?_⟩
  change (d*p+(1-d)*e)/(d+(1-d)*e) = q
  apply (div_eq_iff (add_pos hd (mul_pos ho pos)).ne').2
  dsimp [e]
  field_simp
  ring

/-- No simultaneous independence is used after the four information inequalities. -/
theorem occupancy (I u v w x a b c d n : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hu : I ≤ u*a) (hv : I ≤ v*b) (hw : I ≤ w*c) (hx : I ≤ x*d)
    (budget : u+v+w+x ≤ n) : I/a+I/b+I/c+I/d ≤ n := by
  exact le_trans (add_le_add (add_le_add (add_le_add
    ((div_le_iff₀ ha).2 hu) ((div_le_iff₀ hb).2 hv))
    ((div_le_iff₀ hc).2 hw)) ((div_le_iff₀ hd).2 hx)) budget

/-- A simultaneous bound on a signed gap certifies its positive sign. -/
theorem positiveReport {g r estimate : ℝ} (h : |estimate-g| ≤ r)
    (threshold : r < estimate) : 0 < g := by
  linarith [(abs_le.mp h).2]

#print axioms Thermal.shutter
#print axioms Thermal.falseDeparture
#print axioms Thermal.occupancy
#print axioms Thermal.positiveReport
end Thermal
