import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Topology.Constructions
import Mathlib.Topology.MetricSpace.Pseudo.Lemmas
import Mathlib.Tactic.Linarith

/- Countable signs and continuous observations. A step can have unused
symbols in the as-yet unfilled positions. Only the final state is required
to have the prescribed signs everywhere. -/
namespace SignInverse
open Filter Topology Set

variable {A E : Type*} [TopologicalSpace A] [MetricSpace E]

theorem stabilize (v : ℕ → ℕ → A) (same : ∀ n i, i < n → v (n+1) i = v n i) :
    Tendsto v atTop (𝓝 (fun i => v (i+1) i)) := by
  apply tendsto_pi_nhds.mpr
  intro i
  apply tendsto_const_nhds.congr'
  filter_upwards [eventually_ge_atTop (i+1)] with n hn
  induction n, hn using Nat.le_induction with
  | base => rfl
  | succ n hn ih => rw [same n i hn,ih]

noncomputable def path (G : ℕ → Set (ℕ → A)) (a : G 0)
    (w : ∀ n, G n → G (n+1)) : (n : ℕ) → G n
  | 0 => a
  | n+1 => w n (path G a w n)

omit [TopologicalSpace A] in
theorem branches (G : ℕ → Set (ℕ → A)) (start : (G 0).Nonempty)
    (nextStep : ∀ n u, u ∈ G n → ∃ v ∈ G (n+1), ∀ i < n, v i = u i) :
    ∃ v : ℕ → ℕ → A, (∀ n, v n ∈ G n) ∧ ∀ n i, i < n → v (n+1) i = v n i := by
  choose w hw same using nextStep
  let step : ∀ n, G n → G (n+1) := fun n u => ⟨w n u.1 u.2,hw n u.1 u.2⟩
  let v := path G ⟨start.choose,start.choose_spec⟩ step
  have hv (n : ℕ) : (v (n+1)).1 = w n (v n).1 (v n).2 := by
    unfold v
    rw [path]
  refine ⟨fun n => (v n).1,fun n => (v n).2,?_⟩
  intro n i hi
  dsimp only
  rw [hv]
  exact same n (v n).1 (v n).2 i hi

theorem reach (F : (ℕ → A) → E) (hf : Continuous F) (y : E)
    (radius : ℕ → ℝ) (lim : Tendsto radius atTop (𝓝 0))
    (allowed : ℕ → Set A) (G : ℕ → Set (ℕ → A)) (start : (G 0).Nonempty)
    (nextStep : ∀ n u, u ∈ G n → ∃ v ∈ G (n+1), ∀ i < n, v i = u i)
    (sign : ∀ n u, u ∈ G (n+1) → u n ∈ allowed n)
    (error : ∀ n u, u ∈ G n → dist (F u) y ≤ radius n) :
    ∃ u : ℕ → A, (∀ i, u i ∈ allowed i) ∧ F u = y := by
  obtain ⟨v,hv,hs⟩ := branches G start nextStep
  refine ⟨fun i => v (i+1) i,fun i => sign i _ (hv _),?_⟩
  have close : Tendsto (fun n => dist (F (v n)) y) atTop (𝓝 0) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds lim
      (fun _ => dist_nonneg) (fun n => error n _ (hv n))
  exact tendsto_nhds_unique (hf.tendsto _ |>.comp (stabilize v hs))
    (tendsto_iff_dist_tendsto_zero.mpr close)

theorem signed_digit (x b : ℝ) (e : ℝ)
    (h : |x| ≤ 2*b) (he : |e| ≤ b/3) :
    ∃ s : ℝ, (s = 1 ∨ s = -1) ∧ |x-s*b+e| ≤ 2*(2*b/3) := by
  rw [abs_le] at h he
  by_cases hx : 0 ≤ x
  · exact ⟨1,Or.inl rfl,abs_le.mpr (by constructor <;> linarith)⟩
  · exact ⟨-1,Or.inr rfl,abs_le.mpr (by constructor <;> linarith)⟩

#print axioms stabilize
#print axioms branches
#print axioms reach
#print axioms signed_digit
end SignInverse
