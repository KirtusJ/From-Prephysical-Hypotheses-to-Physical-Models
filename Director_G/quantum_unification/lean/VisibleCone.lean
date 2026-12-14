import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.MetricSpace.Bounded
import Mathlib.Tactic.Linarith

namespace VisibleCone

variable {X : Type} [PseudoMetricSpace X]

def visible (O : Set X) (x : X) (t T : ℝ) : Prop :=
  ∃ y ∈ O, dist y x < T - t

theorem sphere {O : Set X} (con : IsPreconnected O)
    (far : ¬Bornology.IsBounded O) {x : X} {t T : ℝ}
    (hit : visible O x t T) : ∃ y ∈ O, dist y x = T - t := by
  obtain ⟨a, ha, da⟩ := hit
  have h : ¬O ⊆ Metric.closedBall x (T-t) :=
    fun sub => far (Metric.isBounded_closedBall.subset sub)
  obtain ⟨b, hb, db⟩ := Set.not_subset.mp h
  rw [Metric.mem_closedBall] at db
  exact con.intermediate_value₂ ha hb (continuous_id.dist continuous_const).continuousOn
    continuousOn_const da.le (le_of_not_ge db)

theorem heredity {O : Set X} {x y : X} {t u T : ℝ}
    (later : visible O y u T) (causal : dist y x ≤ u-t) : visible O x t T := by
  obtain ⟨z,hz,dz⟩ := later
  exact ⟨z,hz,by linarith [dist_triangle z y x]⟩

theorem blocked {origin x : X} {R t T : ℝ}
    (h : dist x origin + (T-t) ≤ R) :
    ¬visible {y | R < dist y origin} x t T := by
  rintro ⟨y, hy, dx⟩
  change R < dist y origin at hy
  linarith [dist_triangle y x origin]

theorem earliest {origin x y : X} {R t T : ℝ}
    (h : R < dist y origin) (ray : dist y x = T-t) :
    R < dist x origin + (T-t) := by
  linarith [dist_triangle y x origin]

theorem hidden_core {origin x : X} {R t T t₂ : ℝ}
    (soon : T-t₂ < R) (region : dist x origin < (R-(T-t₂))/2)
    (late : t₂-t < (R-(T-t₂))/2) :
    ¬visible {y | R < dist y origin} x t T ∧ 0 < R-(T-t₂) :=
  ⟨blocked (by linarith), by linarith⟩

theorem no_wrap {x y origin : X} {R t₁ t₂ t s T L : ℝ}
    (hx : dist x origin < R) (hy : dist y origin < R)
    (ht : t₁ < t) (hs : t₁ < s) (ht' : t < t₂) (hs' : s < t₂)
    (late : R ≤ T-t₂) (size : 2*(T-t₁+R) < L) :
    dist x y < 2*T-t-s ∧ 2*T-t-s < L - dist x y := by
  rw [← dist_comm] at hy
  constructor <;> linarith [dist_triangle x origin y]

#print axioms sphere
#print axioms heredity
#print axioms blocked
#print axioms earliest
#print axioms hidden_core
#print axioms no_wrap
end VisibleCone
